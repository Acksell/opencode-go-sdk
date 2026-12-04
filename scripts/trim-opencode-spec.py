#!/usr/bin/env python3
"""Trim opencode's OpenAPI spec down to the endpoints this SDK exposes.

Reads opencode's full OpenAPI from stdin (or a file arg), drops every path
not in the allow-list for the given opencode major version, transitively
prunes unreferenced components/schemas, and writes the trimmed spec to
stdout. Stats go to stderr.

opencode 1.x and 2.x have different server APIs, so each major has its own
allow-list in RULES below. Each allow-list has:
  - prefix rules: a path matches if it equals the prefix or starts with
    "<prefix>/". Whole subtrees, so routes opencode adds under a kept prefix
    flow through automatically.
  - exact rules: only that single route. Used where a prefix would over-match.
  - deny rules: prefixes removed even when a prefix rule matched them.

The prefix rules make this self-maintaining as opencode evolves: routes
added under a kept prefix flow through; routes added under any other prefix
are dropped. The allow-list only changes when a consumer needs a new area.

Endpoint counts (Fern free tier cap: 200 endpoints):
  - 1.x, as of opencode 1.19.x:  48 kept
  - 2.x, as of opencode 2.4.x:  110 kept

Usage:
    python3 trim-opencode-spec.py --major 1 <specs/opencode-v1.json >trimmed.json
    python3 trim-opencode-spec.py --major 2 specs/opencode-v2.json >trimmed.json
"""

import argparse
import json
import re
import sys


RULES = {
    "1": {
        "prefix": (
            "/agent",
            "/auth",
            "/permission",
            "/project",
            "/provider",
            "/question",
            "/session",
        ),
        # /config/* would pull in /config GET/PATCH which we don't want;
        # /global/* would pull in /global/upgrade, /global/dispose,
        # /global/config which we don't want.
        "exact": (
            "/config/providers",
            "/global/event",
            "/global/health",
            "/instance/dispose",
        ),
        "deny": (),
    },
    # opencode 2.x serves everything under /api. /api/experimental/* is
    # documented as "may change without compatibility guarantees", so only
    # its session subtree is kept: prompting returns once the message is
    # queued, and waiting for the reply (/wait) or following the durable
    # session log (/log) lives there.
    "2": {
        "prefix": (
            "/api/agent",
            "/api/command",
            "/api/config",
            "/api/credential",
            "/api/event",
            "/api/experimental/session",
            "/api/form",
            "/api/fs",
            "/api/info",
            "/api/integration",
            "/api/location",
            "/api/mcp",
            "/api/model",
            "/api/permission",
            "/api/project",
            "/api/provider",
            "/api/reference",
            "/api/session",
            "/api/shell",
            "/api/skill",
            "/api/vcs",
            "/api/websearch",
            "/api/worktree",
        ),
        "exact": (),
        # 2.x error bodies are Effect tagged unions keyed on "_tag". Fern
        # merges every endpoint's body for a status code into one union and
        # can't name a Go discriminant "_tag", so every 4xx/5xx JSON body is
        # replaced by one shared ErrorBody (see collapse_error_bodies).
        "collapse_error_bodies": True,
        # 2.x describes each SSE frame as an {id, event, data} envelope with
        # data as a JSON-encoded string, but Fern decodes each `data:` line
        # as the response type itself. Type the stream as the event payload
        # (see unwrap_sse_envelopes).
        "unwrap_sse_envelopes": True,
        # Some 2.x unions can't be discriminated as-is, and Fern 1.41.4
        # decodes those by trying each variant in order; every generated
        # struct accepts any object, so the first variant always wins
        # (issue #13: every message decoded as SessionMessageAgentSelected).
        # See merge_ambiguous_unions.
        "merge_ambiguous_unions": True,
        # /api/fs/read/* uses a literal "*" wildcard segment, which is not
        # an OpenAPI path template and can't be expressed as an SDK method.
        "deny": ("/api/fs/read",),
    },
    # Dropped in 2.x: /api/experimental/* (other than session),
    # /api/pty/* (interactive terminals attach over a WebSocket),
    # /api/plugin/* (plugin admin and GUI bundles), /api/rpc/* (untyped
    # plugin RPC), /api/debug/*, /api/pair and /auth/connect (device pairing).
}


def _matches(path: str, prefix: str) -> bool:
    return path == prefix or path.startswith(prefix + "/")


ERROR_BODY_SCHEMA = "ErrorBody"
ERROR_BODY = {
    "type": "object",
    "description": "Error returned by the opencode server. `_tag` names the "
                   "error (e.g. SessionNotFoundError); error-specific fields "
                   "such as sessionID are kept as extra properties.",
    "properties": {
        "_tag": {"type": "string"},
        "message": {"type": "string"},
    },
    "required": ["_tag", "message"],
    "additionalProperties": True,
}


def collapse_error_bodies(paths: dict) -> int:
    """Point every 4xx/5xx JSON response body at ERROR_BODY_SCHEMA.
    Returns the number of responses rewritten."""
    n = 0
    for ops in paths.values():
        for op in ops.values():
            if not isinstance(op, dict):
                continue
            for code, resp in op.get("responses", {}).items():
                if not str(code)[:1] in ("4", "5"):
                    continue
                body = resp.get("content", {}).get("application/json")
                if body is not None:
                    body["schema"] = {"$ref": f"#/components/schemas/{ERROR_BODY_SCHEMA}"}
                    n += 1
    return n


def unwrap_sse_envelopes(paths: dict, schemas: dict) -> int:
    """Replace every text/event-stream schema shaped {id?, event, data} with
    the schema of its data field. When data is a JSON-encoded string
    (type: string + contentSchema), use the contentSchema it points at, since
    that is what each SSE `data:` line actually carries.
    Returns the number of streams rewritten."""
    n = 0
    for ops in paths.values():
        for op in ops.values():
            if not isinstance(op, dict):
                continue
            for resp in op.get("responses", {}).values():
                body = resp.get("content", {}).get("text/event-stream")
                if body is None:
                    continue
                schema = body.get("schema", {})
                data = schema.get("properties", {}).get("data")
                if not data or "event" not in schema.get("properties", {}):
                    continue
                ref = data.get("$ref", "")
                target = schemas.get(ref.split("/")[-1], {}) if ref.startswith("#/components/schemas/") else data
                body["schema"] = target.get("contentSchema", data)
                n += 1
    return n


def keep_path(path: str, rules: dict) -> bool:
    if any(_matches(path, d) for d in rules["deny"]):
        return False
    if path in rules["exact"]:
        return True
    return any(_matches(path, p) for p in rules["prefix"])


_REF_RE = re.compile(r'"\$ref"\s*:\s*"#/components/schemas/([^"]+)"')


def collect_refs(node) -> set:
    """Find every #/components/schemas/X reference anywhere in this subtree."""
    return set(_REF_RE.findall(json.dumps(node)))


def transitive_schemas(schemas: dict, seed: set) -> set:
    """Expand `seed` by transitively following $refs through `schemas`."""
    needed = set(seed)
    frontier = set(seed)
    while frontier:
        next_frontier = set()
        for name in frontier:
            schema = schemas.get(name)
            if schema is None:
                continue
            for ref in collect_refs(schema):
                if ref not in needed:
                    next_frontier.add(ref)
                    needed.add(ref)
        frontier = next_frontier
    return needed


# SDK consumers never use these schemas — they're sync/replay-layer
# duplicates of domain events, all sharing `type: "sync"`. Dropping them
# from any anyOf they appear in lets us put a real discriminator on the
# remaining variants (otherwise OpenAPI's "each variant must have a unique
# discriminator value" rule is violated by the duplicated "sync" type).
#
# V2Event.rpc (opencode 2.x) is the one event variant without a fixed `type`
# (it matches "rpc.*" by pattern); it carries plugin RPC traffic, whose
# endpoints the SDK drops anyway, and it would block the 2.x event
# discriminator.
DROP_VARIANT_PREFIXES = ("SyncEvent", "V2Event.rpc")

# Discriminator candidates Fern can dispatch on. We try each field name in
# order on every anyOf variant; the first field for which all variants have a
# single-member enum becomes the discriminator. This keeps the script
# self-maintaining: new union, no config change needed — as long as each
# variant has one of these fields with a single-value enum, Fern gets a
# discriminator.
DISCRIMINATOR_FIELDS = ("type", "role", "status")


def variant_enum_value(variant_schema: dict, field: str):
    """Return the single-member enum value for `field` on a variant schema,
    or None if the variant doesn't pin it."""
    enum = variant_schema.get("properties", {}).get(field, {}).get("enum")
    if not enum or len(enum) != 1:
        return None
    return enum[0]


def transform_anyof_unions(schemas: dict) -> tuple[int, int]:
    """For every `anyOf` (whether on a top-level schema or nested inline):
      1) drop variants whose target schema name starts with a prefix in
         DROP_VARIANT_PREFIXES,
      2) inject `discriminator` if every surviving variant has a single-
         member enum for the same DISCRIMINATOR_FIELDS candidate.

    Returns (dropped_count, patched_count).
    """
    dropped = 0
    patched = 0

    def walk(node):
        nonlocal dropped, patched
        if isinstance(node, dict):
            if isinstance(node.get("anyOf"), list):
                # 1a) Drop SyncEvent-style variants (consumer-irrelevant +
                # their shared discriminator value would block uniqueness).
                # 1b) Dedupe by $ref — opencode's spec lists some refs twice
                # under the same anyOf, which would also collide on
                # discriminator uniqueness.
                # 0) Flatten variants that are themselves pure anyOf unions
                # (2.x SessionLogItem = anyOf[Session.Event.Durable, ...],
                # where Session.Event.Durable is another anyOf), so the
                # discriminator can see every concrete variant.
                node["anyOf"] = _flatten_variants(node["anyOf"], schemas)
                before = len(node["anyOf"])
                seen_refs = set()
                pruned = []
                for v in node["anyOf"]:
                    if _ref_matches_drop_prefix(v):
                        continue
                    ref = v.get("$ref", "") if isinstance(v, dict) else ""
                    if ref and ref in seen_refs:
                        continue
                    if ref:
                        seen_refs.add(ref)
                    pruned.append(v)
                node["anyOf"] = pruned
                dropped += before - len(node["anyOf"])

                # 2) Inject discriminator if possible.
                if "discriminator" not in node and node["anyOf"]:
                    if _inject_discriminator(node, schemas):
                        patched += 1

            # Recurse into all children regardless of whether this node was
            # itself a union — nested anyOfs are real (see GlobalEvent.payload).
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(schemas)
    return dropped, patched


def _flatten_variants(variants: list, schemas: dict, depth: int = 0) -> list:
    out = []
    for v in variants:
        ref = v.get("$ref", "") if isinstance(v, dict) else ""
        target = schemas.get(ref.split("/")[-1]) if ref.startswith("#/components/schemas/") else None
        # A nested union may already carry a discriminator injected earlier
        # in the walk; it's still just a union of its variants.
        if depth < 5 and isinstance(target, dict) and "anyOf" in target \
                and set(target) <= {"anyOf", "discriminator", "description"}:
            out.extend(_flatten_variants(target["anyOf"], schemas, depth + 1))
        else:
            out.append(v)
    return out


def _resolve(node, schemas: dict, depth: int = 0):
    """Follow $refs to the schema they name."""
    if isinstance(node, dict) and "$ref" in node and depth < 10:
        return _resolve(schemas.get(node["$ref"].split("/")[-1], {}), schemas, depth + 1)
    return node


def _is_object(node, schemas: dict) -> bool:
    r = _resolve(node, schemas)
    return isinstance(r, dict) and (r.get("type") == "object" or "properties" in r) \
        and "anyOf" not in r and "oneOf" not in r


def _const(prop, schemas: dict):
    """The single fixed value of a property schema, or None."""
    p = _resolve(prop, schemas)
    if not isinstance(p, dict):
        return None
    if isinstance(p.get("enum"), list) and len(p["enum"]) == 1:
        return p["enum"][0]
    return p.get("const")


def _merge_objects(members: list, schemas: dict) -> dict:
    """One object schema accepting every member: all properties, required =
    the keys every member requires. A property fixed to different values
    (e.g. status: running | completed | failed) becomes their enum, or a
    plain boolean when the values are booleans."""
    resolved = [_resolve(m, schemas) for m in members]
    props, order = {}, []
    for r in resolved:
        for k, v in r.get("properties", {}).items():
            if k not in props:
                props[k] = []
                order.append(k)
            props[k].append(v)
    merged_props = {}
    for k in order:
        vs = props[k]
        consts = [_const(v, schemas) for v in vs]
        if len(vs) > 1 and all(c is not None for c in consts):
            values = list(dict.fromkeys(consts))
            if all(isinstance(c, bool) for c in values):
                merged_props[k] = {"type": "boolean"}
            elif all(isinstance(c, str) for c in values):
                merged_props[k] = {"type": "string", "enum": values}
            elif all(isinstance(c, int) and not isinstance(c, bool) for c in values):
                merged_props[k] = {"type": "integer", "enum": values}
            elif all(isinstance(c, (int, float)) and not isinstance(c, bool) for c in values):
                merged_props[k] = {"type": "number", "enum": values}
            else:
                merged_props[k] = {"enum": values}
        else:
            distinct = []
            for v in vs:
                if v not in distinct:
                    distinct.append(v)
            scalar = {r.get("type") for r in (_resolve(v, schemas) for v in distinct) if isinstance(r, dict)}
            if len(distinct) == 1:
                merged_props[k] = distinct[0]
            elif len(scalar) == 1 and scalar <= {"boolean", "string", "number", "integer"} \
                    and all(not _resolve(v, schemas).get("properties") for v in distinct):
                # Same scalar type, one variant pins a value (e.g. disabled:
                # true vs disabled: boolean): the plain type covers both.
                merged_props[k] = {"type": scalar.pop()}
            else:
                merged_props[k] = {"anyOf": distinct}
    required = None
    for r in resolved:
        req = set(r.get("required", []))
        required = req if required is None else required & req
    merged = {"type": "object", "properties": merged_props}
    req = [k for k in order if k in (required or set())]
    if req:
        merged["required"] = req
    if all(r.get("additionalProperties") is False for r in resolved):
        merged["additionalProperties"] = False
    return merged


def _common_prefix_name(refs: list) -> str:
    parts = [r.split("/")[-1].split(".") for r in refs]
    common = []
    for segs in zip(*parts):
        if len(set(segs)) != 1:
            break
        common.append(segs[0])
    return ".".join(common)


def merge_ambiguous_unions(schemas: dict) -> int:
    """Rewrite unions Fern can't discriminate. Fern 1.41.4 discriminates a
    union by itself when its object variants share a field with a unique
    string constant per variant (type, status, kind, mode, ...), or when
    the spec names a discriminator. For the rest:

      - variants share a string constant field, but some values repeat
        (2.x Session.Message.Info: three compaction variants all have
        type: compaction): merge each group of repeated values into one
        object, so the field becomes a unique discriminator;
      - otherwise (variants distinguished by a boolean or by which fields
        are present): merge all object variants into one object, so
        decoding is lossless and callers look at the fields.

    Returns the number of unions rewritten."""
    rewritten = 0
    new_schemas = {}

    def named(members):
        """Merge members; when they are all named schemas, name the result
        after their common prefix (Session.Message.Compaction.{Running,...}
        -> Session.Message.Compaction), if that name is free or is already
        the union of exactly these members."""
        merged = _merge_objects(members, schemas)
        refs = [m["$ref"] for m in members if isinstance(m, dict) and "$ref" in m]
        name = _common_prefix_name(refs) if len(refs) == len(members) else ""
        existing = schemas.get(name)
        same_union = isinstance(existing, dict) and \
            sorted(v.get("$ref", "") for v in existing.get("anyOf", [])) == sorted(refs)
        # A name another group already took stays with that group.
        taken = name in new_schemas and new_schemas[name] != merged
        if name and not taken and name not in [r.split("/")[-1] for r in refs] and (existing is None or same_union):
            new_schemas[name] = merged
            return {"$ref": f"#/components/schemas/{name}"}
        return merged

    def fix(node):
        nonlocal rewritten
        key = "anyOf" if isinstance(node.get("anyOf"), list) else "oneOf" if isinstance(node.get("oneOf"), list) else None
        if key is None or "discriminator" in node:
            return
        variants = node[key]
        objs = [v for v in variants if _is_object(v, schemas)]
        if len(objs) < 2:
            return
        resolved = [_resolve(v, schemas) for v in objs]
        common = set.intersection(*[set(r.get("properties", {})) for r in resolved])
        string_fields = {}
        for f in sorted(common):
            vals = [_const(r["properties"][f], schemas) for r in resolved]
            if all(isinstance(v, str) for v in vals):
                string_fields[f] = vals
        if any(len(set(v)) == len(v) for v in string_fields.values()):
            return  # Fern discriminates this one by itself.
        rest = [v for v in variants if not _is_object(v, schemas)]
        field = "type" if "type" in string_fields else next(iter(string_fields), None)
        if field:
            groups = {}
            for v, val in zip(objs, string_fields[field]):
                groups.setdefault(val, []).append(v)
            out = []
            for val, members in groups.items():
                if len(members) == 1:
                    out.append(members[0])
                    continue
                out.append(named(members))
            node[key] = rest + out
        else:
            merged = named(objs)
            if rest:
                node[key] = rest + [merged]
            else:
                del node[key]
                node.update(merged)
        rewritten += 1

    def walk(n):
        if isinstance(n, dict):
            fix(n)
            for v in list(n.values()):
                walk(v)
        elif isinstance(n, list):
            for item in n:
                walk(item)

    walk(schemas)
    # A merged group named after its members' common prefix replaces the
    # schema of that name (2.x Session.Message.Compaction was the union of
    # the three compaction variants).
    schemas.update(new_schemas)
    return rewritten


def _ref_matches_drop_prefix(variant: dict) -> bool:
    ref = variant.get("$ref", "") if isinstance(variant, dict) else ""
    if not ref.startswith("#/components/schemas/"):
        return False
    name = ref.split("/")[-1]
    return any(name.startswith(p) for p in DROP_VARIANT_PREFIXES)


def _inject_discriminator(union: dict, schemas: dict) -> bool:
    """Try each DISCRIMINATOR_FIELDS candidate. Use the first one where all
    surviving variants have a single-member enum AND those values are unique
    (OpenAPI requires uniqueness for discriminator mappings)."""
    variants = union["anyOf"]
    for field in DISCRIMINATOR_FIELDS:
        mapping = {}
        ok = True
        for variant in variants:
            ref = variant.get("$ref", "") if isinstance(variant, dict) else ""
            if not ref.startswith("#/components/schemas/"):
                ok = False
                break
            v_name = ref.split("/")[-1]
            v_schema = schemas.get(v_name, {})
            value = variant_enum_value(v_schema, field)
            if value is None or value in mapping:
                ok = False
                break
            mapping[value] = ref
        if ok and mapping:
            union["discriminator"] = {"propertyName": field, "mapping": mapping}
            return True
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--major", required=True, choices=sorted(RULES),
                        help="opencode major version the spec belongs to")
    parser.add_argument("spec", nargs="?", help="spec file (default: stdin)")
    args = parser.parse_args()
    rules = RULES[args.major]

    src = open(args.spec) if args.spec else sys.stdin
    spec = json.load(src)

    paths_in = spec.get("paths", {})
    kept_paths = {p: ops for p, ops in paths_in.items() if keep_path(p, rules)}
    n_error_bodies = 0
    if rules.get("collapse_error_bodies"):
        n_error_bodies = collapse_error_bodies(kept_paths)
        spec.setdefault("components", {}).setdefault("schemas", {})[ERROR_BODY_SCHEMA] = ERROR_BODY
    n_sse = 0
    if rules.get("unwrap_sse_envelopes"):
        n_sse = unwrap_sse_envelopes(kept_paths, spec.get("components", {}).get("schemas", {}))

    schemas_in = spec.get("components", {}).get("schemas", {})
    seed_refs = collect_refs(kept_paths)
    # Also seed from tags (in case tag descriptions reference schemas, rare
    # but cheap to include).
    seed_refs |= collect_refs(spec.get("tags", []))
    needed_schemas = transitive_schemas(schemas_in, seed_refs)
    kept_schemas = {name: s for name, s in schemas_in.items() if name in needed_schemas}

    # Walk every anyOf union in the trimmed schemas:
    #   - drop SyncEvent* variants (consumer-irrelevant + their shared "sync"
    #     discriminator value would block injecting a real discriminator)
    #   - inject `discriminator` so Fern's generated UnmarshalJSON validates
    #     the wire `type` / `role` / `status` instead of falling back to its
    #     buggy try-each-in-order pattern (every event would end up in the
    #     first variant).
    dropped_variants, n_unions_patched = transform_anyof_unions(kept_schemas)
    n_merged = 0
    if rules.get("merge_ambiguous_unions"):
        n_merged = merge_ambiguous_unions(kept_schemas)
        # Merging can make a union discriminable: inject again.
        _, n_more = transform_anyof_unions(kept_schemas)
        n_unions_patched += n_more
    # After dropping SyncEvent variants, re-prune so the orphaned schemas
    # don't ship in the SDK.
    seed_refs_after = collect_refs(kept_paths) | collect_refs(spec.get("tags", []))
    needed_after = transitive_schemas(kept_schemas, seed_refs_after)
    kept_schemas = {name: s for name, s in kept_schemas.items() if name in needed_after}

    # Build trimmed spec preserving top-level structure.
    trimmed = {k: v for k, v in spec.items() if k != "paths" and k != "components"}
    trimmed["paths"] = kept_paths
    if "components" in spec:
        components = dict(spec["components"])
        components["schemas"] = kept_schemas
        trimmed["components"] = components

    json.dump(trimmed, sys.stdout, indent=2)
    sys.stdout.write("\n")

    # Stats.
    n_endpoints = sum(
        1
        for ops in kept_paths.values()
        for method in ops
        if method in ("get", "post", "put", "delete", "patch")
    )
    total_endpoints = sum(
        1
        for ops in paths_in.values()
        for method in ops
        if method in ("get", "post", "put", "delete", "patch")
    )
    sys.stderr.write(f"paths kept:        {len(kept_paths):>3} / {len(paths_in)}\n")
    sys.stderr.write(f"endpoints kept:    {n_endpoints:>3} / {total_endpoints}\n")
    sys.stderr.write(f"schemas kept:      {len(kept_schemas):>3} / {len(schemas_in)}\n")
    sys.stderr.write(f"unions patched:    {n_unions_patched:>3} (discriminators injected on anyOf unions)\n")
    if n_merged:
        sys.stderr.write(f"unions merged:     {n_merged:>3} (variants Fern can't tell apart merged into one object)\n")
    if n_sse:
        sys.stderr.write(f"sse streams:       {n_sse:>3} (envelope unwrapped to the event payload)\n")
    if n_error_bodies:
        sys.stderr.write(f"error bodies:      {n_error_bodies:>3} (4xx/5xx bodies replaced by {ERROR_BODY_SCHEMA})\n")
    sys.stderr.write(f"variants dropped:  {dropped_variants:>3} (e.g. SyncEvent* shared `type: sync`)\n")


if __name__ == "__main__":
    main()
