module github.com/acksell/opencode-go-sdk/sdk/v2

go 1.21

require github.com/google/uuid v1.6.0

require github.com/stretchr/testify v1.8.4

require gopkg.in/yaml.v3 v3.0.1 // indirect

require (
	github.com/davecgh/go-spew v1.1.1 // indirect
	github.com/pmezard/go-difflib v1.0.0 // indirect
)

// Appended by `make generate` from scripts/retract/v2.txt (Fern rewrites go.mod).
retract (
	v2.4.4 // SessionMessageInfo decodes every message as the first variant (issue #13).
	v2.4.3 // SessionMessageInfo decodes every message as the first variant (issue #13).
)
