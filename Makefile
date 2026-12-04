SHELL := bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := help

# Which opencode major version to work on. opencode 1.x and 2.x have
# different server APIs, so each major has its own spec, Fern API, trim
# allow-list and Go module:
#
#   MAJOR=1   specs/opencode-v1.json → fern/apis/v1 → sdk/     (…/sdk)
#   MAJOR=2   specs/opencode-v2.json → fern/apis/v2 → sdk/v2/  (…/sdk/v2)
MAJOR ?= 1

ifeq ($(MAJOR),1)
SDK_DIR := sdk
UPSTREAM_SPEC_PATH := packages/sdk/openapi.json
else ifeq ($(MAJOR),2)
SDK_DIR := sdk/v2
UPSTREAM_SPEC_PATH := packages/protocol/openapi.json
else
$(error unsupported MAJOR=$(MAJOR); expected 1 or 2)
endif

SPEC := specs/opencode-v$(MAJOR).json
FERN_API := v$(MAJOR)
TRIMMED := fern/apis/$(FERN_API)/openapi/trimmed.json

# Which upstream ref to generate from. Defaults to the newest published
# release of anomalyco/opencode for MAJOR (the repo used to live at
# sst/opencode — that's stale). Override for testing, e.g.
# `make regen OPENCODE_REF=dev`.
OPENCODE_REF ?= latest
OPENCODE_REPO := anomalyco/opencode

# Extra flags for `fern generate`, e.g. FERN_FLAGS=--local to run the
# generator container in local Docker instead of on Fern's servers.
FERN_FLAGS ?=

# Alternative: pull from a locally-running opencode-serve instance.
# Use `make pull-local` to switch over.
OPENCODE_SERVER ?= http://127.0.0.1:4096

.PHONY: regen
regen: pull trim generate   ## pull upstream spec → trim → fern generate (MAJOR=1|2)

.PHONY: pull
pull:   ## fetch opencode's OpenAPI at OPENCODE_REF (default: newest MAJOR release)
	@ref="$(OPENCODE_REF)"; \
	if [ "$$ref" = "latest" ]; then \
	  ref="$$(python3 scripts/resolve-upstream-release.py $(MAJOR))"; \
	  echo "→ resolved newest v$(MAJOR) release: $$ref"; \
	fi; \
	url="https://raw.githubusercontent.com/$(OPENCODE_REPO)/$$ref/$(UPSTREAM_SPEC_PATH)"; \
	echo "→ fetching $$url"; \
	mkdir -p specs; \
	curl -fsSL "$$url" >$(SPEC); \
	echo "  wrote $(SPEC) ($$(wc -c <$(SPEC)) bytes)"

.PHONY: pull-local
pull-local:   ## fetch from a running opencode 1.x serve (OPENCODE_SERVER, default :4096)
	@[ "$(MAJOR)" = 1 ] || { echo "pull-local only supports MAJOR=1 (opencode 2.x serves no /doc)"; exit 1; }
	@echo "→ fetching $(OPENCODE_SERVER)/doc"
	@curl -fsS "$(OPENCODE_SERVER)/doc" >$(SPEC)
	@echo "  wrote $(SPEC)"

.PHONY: trim
trim:   ## filter the pulled spec to MAJOR's allow-list → fern/apis/vMAJOR/openapi/trimmed.json
	@mkdir -p $(dir $(TRIMMED))
	@python3 scripts/trim-opencode-spec.py --major $(MAJOR) $(SPEC) >$(TRIMMED)

# sdk/v2 is a separate module nested inside sdk/. sdk/.fernignore keeps
# Fern's v1 output step from deleting it; the guard fails loudly if that
# ever stops working, rather than committing a deleted v2 SDK.
# Published versions withdrawn with a go.mod `retract` directive. Fern
# rewrites go.mod on every generate, so the directive lives in
# scripts/retract/vMAJOR.txt and is appended here after generation. Go only
# reads retractions from the newest version of a module, so they take effect
# once the next version is tagged.
RETRACT := scripts/retract/v$(MAJOR).txt

.PHONY: generate
generate:   ## run fern generate for MAJOR's API into its SDK directory
	@had_v2=0; [ -f sdk/v2/go.mod ] && had_v2=1; \
	(cd fern && fern generate --api $(FERN_API) --group local --force $(FERN_FLAGS)); \
	if [ "$$had_v2" = 1 ] && [ ! -f sdk/v2/go.mod ]; then \
	  echo "error: generating $(FERN_API) deleted sdk/v2 — check sdk/.fernignore"; exit 1; \
	fi; \
	if [ -f $(RETRACT) ] && ! grep -q '^retract' $(SDK_DIR)/go.mod; then \
	  cat $(RETRACT) >>$(SDK_DIR)/go.mod; \
	fi

.PHONY: check
check:   ## validate the Fern config + trimmed specs without generating
	@cd fern && fern check

# The fern-generated tests under <sdk>/<tag>/<tag>_test exercise the SDK
# against a WireMock server preloaded with stub mappings (both generated into
# <sdk>/wiremock/). We boot that compose stack, point the tests at the
# dynamically-mapped host port via WIREMOCK_URL, and always tear it down.
# `go test ./...` in sdk/ skips sdk/v2, which is its own module.
WIREMOCK_COMPOSE := $(CURDIR)/$(SDK_DIR)/wiremock/docker-compose.test.yml

.PHONY: test
test:   ## build + test MAJOR's generated Go SDK (boots WireMock for the generated tests)
	@cd $(SDK_DIR) && go build ./...
	@trap 'docker compose -f $(WIREMOCK_COMPOSE) down' EXIT; \
		docker compose -f $(WIREMOCK_COMPOSE) up -d --wait; \
		port="$$(docker compose -f $(WIREMOCK_COMPOSE) port wiremock 8080 | sed 's/.*://')"; \
		cd $(SDK_DIR) && WIREMOCK_URL="http://127.0.0.1:$$port" go test ./...

.PHONY: clean
clean:   ## remove MAJOR's pulled spec + trimmed-spec intermediate
	@rm -f $(SPEC) $(TRIMMED)

.PHONY: help
help:   ## list available targets
	@awk -F'##' '/^[a-zA-Z_-]+:.*##/ { sub(/:.*/, "", $$1); printf "  \033[36m%-22s\033[0m %s\n", $$1, $$2 }' $(MAKEFILE_LIST)
