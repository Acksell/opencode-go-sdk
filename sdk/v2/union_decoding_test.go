// Hand-written regression tests, kept across regens by sdk/v2/.fernignore.
//
// Fern decodes a union without a discriminator by trying each variant in
// order, and every generated struct accepts any JSON object, so the first
// variant always won (issue #13: every message decoded as the first message
// type). scripts/trim-opencode-spec.py makes these unions discriminable; these
// tests check each wire shape lands in the variant its fields belong to.

package api

import (
	"encoding/json"
	"testing"

	"github.com/stretchr/testify/require"
)

func TestSessionMessageInfoDecodesByType(t *testing.T) {
	// One message per upstream variant, with only the fields the spec
	// requires (the hardest case for anything that matches on fields).
	cases := []struct {
		name string
		json string
		set  func(m *SessionMessageInfo) bool
	}{
		{"agent-switched", `{"id":"msg_1","time":{"created":1000},"type":"agent-switched","agent":"build"}`,
			func(m *SessionMessageInfo) bool { return m.GetAgentSwitched() != nil }},
		{"model-switched", `{"id":"msg_1","time":{"created":1000},"type":"model-switched","model":{"id":"m","providerID":"p"}}`,
			func(m *SessionMessageInfo) bool { return m.GetModelSwitched() != nil }},
		{"location-switched", `{"id":"msg_1","time":{"created":1000},"type":"location-switched","location":{"directory":"/w"}}`,
			func(m *SessionMessageInfo) bool { return m.GetLocationSwitched() != nil }},
		{"user", `{"id":"msg_1","time":{"created":1000},"type":"user","text":"hello"}`,
			func(m *SessionMessageInfo) bool { return m.GetUser() != nil }},
		{"synthetic without description", `{"id":"msg_1","time":{"created":1000},"type":"synthetic","text":"continue"}`,
			func(m *SessionMessageInfo) bool { return m.GetSynthetic() != nil }},
		{"system", `{"id":"msg_1","time":{"created":1000},"type":"system","text":"note"}`,
			func(m *SessionMessageInfo) bool { return m.GetSystem() != nil }},
		{"skill", `{"id":"msg_1","time":{"created":1000},"type":"skill","skill":"s","name":"n","text":"t"}`,
			func(m *SessionMessageInfo) bool { return m.GetSkill() != nil }},
		{"shell", `{"id":"msg_1","time":{"created":1000},"type":"shell","shellID":"sh","command":"ls","status":"running"}`,
			func(m *SessionMessageInfo) bool { return m.GetShell() != nil }},
		{"assistant", `{"id":"msg_1","time":{"created":1000},"type":"assistant","agent":"build","model":{"id":"m","providerID":"p"},"content":[]}`,
			func(m *SessionMessageInfo) bool { return m.GetAssistant() != nil }},
		{"compaction running", `{"id":"msg_1","time":{"created":1000},"type":"compaction","status":"running","reason":"auto","summary":""}`,
			func(m *SessionMessageInfo) bool {
				return m.GetCompaction() != nil && m.GetCompaction().GetStatus() == SessionMessageCompactionStatusRunning
			}},
		{"compaction completed, required keys only", `{"id":"msg_1","time":{"created":1000},"type":"compaction","status":"completed","reason":"auto","summary":"s"}`,
			func(m *SessionMessageInfo) bool {
				return m.GetCompaction() != nil && m.GetCompaction().GetStatus() == SessionMessageCompactionStatusCompleted
			}},
		{"compaction failed", `{"id":"msg_1","time":{"created":1000},"type":"compaction","status":"failed","reason":"manual","error":{"type":"e","message":"m"}}`,
			func(m *SessionMessageInfo) bool {
				return m.GetCompaction() != nil && m.GetCompaction().GetStatus() == SessionMessageCompactionStatusFailed &&
					m.GetCompaction().GetError() != nil
			}},
		{"idle", `{"id":"msg_1","time":{"created":1000},"type":"idle","outcome":"succeeded"}`,
			func(m *SessionMessageInfo) bool { return m.GetIdle() != nil }},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			var m SessionMessageInfo
			require.NoError(t, json.Unmarshal([]byte(tc.json), &m))
			require.True(t, tc.set(&m), "decoded into the wrong variant: %+v", m)
			// Exactly one variant is set.
			set := 0
			for _, v := range []bool{
				m.GetAgentSwitched() != nil, m.GetModelSwitched() != nil, m.GetLocationSwitched() != nil,
				m.GetUser() != nil, m.GetSynthetic() != nil, m.GetSystem() != nil, m.GetSkill() != nil,
				m.GetShell() != nil, m.GetAssistant() != nil, m.GetCompaction() != nil, m.GetIdle() != nil,
			} {
				if v {
					set++
				}
			}
			require.Equal(t, 1, set)
		})
	}
}

func TestSessionMessageInfoUnknownTypeDoesNotFail(t *testing.T) {
	// A message type added upstream after this SDK was generated must not
	// break MessageList for every other message.
	var m SessionMessageInfo
	require.NoError(t, json.Unmarshal([]byte(`{"id":"msg_1","time":{"created":1000},"type":"from-the-future"}`), &m))
	require.Equal(t, "from-the-future", m.GetType())
}

func TestConfigUnionsKeepTheirFields(t *testing.T) {
	// These unions had no usable discriminator and are now one object each;
	// before, the second variant's fields were silently dropped.
	var r ConfigModelReasoning
	require.NoError(t, json.Unmarshal([]byte(`{"supported":true,"toggle":true,"effort":["low","high"]}`), &r))
	require.True(t, r.GetSupported())
	require.Equal(t, []string{"low", "high"}, r.GetEffort())

	var info ConfigInfoEncoded
	require.NoError(t, json.Unmarshal([]byte(`{
		"references": {"docs": "https://example.com", "repo": {"repository": "github.com/a/b", "branch": "main"}, "local": {"path": "/src"}},
		"lsp": {"gopls": {"command": ["gopls"]}, "pyright": {"disabled": true}}
	}`), &info))
	refs := info.GetReferences()
	require.Equal(t, "https://example.com", refs["docs"].GetString())
	require.Equal(t, "github.com/a/b", *refs["repo"].GetConfigReference().Repository)
	require.Equal(t, "/src", *refs["local"].GetConfigReference().Path)
	lsp := info.GetLsp().GetStringConfigInfoEncodedLspOneValueMap()
	require.Equal(t, []string{"gopls"}, lsp["gopls"].GetCommand())
	require.True(t, *lsp["pyright"].Disabled)
}
