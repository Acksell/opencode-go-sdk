# opencode-go-sdk

Go SDKs for [opencode](https://opencode.ai), generated with [Fern](https://buildwithfern.com/)
from a filtered subset of opencode's OpenAPI.

opencode ships two major lines side by side, and their server APIs are
different. There is one Go module per line:

| opencode | Module | Directory | Tags |
|---|---|---|---|
| 1.x | `github.com/acksell/opencode-go-sdk/sdk` | `sdk/` | `sdk/v1.x.y` |
| 2.x | `github.com/acksell/opencode-go-sdk/sdk/v2` | `sdk/v2/` | `sdk/v2.x.y` |

Both are regenerated automatically every day from the OpenAPI spec of the
newest [opencode release](https://github.com/anomalyco/opencode/releases) of
their line, so they track opencode with no manual work per version bump.

```bash
go get github.com/acksell/opencode-go-sdk/sdk@latest      # opencode 1.x
go get github.com/acksell/opencode-go-sdk/sdk/v2@latest   # opencode 2.x
```

SDK versions mirror the upstream release the SDK was generated from (for
1.x from `v1.17.x` onward): running opencode `1.17.18` or `2.4.3` means

```bash
go get github.com/acksell/opencode-go-sdk/sdk@v1.17.18
go get github.com/acksell/opencode-go-sdk/sdk/v2@v2.4.3
```

Use the plain version after `@`. Both modules live in the `sdk/` subdirectory,
so their git tags are prefixed `sdk/` (`sdk/v2.4.3`), but Go adds that prefix
itself: `@sdk/v2.4.3` is rejected as an invalid version. The daily sync takes
only the newest upstream release of each line, so a version published and superseded within the same day may have no
tag — pin the closest lower one (the spec rarely changes between adjacent
patches).

> [!IMPORTANT]
> opencode has shipped breaking changes even in minor releases. Pin the SDK
> tag matching your installed opencode CLI version, and bump both in lockstep.

## Why `sdk/v2` sits inside `sdk/`

Go requires a module released at v2 or higher to have a `/v2` suffix on its
module path, and the 1.x module can't take a `/v1` suffix. The 2.x module
therefore lives in a `v2/` subdirectory of the 1.x module, with its own
`go.mod`. This is the "major subdirectory" layout from the Go docs:

- [Go Modules: v2 and Beyond](https://go.dev/blog/v2-go-modules), section
  "Major version strategies": "The recommended strategy is to develop v2+
  modules in a directory named after the major version suffix."
- [Go Modules wiki](https://go.dev/wiki/Modules), section "Releasing Modules
  (v2 or Higher)", which also shows the tag for a module at `sub/v2/go.mod`
  is `sub/v2.1.6` — the same scheme as `sdk/v2.4.3` here.

`go build ./...` and `go test ./...` in `sdk/` skip `sdk/v2`, and the 1.x
module's download never includes it.

## One-command workflow

Every target takes `MAJOR=1` (default) or `MAJOR=2`:

```bash
make regen MAJOR=2     # pull upstream spec → trim → fern generate
make test MAJOR=2      # build + test the regenerated SDK
```

Or step-by-step:

```bash
make pull MAJOR=2       # fetch opencode's OpenAPI at the newest 2.x release
make trim MAJOR=2       # filter to allow-list → fern/apis/v2/openapi/trimmed.json
make generate MAJOR=2   # fern generate the Go SDK into sdk/v2
make help               # list all targets
```

`make pull` resolves the newest published `vMAJOR.x.y` release of
`anomalyco/opencode` and fetches the spec at that tag (`packages/sdk/openapi.json`
for 1.x, `packages/protocol/openapi.json` for 2.x). To pin a specific release
or branch instead:

```bash
make regen MAJOR=1 OPENCODE_REF=v1.17.18   # a specific release tag
make regen MAJOR=2 OPENCODE_REF=dev        # the (unstable) dev branch, for testing
```

`make generate` runs Fern's generator on Fern's servers (needs `FERN_TOKEN`).
To run the generator container in local Docker instead:

```bash
make generate MAJOR=2 FERN_FLAGS=--local
```

To regen 1.x against a locally-running opencode-serve instead of upstream:

```bash
OPENCODE_SERVER=http://127.0.0.1:4096 make pull-local trim generate
```

## Endpoint surface

Fern's free tier caps a generated API at 200 endpoints. Each line keeps the
endpoints relevant for SDK consumers.

### opencode 1.x (48 kept of 188)

| Prefix | Count | Why kept |
|---|---|---|
| `/agent` | 1 | List available agents |
| `/auth/*` | 2 | Per-provider credential set/remove |
| `/config/providers` | 1 | Provider + model catalog |
| `/global/event`, `/global/health` | 2 | SSE event stream + readiness probe |
| `/instance/dispose` | 1 | Tear down a per-directory instance |
| `/permission/*` | 2 | Non-session-scoped permission management |
| `/project/*` | 5 | Project listing, current, patch, git init |
| `/provider/*` | 4 | OAuth flows |
| `/question/*` | 3 | Question/answer interactive flow |
| `/session/*` | 27 | Full session surface (create, message, fork, revert, abort, share, todo, …) |

Dropped: `/api/*` (an early form of the 2.x API that 1.x servers also expose),
`/tui/*`, `/experimental/*`, `/mcp/*`, `/pty/*`, `/vcs/*`, `/find/*`,
`/file/*`, `/sync/*`, and individual routes like `/lsp`, `/formatter`,
`/path`, `/skill`, `/log`, `/command`, plus the demoted root `/event` and
a handful of `/global/*` server-admin routes.

### opencode 2.x (110 kept of 195)

| Prefix | Count | Why kept |
|---|---|---|
| `/api/session/*` | 39 | Full session surface (create, prompt, fork, revert, messages, forms, permissions, …) |
| `/api/experimental/session/*` | 12 | Waiting for a reply, the durable session log (SSE), import/export, instructions, terminals |
| `/api/integration/*` | 11 | Provider/integration connect flows (key, OAuth, command) |
| `/api/vcs/*` | 6 | Repository status, branches, diffs |
| `/api/credential/*`, `/api/shell/*` | 5 each | Stored credentials; shell commands and their output |
| `/api/permission/*`, `/api/worktree/*` | 4 each | Pending and saved permissions; git worktrees |
| `/api/agent`, `/api/config`, `/api/location`, `/api/mcp`, `/api/model`, `/api/project`, `/api/provider`, `/api/websearch`, `/api/fs` | 2 each | Catalogs and lookups |
| `/api/event` | 1 | SSE event stream |
| `/api/command`, `/api/form`, `/api/info`, `/api/reference`, `/api/skill` | 1 each | Lists and server info |

Dropped: the rest of `/api/experimental/*` (documented upstream as "may
change without compatibility guarantees"), `/api/pty/*` (interactive
terminals attach over a WebSocket), `/api/plugin/*`, `/api/rpc/*`,
`/api/debug/*`, `/api/pair`, `/auth/connect`, and `/api/fs/read/*` (its
literal `*` path segment can't be expressed as an SDK method).

2.x error bodies are tagged unions keyed on `_tag`, which Fern can't turn
into Go types, so every 4xx/5xx body is typed as one shared `ErrorBody` with
`_tag` and `message`. Error-specific fields (such as `sessionID`) are still
in the JSON, just not as typed fields.

## How the trim works

`scripts/trim-opencode-spec.py --major N` is a single-file script that:

1. Reads opencode's full OpenAPI from a file arg or stdin.
2. Filters paths by the allow-list for major `N` in `RULES` at the top of
   the script. Three rule types:
   - **Prefix rules** (whole subtrees), e.g. `/session` for 1.x and
     `/api/session` for 2.x. Anything opencode adds under these
     auto-flows through.
   - **Exact rules** (single paths only), e.g. `/config/providers` for 1.x.
     Used where a prefix would over-match (e.g. `/config/*` would pull in
     `/config` GET/PATCH which we don't want).
   - **Deny rules**: prefixes dropped even when a prefix rule matched them.
3. For 2.x, replaces every 4xx/5xx JSON body with the shared `ErrorBody`,
   and types each SSE stream (`/api/event`, the session log) as its event
   payload. The 2.x spec describes each frame as an `{id, event, data}`
   envelope with `data` as a JSON string, but the server sends the event
   object itself as each `data:` line, which is what Fern decodes.
4. Transitively walks `$ref` chains through `components/schemas`, keeping
   only schemas reachable from the kept paths.
5. Injects discriminators on `anyOf` unions where every variant pins a
   `type`/`role`/`status` value (flattening unions nested inside unions),
   so Fern generates correct union decoding. Event types the SDK doesn't
   know yet decode to an empty value instead of failing the stream.
   For 2.x, unions Fern still couldn't tell apart are merged: variants
   sharing a `type` value become one object (the three compaction messages
   become one `SessionMessageCompaction` with a `Status`), and unions with
   no usable discriminator become one object with all their fields.
   Without this, Fern decodes such a union by trying each variant in order,
   and the first one accepts every object. Hand-written regression tests
   for this live in `sdk/v2/union_decoding_test.go` (kept across regens by
   `sdk/v2/.fernignore`).
6. Writes the trimmed spec to stdout. Stats (kept / dropped counts) go to
   stderr.

The intent is to be self-maintaining: opencode adds an endpoint under a kept
prefix, it auto-flows through; adds under any other prefix, it auto-drops.
Allow-lists only change when a consumer needs to opt into a new area.

## Automated regeneration

`.github/workflows/regen.yml` runs daily (03:00 UTC) and on manual
`workflow_dispatch`, with one job per major, run one after the other. Each
job resolves the newest upstream release of its line; if the mirrored
`sdk/v<version>` tag already exists it exits early. Otherwise it runs
`make regen && make test` for that major, and — only if build and tests
pass — commits the regenerated SDK to `main`, tags it `sdk/v<version>`, and
creates a GitHub release. As upstream does, the "Latest" release badge stays
on the 1.x line.

Published tags are never moved or deleted: the Go checksum database has
already recorded them. A broken release is withdrawn instead with a `retract`
directive, listed in `scripts/retract/v<major>.txt`. Fern rewrites `go.mod`
on every generate, so `make generate` appends that file to it. Go reads
retractions from the newest version of a module, so a retraction takes effect
with the next tag; `go get` then skips the retracted versions and
`go list -m -u` warns anyone still on one.

## Repo layout

```
opencode-go-sdk/
├── README.md
├── Makefile                          one-command regen workflow (MAJOR=1|2)
├── .github/workflows/regen.yml       daily + on-demand CI regen, one job per major
├── fern/
│   ├── fern.config.json              Fern org + CLI version
│   └── apis/
│       ├── v1/                       opencode 1.x
│       │   ├── generators.yml            Go generator config → ../../../sdk
│       │   └── openapi/trimmed.json      produced by `make trim MAJOR=1` (committed)
│       └── v2/                       opencode 2.x
│           ├── generators.yml            Go generator config → ../../../sdk/v2
│           └── openapi/trimmed.json      produced by `make trim MAJOR=2` (committed)
├── scripts/
│   ├── resolve-upstream-release.py   newest upstream release tag for a major
│   ├── retract/v2.txt                `retract` block appended to sdk/v2/go.mod
│   └── trim-opencode-spec.py         per-major allow-list filter + schema pruner
├── specs/
│   ├── opencode-v1.json              produced by `make pull MAJOR=1` (committed)
│   └── opencode-v2.json              produced by `make pull MAJOR=2` (committed)
└── sdk/                              ← the generated 1.x Go module
    ├── go.mod                            module github.com/acksell/opencode-go-sdk/sdk
    ├── .fernignore                       keeps 1.x generation from deleting v2/
    ├── client/, session/, project/, …    one package per resource
    ├── core/, option/, internal/         shared HTTP + request-option plumbing
    └── v2/                           ← the generated 2.x Go module
        ├── go.mod                        module github.com/acksell/opencode-go-sdk/sdk/v2
        └── client/, session/, …
```

The pulled specs and trimmed specs are checked in so the SDK output is
reproducible from source. Diffs between regens make it easy to see what
changed upstream. The contents of `sdk/` are also checked in so consumers
can `go get` without running Fern themselves.

## Editing the allow-list

If a consumer needs a new endpoint, edit that major's entry in `RULES` at
the top of `scripts/trim-opencode-spec.py`. Prefer extending an existing
prefix over adding exact paths — keeps the allow-list short and
forward-compatible. Then `make regen MAJOR=N` to rebuild.

Want an endpoint added or something else changed? Open an issue — the SDK aims
to stay fully automated, so changes land in the trim config rather than in
hand-edited output.

## Versions to bump periodically

Version pins live in `fern/`:

| File | Field | What it tracks | How to bump |
|---|---|---|---|
| `fern.config.json` | `version` | the `fern-api` CLI on npm — Fern auto-installs this when you run any `fern` command | `npm view fern-api version` then edit the file |
| `apis/v1/generators.yml`, `apis/v2/generators.yml` | `version:` under `fernapi/fern-go-sdk` | the Docker tag of the Go generator | `fern generator upgrade --include-major` — auto-resolves and applies any required migrations |

After bumping either, run `make check` (= `fern check`) to validate the
config + specs against the new versions before generating.

## Consuming the SDK

```go
import (
    // opencode 1.x
    opencodeclient "github.com/acksell/opencode-go-sdk/sdk/client"
    "github.com/acksell/opencode-go-sdk/sdk/session"
)
```

```go
import (
    // opencode 2.x
    opencodeclient "github.com/acksell/opencode-go-sdk/sdk/v2/client"
    "github.com/acksell/opencode-go-sdk/sdk/v2/session"
)
```

Moving from 1.x to 2.x is more than an import change: opencode 2.x's server
API has new contracts (see upstream's
[migration guide](https://opencode.ai/docs/migrate-v1)).

For a local-checkout dev loop (no GitHub round-trip), add a `replace`
directive in your `go.mod` pointing at this repo's SDK directory:

```
replace github.com/acksell/opencode-go-sdk/sdk => /path/to/opencode-go-sdk/sdk
replace github.com/acksell/opencode-go-sdk/sdk/v2 => /path/to/opencode-go-sdk/sdk/v2
```

---

_Not affiliated with opencode._
