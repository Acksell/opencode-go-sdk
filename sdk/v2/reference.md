# Reference
## server
<details><summary><code>client.Server.Info() -> *v2.ServerInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the server identity, connection URLs, paths, and readiness status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
client.Server.Info(
        context.TODO(),
    )
}
```
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## location
<details><summary><code>client.Location.Get() -> *v2.LocationPublicInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolve the requested location or the server default location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.LocationGetRequest{}
client.Location.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.LocationGetRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Location.Reload() -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shut down and rebuild every loaded location. Pending permissions and forms are cancelled; running sessions continue with fresh services at the next step boundary. Emits location.shutdown for client recovery and responds once all replacement builds settle.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
client.Location.Reload(
        context.TODO(),
    )
}
```
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## agent
<details><summary><code>client.Agent.List() -> *v2.AgentListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve currently registered agents.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.AgentListRequest{}
client.Agent.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.AgentListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Agent.Get(AgentID) -> *v2.AgentGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a single currently registered agent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.AgentGetRequest{
        AgentID: "agentID",
    }
client.Agent.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agentID:** `v2.AgentID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.AgentGetRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## session
<details><summary><code>client.Session.List() -> *v2.SessionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve sessions in the requested order. Items keep that order across pages; use cursor.next or cursor.previous to move through the ordered list.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionListRequest{}
client.Session.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `*string` — Maximum number of sessions to return. Defaults to the newest 50 sessions.
    
</dd>
</dl>

<dl>
<dd>

**order:** `*v2.SessionListRequestOrder` — Session order for the first page. Use desc for newest first or asc for oldest first.
    
</dd>
</dl>

<dl>
<dd>

**search:** `*string` — Only sessions whose title contains this text, ignoring case. % and _ act as wildcards.
    
</dd>
</dl>

<dl>
<dd>

**parentID:** `*v2.SessionListRequestParentID` — Filter by parent session. Use null to return only root sessions.
    
</dd>
</dl>

<dl>
<dd>

**archived:** `*v2.SessionListRequestArchived` — Filter by archive state. Use true to return only archived sessions or false to exclude them. Omit to include both.
    
</dd>
</dl>

<dl>
<dd>

**directory:** `*v2.AbsolutePath` — Only sessions whose directory is exactly this absolute path.
    
</dd>
</dl>

<dl>
<dd>

**project:** `*v2.ProjectID` 
    
</dd>
</dl>

<dl>
<dd>

**subpath:** `*v2.RelativePath` — With project, only sessions at this path relative to the project directory.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `*v2.SessionsCursor` — Opaque cursor from a previous page's cursor.next or cursor.previous. It carries that page's filters and order, so other filters are ignored.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Create(request) -> *v2.SessionCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a session at the requested location. A parentID creates a linked child session at its parent's location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionCreateRequest{}
client.Session.Create(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `*v2.SessionID` — If a session with this ID already exists, it is returned unchanged, so retries are safe.
    
</dd>
</dl>

<dl>
<dd>

**parentID:** `*v2.SessionID` — Creates a child session at the parent's location. Each time the child finishes running, it sends its last reply to the parent as a `<background-result kind="subagent">` message and wakes the parent, unless the parent has a staged revert.
    
</dd>
</dl>

<dl>
<dd>

**title:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**agent:** `*v2.AgentID` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `*v2.ModelRef` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.LocationPublicRef` — Defaults to the server's working directory. Ignored when parentID is set.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `*v2.SessionMetadata` — Opaque to OpenCode. Child sessions inherit the parent's metadata unless you pass your own.
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `*v2.PermissionRuleset` — Applied on top of the agent's rules. Child sessions inherit the parent's rules unless you pass your own.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionStats() -> *v2.ExperimentalSessionStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aggregate local session activity, usage, and tool reliability for a time range.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionStatsRequest{}
client.Session.ExperimentalSessionStats(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**from:** `*string` — Start of the range in Unix milliseconds, inclusive. Defaults to the earliest recorded message.
    
</dd>
</dl>

<dl>
<dd>

**to:** `*string` — End of the range in Unix milliseconds, exclusive. Defaults to now.
    
</dd>
</dl>

<dl>
<dd>

**project:** `*v2.ProjectID` 
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `*string` — IANA time zone used to group activity by day. Defaults to UTC.
    
</dd>
</dl>

<dl>
<dd>

**tools:** `*v2.ExperimentalSessionStatsRequestTools` — How much tool usage to report: none, summary totals, or per-tool detail. Defaults to summary.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionImport(request) -> *v2.ExperimentalSessionImportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Import a projected session transcript at the requested location. Accepts transcripts exported by earlier releases. If parentID is supplied, the parent session must already exist; import parents before children.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionImportRequest{
        Info: &v2.SessionInfo{
            ID: "id",
            ProjectID: "projectID",
            Cost: 1.1,
            Tokens: &v2.TokenUsageInfo{
                Input: 1.1,
                Output: 1.1,
                Reasoning: 1.1,
                Cache: &v2.TokenUsageInfoCache{
                    Read: 1.1,
                    Write: 1.1,
                },
            },
            Time: &v2.SessionInfoTime{
                Created: 1.1,
                Updated: 1.1,
            },
            Location: &v2.LocationPublicRef{
                Directory: "directory",
            },
        },
        Messages: []any{},
    }
client.Session.ExperimentalSessionImport(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**info:** `*v2.SessionInfo` 
    
</dd>
</dl>

<dl>
<dd>

**messages:** `[]any` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.LocationPublicRef` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionExport(SessionID) -> *v2.ExperimentalSessionExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export a complete projected session transcript.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionExportRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionExport(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**sanitize:** `*v2.ExperimentalSessionExportRequestSanitize` — Set to true to redact titles, message text, file data, paths and metadata from the export.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Active() -> *v2.SessionActiveResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the sessions whose agent is running right now in this server process. Sessions missing from the result are idle.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
client.Session.Active(
        context.TODO(),
    )
}
```
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Get(SessionID) -> *v2.SessionGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a session by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionGetRequest{
        SessionID: "sessionID",
    }
client.Session.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Remove(SessionID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a session and its child sessions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionRemoveRequest{
        SessionID: "sessionID",
    }
client.Session.Remove(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Update(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update mutable session properties.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionUpdateRequest{
        SessionID: "sessionID",
    }
client.Session.Update(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `*v2.SessionMetadata` 
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `*v2.PermissionRuleset` 
    
</dd>
</dl>

<dl>
<dd>

**archived:** `*bool` — Archive the session with true or restore it with false. Repeating the current state is a no-op.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Fork(SessionID, request) -> *v2.SessionForkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a child session with this session's history before a message. Omit before to copy the full history.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionForkRequest{
        SessionID: "sessionID",
    }
client.Session.Fork(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**before:** `*v2.SessionMessageID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionSideList(SessionID) -> *v2.ExperimentalSessionSideListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the session's /btw side threads, newest first. Experimental: may change without compatibility guarantees.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionSideListRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionSideList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionSideCreate(SessionID, request) -> *v2.ExperimentalSessionSideCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fork the session's current context into a /btw side thread, titled and prompted with the question. The thread blocks edit tools (shell follows the session's rules), can hand work to the session, and is listed only with its session's side threads. Returns once the question is queued. Experimental: may change without compatibility guarantees.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionSideCreateRequest{
        SessionID: "sessionID",
        Question: "question",
    }
client.Session.ExperimentalSessionSideCreate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**question:** `string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionSideMetadata(SessionID) -> *v2.ExperimentalSessionSideMetadataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the main session and current selection of a /btw thread, or null for an ordinary session or fork. Experimental: may change without compatibility guarantees.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionSideMetadataRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionSideMetadata(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Switchagent(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the agent the session uses from its next model call on.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionSwitchAgentRequest{
        SessionID: "sessionID",
        Agent: "agent",
    }
client.Session.Switchagent(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**agent:** `v2.AgentID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Switchmodel(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the model the session uses from its next model call on.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionSwitchModelRequest{
        SessionID: "sessionID",
        Model: &v2.ModelRef{
            ID: "id",
            ProviderID: "providerID",
        },
    }
client.Session.Switchmodel(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `*v2.ModelRef` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Move(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Move a session to another project directory at the requested delivery boundary.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionMoveRequest{
        SessionID: "sessionID",
        Directory: "directory",
    }
client.Session.Move(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**directory:** `v2.AbsolutePath` 
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `*v2.SessionInboxDelivery` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Prompt(SessionID, request) -> *v2.SessionPromptResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send a user message and start the agent unless resume is false. Returns once the message is queued, not when the agent finishes: wait with POST /api/experimental/session/:sessionID/wait or the session.execution.* events, then read the reply with GET /api/session/:sessionID/message.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionPromptRequest{
        SessionID: "sessionID",
        Text: "text",
    }
client.Session.Prompt(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `*v2.SessionMessageID` — Sending the same ID again returns the original item instead of adding a second one, so retries are safe. Reusing it in another session or for another kind of item fails with 409.
    
</dd>
</dl>

<dl>
<dd>

**text:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**files:** `[]*v2.PromptInputFileAttachment` 
    
</dd>
</dl>

<dl>
<dd>

**agents:** `[]*v2.PromptAgentAttachment` 
    
</dd>
</dl>

<dl>
<dd>

**skills:** `[]*v2.PromptInputSkillAttachment` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `map[string]any` — Stored on the message. The model doesn't see it.
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `*v2.SessionInboxDelivery` 
    
</dd>
</dl>

<dl>
<dd>

**resume:** `*bool` — false adds the message to the inbox without starting the agent; it is delivered the next time the session runs.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Command(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run a named command in the session. Most commands send a prompt, so like session.prompt this returns before the agent finishes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionCommandRequest{
        SessionID: "sessionID",
        Name: "name",
        Text: "text",
    }
client.Session.Command(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `string` — The command's arguments.
    
</dd>
</dl>

<dl>
<dd>

**files:** `[]*v2.PromptInputFileAttachment` 
    
</dd>
</dl>

<dl>
<dd>

**agents:** `[]*v2.PromptAgentAttachment` 
    
</dd>
</dl>

<dl>
<dd>

**skills:** `[]*v2.PromptInputSkillAttachment` 
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `*v2.SessionInboxDelivery` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionSkill(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Activate a skill for a session by appending a skill message and resuming execution.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionSkillRequest{
        SessionID: "sessionID",
        ID: "id",
    }
client.Session.ExperimentalSessionSkill(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `v2.SkillID` 
    
</dd>
</dl>

<dl>
<dd>

**resume:** `*bool` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Synthetic(SessionID, request) -> *v2.SessionSyntheticResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a message the model reads as user input but the user didn't type, such as a notification. Starts the agent unless resume is false or the session has a staged revert.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionSyntheticRequest{
        SessionID: "sessionID",
        Text: "text",
    }
client.Session.Synthetic(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `*v2.SessionMessageID` — Sending the same ID again returns the original item instead of adding a second one, so retries are safe. Reusing it in another session or for another kind of item fails with 409.
    
</dd>
</dl>

<dl>
<dd>

**text:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `*string` — Short label shown in the transcript instead of the full text.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `map[string]any` — Stored on the message. The model doesn't see it.
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `*v2.SessionInboxDelivery` 
    
</dd>
</dl>

<dl>
<dd>

**resume:** `*bool` — false adds the message to the inbox without starting the agent; it is delivered the next time the session runs.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Shell(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Execute one shell command in the session's working directory. Emits a shell.started event before execution and a shell.ended event with the merged output after.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionShellRequest{
        SessionID: "sessionID",
        Command: "command",
    }
client.Session.Shell(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `*v2.SessionMessageID` 
    
</dd>
</dl>

<dl>
<dd>

**command:** `string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Compact(SessionID, request) -> *v2.SessionCompactResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queue a summary of the session's history. Steers by default: it runs before the next model call, ahead of queued messages.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionCompactRequest{
        SessionID: "sessionID",
    }
client.Session.Compact(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `*v2.SessionMessageID` 
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `*v2.SessionInboxDelivery` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionWait(SessionID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Wait until the session's agent stops running in this server process. Returns at once when idle. Experimental: may change without compatibility guarantees.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionWaitRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionWait(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.RevertStage(SessionID, request) -> *v2.SessionRevertStageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stage or move a reversible session boundary and optionally apply its file changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionRevertStageRequest{
        SessionID: "sessionID",
        MessageID: "messageID",
    }
client.Session.RevertStage(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**messageID:** `v2.SessionMessageID` 
    
</dd>
</dl>

<dl>
<dd>

**files:** `*bool` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.RevertClear(SessionID) -> error</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionRevertClearRequest{
        SessionID: "sessionID",
    }
client.Session.RevertClear(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.RevertCommit(SessionID) -> error</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionRevertCommitRequest{
        SessionID: "sessionID",
    }
client.Session.RevertCommit(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionContextUsage(SessionID) -> *v2.ExperimentalSessionContextUsageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Experimental: may change without compatibility guarantees. Compute per-step provider-delta context occupancy and bucket breakdown for a session's active epoch.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionContextUsageRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionContextUsage(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**topItems:** `*string` — Maximum number of top items returned per bucket (1-50). Defaults to 12.
    
</dd>
</dl>

<dl>
<dd>

**includeText:** `*v2.ExperimentalSessionContextUsageRequestIncludeText` — When true, include verbatim text/JSON bodies on prompt.system[] and prompt.tools[] entries. Defaults to false.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionContextRaw(SessionID) -> *v2.ExperimentalSessionContextRawResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Experimental: may change without compatibility guarantees. Return a lightweight wire-ordered index of system prompt slices, tool definitions, and active epoch messages.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionContextRawRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionContextRaw(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**includePrompt:** `*v2.ExperimentalSessionContextRawRequestIncludePrompt` — When true, embed verbatim text on system and tools parts only (message bodies stay lazy). Defaults to false.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionAsset(SessionID) -> *v2.SessionAssetListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Experimental: may change without compatibility guarantees. Behind the session_asset flag; 503 while it is off. List the images, videos, audio files and documents a session's transcript shows, oldest first: user attachments, tool files, documents the read tool read, generated media, files finished replies name that exist, and media files and documents the write tool wrote. Text files, as Markdown, plain text and code, are not listed. Leaves out messages at or after a staged revert. session.asset.added, session.asset.updated and session.asset.removed events keep a listed session current; staging or clearing a revert changes what this returns without them, so list again on session.revert.staged and session.revert.cleared.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionAssetRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionAsset(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**type_:** `*v2.ExperimentalSessionAssetRequestType` — Only these types. Repeat it for several, as in type=image&type=video.
    
</dd>
</dl>

<dl>
<dd>

**order:** `*v2.SessionAssetOrder` — asc, oldest first (the default), or desc, newest first.
    
</dd>
</dl>

<dl>
<dd>

**counts:** `*v2.ExperimentalSessionAssetRequestCounts` — When true, also return how many images, videos, audio files and documents match the other filters, for tab badges.
    
</dd>
</dl>

<dl>
<dd>

**source:** `*v2.SessionAssetSource` 
    
</dd>
</dl>

<dl>
<dd>

**messageID:** `*v2.SessionMessageID` — Only the assets this message shows.
    
</dd>
</dl>

<dl>
<dd>

**distinct:** `*v2.ExperimentalSessionAssetRequestDistinct` — Only the first appearance of each file, by key, whatever the order. Defaults to false.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `*string` — Maximum number of assets to return. Defaults to 100.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `*v2.SessionAssetListCursor` — Opaque cursor from a previous page's cursor.next, with the same filters.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Context(SessionID) -> *v2.SessionContextResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the active context messages for a session (all messages after the last compaction).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionContextRequest{
        SessionID: "sessionID",
    }
client.Session.Context(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Diff(SessionID) -> *v2.SessionDiffResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Structured per-file diffs of the files a turn changed. A turn runs from the first prompt after the session was last idle until its next idle marker, so prompts steered in while it was busy belong to the same turn; `to` extends the range through a later turn. Compares the range's first recorded snapshot with its last; a step still running in the active session compares against the working copy. Ranges that span a location change are rejected. In sessions without any idle marker, a prompt's turn spans until the next user message.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionDiffRequest{
        SessionID: "sessionID",
    }
client.Session.Diff(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**from:** `*v2.SessionMessageID` — User message whose turn to diff. Defaults to the turn of the newest user message.
    
</dd>
</dl>

<dl>
<dd>

**to:** `*v2.SessionMessageID` — Later user message whose turn ends the range. Defaults to the turn of `from` alone.
    
</dd>
</dl>

<dl>
<dd>

**context:** `*string` — Unchanged lines around each hunk. Omit for full-file patches.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.InboxList(SessionID) -> *v2.SessionInboxListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List user, synthetic, compaction and move items not yet delivered to the agent, oldest first. Delivered user and synthetic items move to session.message.list.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionInboxListRequest{
        SessionID: "sessionID",
    }
client.Session.InboxList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.InboxCancel(SessionID, InboxID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel an inbox item that has not yet been delivered. Unavailable items are a no-op.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionInboxCancelRequest{
        SessionID: "sessionID",
        InboxID: "inboxID",
    }
client.Session.InboxCancel(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**inboxID:** `v2.SessionMessageID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.InboxUpdate(SessionID, InboxID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change a pending inbox item's delivery mode. Steering wakes session execution.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionInboxUpdateRequest{
        SessionID: "sessionID",
        InboxID: "inboxID",
        Delivery: v2.SessionInboxDeliverySteer,
    }
client.Session.InboxUpdate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**inboxID:** `v2.SessionMessageID` 
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `*v2.SessionInboxDelivery` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionInstructionsEntryList(SessionID) -> *v2.ExperimentalSessionInstructionsEntryListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List API-managed instruction entries attached to the session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionInstructionsEntryListRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionInstructionsEntryList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionInstructionsEntryPut(SessionID, Key, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Attach or replace one durable instruction entry. Changes announce as updates at the next step boundary.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionInstructionsEntryPutRequest{
        SessionID: "sessionID",
        Key: "key",
        Value: map[string]any{
            "key": "value",
        },
    }
client.Session.ExperimentalSessionInstructionsEntryPut(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `v2.InstructionEntryKey` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `any` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionInstructionsEntryRemove(SessionID, Key) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove one instruction entry; the removal is announced to the model at the next step boundary.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionInstructionsEntryRemoveRequest{
        SessionID: "sessionID",
        Key: "key",
    }
client.Session.ExperimentalSessionInstructionsEntryRemove(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `v2.InstructionEntryKey` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Generate(SessionID, request) -> *v2.SessionGenerateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate transient text from the current session context without mutating session history. Its tokens and cost count toward the session's totals.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionGenerateRequest{
        SessionID: "sessionID",
        Prompt: "prompt",
    }
client.Session.Generate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**files:** `[]*v2.PromptInputFileAttachment` 
    
</dd>
</dl>

<dl>
<dd>

**skills:** `[]*v2.PromptInputSkillAttachment` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.ExperimentalSessionLog(SessionID) -> v2.SessionLogItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Experimental durable session event log. Reads events after an exclusive aggregate sequence and continues with live events when follow=true.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalSessionLogRequest{
        SessionID: "sessionID",
    }
client.Session.ExperimentalSessionLog(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**after:** `*string` — Only return events after this sequence number.
    
</dd>
</dl>

<dl>
<dd>

**follow:** `*v2.ExperimentalSessionLogRequestFollow` — Set to true to keep the stream open and send live events after the stored ones.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Interrupt(SessionID) -> *v2.SessionInterruptResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stop the session's agent if it is running in this server process; interrupted=false means nothing was running. With resume=true it continues with pending steer items, compaction and moves, while queued messages keep waiting.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionInterruptRequest{
        SessionID: "sessionID",
    }
client.Session.Interrupt(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**resume:** `*v2.SessionInterruptRequestResume` — Set to true to resume pending steering input and next-in-line control items after interrupting.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Background(SessionID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Move active foreground backgroundable tools for this session into background observation. Idle requests are a no-op.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionBackgroundRequest{
        SessionID: "sessionID",
    }
client.Session.Background(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.MessageGet(SessionID, MessageID) -> *v2.SessionMessageGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve one message of the session by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionMessageGetRequest{
        SessionID: "sessionID",
        MessageID: "messageID",
    }
client.Session.MessageGet(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**messageID:** `v2.SessionMessageID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.FormList(SessionID) -> *v2.SessionFormListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve pending forms for a session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionFormListRequest{
        SessionID: "sessionID",
    }
client.Session.FormList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.FormCreate(SessionID, request) -> *v2.SessionFormCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a form for a session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.FormCreatePayload{
        SessionID: "sessionID",
        Title: "title",
        Fields: []*v2.FormField{
            &v2.FormField{
                FieldString: &v2.FormStringField{
                    Key: "key",
                },
            },
        },
    }
client.Session.FormCreate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `*v2.FormID` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `*v2.FormMetadata` 
    
</dd>
</dl>

<dl>
<dd>

**fields:** `v2.FormFields` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.FormGet(SessionID, FormID) -> *v2.SessionFormGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a form and its current state for a session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionFormGetRequest{
        SessionID: "sessionID",
        FormID: "formID",
    }
client.Session.FormGet(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**formID:** `v2.FormID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.FormCancel(SessionID, FormID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel a pending form, optionally telling the asker why it was not answered.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionFormCancelRequest{
        SessionID: "sessionID",
        FormID: "formID",
    }
client.Session.FormCancel(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**formID:** `v2.FormID` 
    
</dd>
</dl>

<dl>
<dd>

**message:** `*string` — Why the form was not answered, passed on to the asker.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.FormReply(SessionID, FormID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submit an answer to a pending form.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.FormReply{
        SessionID: "sessionID",
        FormID: "formID",
        Answer: map[string]*v2.FormValue{
            "key": &v2.FormValue{
                String: "Infinity",
            },
        },
    }
client.Session.FormReply(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**formID:** `v2.FormID` 
    
</dd>
</dl>

<dl>
<dd>

**answer:** `v2.FormAnswer` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.Environment(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replace the process environment used by local shell commands for this session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionEnvironmentRequest{
        SessionID: "sessionID",
        Variables: map[string]string{
            "key": "value",
        },
    }
client.Session.Environment(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**variables:** `map[string]string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.View(SessionID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Mark the idle transition observed by the viewer as viewed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionViewRequest{
        SessionID: "sessionID",
        Idle: 1.1,
    }
client.Session.View(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**idle:** `float64` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Session.MessageList(SessionID) -> *v2.SessionMessagesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List a session's messages, optionally filtered by type. Follow cursor.next or cursor.previous with the same type filter. Items still in the inbox aren't included.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionMessageListRequest{
        SessionID: "sessionID",
    }
client.Session.MessageList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `*string` — Maximum number of messages to return. When omitted, the endpoint returns its default page size.
    
</dd>
</dl>

<dl>
<dd>

**order:** `*v2.SessionMessageListRequestOrder` — Message order for the first page. Use desc for newest first or asc for oldest first.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `*string` — Opaque pagination cursor returned as cursor.previous or cursor.next in the previous response. Do not combine with order.
    
</dd>
</dl>

<dl>
<dd>

**type_:** `*v2.SessionMessageListRequestType` — Filter by message type before pagination. When omitted, all message types are returned. Pass the same type when following cursors.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## model
<details><summary><code>client.Model.List() -> *v2.ModelListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current snapshot of available models of the requested types, chat by default, ordered by release date within each type. The snapshot may precede initial plugin settlement.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ModelListRequest{}
client.Model.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.ModelListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**types:** `*v2.ModelListRequestTypes` — Only list models of these types. Defaults to chat, the only type offered for sessions.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Model.Default() -> *v2.ModelDefaultResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the model used when a session has no explicit model selection.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ModelDefaultRequest{}
client.Model.Default(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.ModelDefaultRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## provider
<details><summary><code>client.Provider.List() -> *v2.ProviderListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve active AI providers so clients can show provider availability and configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ProviderListRequest{}
client.Provider.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.ProviderListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Provider.Get(ProviderID) -> *v2.ProviderGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a single AI provider so clients can inspect its availability and endpoint settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ProviderGetRequest{
        ProviderID: "providerID",
    }
client.Provider.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**providerID:** `v2.ProviderID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.ProviderGetRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## integration
<details><summary><code>client.Integration.List() -> *v2.IntegrationListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve available integrations and their authentication methods.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationListRequest{}
client.Integration.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.IntegrationListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.Get(IntegrationID) -> *v2.IntegrationGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve one integration and its authentication methods.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationGetRequest{
        IntegrationID: "integrationID",
    }
client.Integration.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationGetRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.ConnectKey(IntegrationID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run a key authentication method and store the resulting credential.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationConnectKeyRequest{
        IntegrationID: "integrationID",
        Key: "key",
    }
client.Integration.ConnectKey(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationConnectKeyRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**key:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**answer:** `*v2.FormAnswer` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.ConnectExternal(IntegrationID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run an external authentication method and store a reference to its credential source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationConnectExternalRequest{
        IntegrationID: "integrationID",
        MethodID: "methodID",
    }
client.Integration.ConnectExternal(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationConnectExternalRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**methodID:** `v2.IntegrationMethodID` 
    
</dd>
</dl>

<dl>
<dd>

**answer:** `*v2.FormAnswer` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.OauthConnect(IntegrationID, request) -> *v2.IntegrationOauthConnectResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start an OAuth attempt and return the authorization details.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationOauthConnectRequest{
        IntegrationID: "integrationID",
        MethodID: "methodID",
    }
client.Integration.OauthConnect(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationOauthConnectRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**methodID:** `v2.IntegrationMethodID` 
    
</dd>
</dl>

<dl>
<dd>

**answer:** `*v2.FormAnswer` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.OauthStatus(IntegrationID, AttemptID) -> *v2.IntegrationOauthStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Poll the current status of an OAuth attempt.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationOauthStatusRequest{
        IntegrationID: "integrationID",
        AttemptID: "attemptID",
    }
client.Integration.OauthStatus(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**attemptID:** `v2.IntegrationAttemptID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationOauthStatusRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.OauthCancel(IntegrationID, AttemptID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel an OAuth attempt and release its resources.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationOauthCancelRequest{
        IntegrationID: "integrationID",
        AttemptID: "attemptID",
    }
client.Integration.OauthCancel(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**attemptID:** `v2.IntegrationAttemptID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationOauthCancelRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.OauthComplete(IntegrationID, AttemptID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Complete a code-based OAuth attempt and store the resulting credential. For an automatic attempt with `paste`, `code` is the redirect URL copied from the browser, and the result arrives through the attempt status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationOauthCompleteRequest{
        IntegrationID: "integrationID",
        AttemptID: "attemptID",
    }
client.Integration.OauthComplete(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**attemptID:** `v2.IntegrationAttemptID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationOauthCompleteRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**code:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.CommandConnect(IntegrationID, request) -> *v2.IntegrationCommandConnectResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start a command authentication attempt.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationCommandConnectRequest{
        IntegrationID: "integrationID",
        MethodID: "methodID",
    }
client.Integration.CommandConnect(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationCommandConnectRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**methodID:** `v2.IntegrationMethodID` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.CommandStatus(IntegrationID, AttemptID) -> *v2.IntegrationCommandStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Poll the current status and output of a command authentication attempt.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationCommandStatusRequest{
        IntegrationID: "integrationID",
        AttemptID: "attemptID",
    }
client.Integration.CommandStatus(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**attemptID:** `v2.IntegrationAttemptID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationCommandStatusRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Integration.CommandCancel(IntegrationID, AttemptID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel a command authentication attempt and terminate its process.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.IntegrationCommandCancelRequest{
        IntegrationID: "integrationID",
        AttemptID: "attemptID",
    }
client.Integration.CommandCancel(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**attemptID:** `v2.IntegrationAttemptID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.IntegrationCommandCancelRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## mcp
<details><summary><code>client.Mcp.List() -> *v2.McpListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve configured MCP servers and their connection status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.McpListRequest{}
client.Mcp.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.McpListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Mcp.ResourceCatalog() -> *v2.McpResourceCatalogResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve resources and resource templates from connected MCP servers.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.McpResourceCatalogRequest{}
client.Mcp.ResourceCatalog(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.McpResourceCatalogRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## credential
<details><summary><code>client.Credential.List() -> *v2.CredentialListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List every stored integration credential, including its secret value.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
client.Credential.List(
        context.TODO(),
    )
}
```
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Credential.Create(request) -> *v2.CredentialCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Store an integration credential. It becomes the integration's active credential unless activate is false and the integration already has one. Fails with a conflict when the requested ID already exists, and with an invalid request when an `integration.connect` policy denies the integration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.CredentialCreateInput{
        IntegrationID: "integrationID",
        Value: &v2.CredentialValue{
            Oauth: &v2.CredentialOAuth{
                MethodID: "methodID",
                Refresh: "refresh",
                Access: "access",
                Expires: 1,
            },
        },
    }
client.Credential.Create(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `*v2.CredentialID` 
    
</dd>
</dl>

<dl>
<dd>

**integrationID:** `v2.IntegrationID` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `*v2.CredentialValue` 
    
</dd>
</dl>

<dl>
<dd>

**activate:** `*bool` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Credential.Remove(CredentialID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a stored integration credential.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.CredentialRemoveRequest{
        CredentialID: "credentialID",
    }
client.Credential.Remove(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credentialID:** `v2.CredentialID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Credential.Update(CredentialID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a stored credential label.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.CredentialUpdateRequest{
        CredentialID: "credentialID",
        Label: "label",
    }
client.Credential.Update(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credentialID:** `v2.CredentialID` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Credential.Activate(CredentialID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Activate a stored integration credential.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.CredentialActivateRequest{
        CredentialID: "credentialID",
    }
client.Credential.Activate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credentialID:** `v2.CredentialID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## project
<details><summary><code>client.Project.List() -> []*v2.Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List known projects. Archived projects are excluded unless archived=true.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ProjectListRequest{}
client.Project.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**archived:** `*v2.ProjectListRequestArchived` — Set to true to include archived projects.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Project.Update(ProjectID, request) -> *v2.Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the project canonical directory, display metadata, and workspace commands.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ProjectUpdateRequest{
        ProjectID: "projectID",
    }
client.Project.Update(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**projectID:** `v2.ProjectID` 
    
</dd>
</dl>

<dl>
<dd>

**canonical:** `*v2.AbsolutePath` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**icon:** `*v2.ProjectIcon` 
    
</dd>
</dl>

<dl>
<dd>

**commands:** `*v2.ProjectCommands` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## form
<details><summary><code>client.Form.List() -> *v2.FormListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve pending forms for a location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.FormListRequest{}
client.Form.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.FormListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## permission
<details><summary><code>client.Permission.RequestList() -> *v2.PermissionRequestListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve pending permission requests for a location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.PermissionRequestListRequest{}
client.Permission.RequestList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.PermissionRequestListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Permission.SavedList() -> *v2.PermissionSavedListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve saved permissions, optionally filtered by project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.PermissionSavedListRequest{}
client.Permission.SavedList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**projectID:** `*v2.ProjectID` — Project whose saved permissions to list. Defaults to the project of the requested location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Permission.SavedRemove(ID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a saved permission by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.PermissionSavedRemoveRequest{
        ID: "id",
    }
client.Permission.SavedRemove(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `v2.PermissionSavedID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Permission.SavedUpdate(ID, request) -> *v2.PermissionSavedUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the action or resource of a saved permission. Fails with a conflict when the project already has a saved permission with the same action and resource.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.PermissionSavedUpdateRequest{
        ID: "id",
    }
client.Permission.SavedUpdate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `v2.PermissionSavedID` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**resource:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Permission.SessionPermissionList(SessionID) -> *v2.SessionPermissionListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve pending permission requests owned by a session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionPermissionListRequest{
        SessionID: "sessionID",
    }
client.Permission.SessionPermissionList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Permission.SessionPermissionCreate(SessionID, request) -> *v2.SessionPermissionCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Evaluate and, when approval is required, create a permission request for a session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionPermissionCreateRequest{
        SessionID: "sessionID",
        Action: "action",
        Resources: []string{
            "resources",
        },
    }
client.Permission.SessionPermissionCreate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `*v2.PermissionID` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**resources:** `[]string` 
    
</dd>
</dl>

<dl>
<dd>

**save:** `[]string` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `map[string]any` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `*v2.PermissionSource` 
    
</dd>
</dl>

<dl>
<dd>

**agent:** `*v2.AgentID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Permission.SessionPermissionGet(SessionID, RequestID) -> *v2.SessionPermissionGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a pending permission request owned by a session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionPermissionGetRequest{
        SessionID: "sessionID",
        RequestID: "requestID",
    }
client.Permission.SessionPermissionGet(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**requestID:** `v2.PermissionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Permission.SessionPermissionReply(SessionID, RequestID, request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Respond to a pending permission request owned by a session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SessionPermissionReplyRequest{
        SessionID: "sessionID",
        RequestID: "requestID",
        Decision: v2.PermissionReplyOnce,
    }
client.Permission.SessionPermissionReply(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**requestID:** `v2.PermissionID` 
    
</dd>
</dl>

<dl>
<dd>

**decision:** `*v2.PermissionReply` 
    
</dd>
</dl>

<dl>
<dd>

**message:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## filesystem
<details><summary><code>client.Filesystem.FsList() -> *v2.FsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List direct children using an absolute path or a path relative to the requested location, including parents and siblings outside its directory. Entry paths remain relative to the requested location; listing does not switch locations.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.FsListRequest{}
client.Filesystem.FsList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.FsListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**path:** `*string` — An absolute path or a path relative to the requested location. Defaults to the location directory.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Filesystem.FsFind() -> *v2.FsFindResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Find recursively ranked filesystem entries relative to the requested location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.FsFindRequest{
        Query: "query",
    }
client.Filesystem.FsFind(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.FsFindRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**query:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**type_:** `*v2.FsFindRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## command
<details><summary><code>client.Command.List() -> *v2.CommandListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve currently registered commands.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.CommandListRequest{}
client.Command.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.CommandListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## skill
<details><summary><code>client.Skill.List() -> *v2.SkillListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve currently registered skills.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.SkillListRequest{}
client.Skill.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.SkillListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## event
<details><summary><code>client.Event.Subscribe() -> v2.V2Event</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Subscribe to native events and plugin RPC events across all server locations. Volatile by contract: a slow consumer overflows and fails the stream, and events during disconnection are missed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.EventSubscribeRequest{}
client.Event.Subscribe(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**types:** `*v2.EventSubscribeRequestTypes` — Only send events of these types, plus the initial server.connected event. When omitted, all events are sent.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## persistentPty
<details><summary><code>client.PersistentPty.ExperimentalPersistentPtyRead(SessionID) -> *v2.ExperimentalPersistentPtyReadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read the last physical rows without changing selection or taking control. Omitted lines uses the live terminal height; larger counts include retained history. Blank rows are preserved. Screen dimensions and cursor remain relative to the live screen. Returns null when no current terminal exists. Selection is server-local and resets on restart. Experimental: may change without compatibility guarantees.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalPersistentPtyReadRequest{
        SessionID: "sessionID",
    }
client.PersistentPty.ExperimentalPersistentPtyRead(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**lines:** `*string` — Number of trailing rows to read, up to 65535. Defaults to the live terminal height; larger counts include retained history.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.PersistentPty.ExperimentalPersistentPtyList(SessionID) -> *v2.ExperimentalPersistentPtyListResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ExperimentalPersistentPtyListRequest{
        SessionID: "sessionID",
    }
client.PersistentPty.ExperimentalPersistentPtyList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.PersistentPty.ExperimentalPersistentPtyCreate(SessionID, request) -> *v2.ExperimentalPersistentPtyCreateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.PersistentPtyCreateInput{
        SessionID: "sessionID",
        Args: []string{
            "args",
        },
        Title: "title",
        Env: map[string]string{
            "key": "value",
        },
    }
client.PersistentPty.ExperimentalPersistentPtyCreate(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sessionID:** `v2.SessionID` 
    
</dd>
</dl>

<dl>
<dd>

**command:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**args:** `[]string` 
    
</dd>
</dl>

<dl>
<dd>

**cwd:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**env:** `map[string]string` 
    
</dd>
</dl>

<dl>
<dd>

**size:** `*v2.PersistentPtyCreateInputSize` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## shell
<details><summary><code>client.Shell.List() -> *v2.ShellListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List currently running shell commands for a location. Exited commands are not included.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ShellListRequest{}
client.Shell.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.ShellListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Shell.Create(request) -> *v2.ShellCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Spawn one non-interactive shell command for a location. Combined stdout/stderr is captured to a file pageable via output.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ShellCreateRequest{
        Command: "command",
    }
client.Shell.Create(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.ShellCreateRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**command:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**cwd:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**timeout:** `*int` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `map[string]any` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Shell.Get(ID) -> *v2.ShellGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get one shell command, including its status and exit code once exited.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ShellGetRequest{
        ID: "id",
    }
client.Shell.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `v2.ShellID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.ShellGetRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Shell.Remove(ID) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminate and remove one shell command and its retained output.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ShellRemoveRequest{
        ID: "id",
    }
client.Shell.Remove(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `v2.ShellID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.ShellRemoveRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Shell.Output(ID) -> *v2.ShellOutputResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Page through captured combined output by absolute byte cursor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ShellOutputRequest{
        ID: "id",
    }
client.Shell.Output(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `v2.ShellID` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `*v2.ShellOutputRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `*string` — Byte offset to read from, such as the cursor of the previous page. Defaults to 0.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `*string` — Maximum number of bytes to return. Defaults to 65536.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## reference
<details><summary><code>client.Reference.List() -> *v2.ReferenceListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List references available in the requested location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ReferenceListRequest{}
client.Reference.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.ReferenceListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## worktree
<details><summary><code>client.Worktree.List() -> v2.WorktreeList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the project's saved worktree inventory without loading configuration or running discovery.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.WorktreeListRequest{
        ProjectID: "projectID",
    }
client.Worktree.List(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**projectID:** `v2.ProjectID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Worktree.Create(request) -> *v2.WorktreeInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Load the project's canonical configuration, create a local worktree using its selected strategy, then run the project's setup script.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.WorktreeCreateInput{
        ProjectID: "projectID",
    }
client.Worktree.Create(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**projectID:** `v2.ProjectID` 
    
</dd>
</dl>

<dl>
<dd>

**from:** `*v2.AbsolutePath` 
    
</dd>
</dl>

<dl>
<dd>

**branch:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**directory:** `*v2.AbsolutePath` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Worktree.Remove(request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Load the project's canonical configuration and remove a saved worktree using its recorded strategy.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.WorktreeRemoveInput{
        ProjectID: "projectID",
        Directory: "directory",
        Force: true,
    }
client.Worktree.Remove(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**projectID:** `v2.ProjectID` 
    
</dd>
</dl>

<dl>
<dd>

**directory:** `v2.AbsolutePath` 
    
</dd>
</dl>

<dl>
<dd>

**force:** `bool` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Worktree.Refresh(request) -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Load the project's canonical configuration, discover worktrees across known checkout roots using all available strategies, and reconcile saved state.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.WorktreeRefreshRequest{
        ProjectID: "projectID",
    }
client.Worktree.Refresh(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**projectID:** `v2.ProjectID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## vcs
<details><summary><code>client.Vcs.Init() -> error</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initialize a repository using the selected VCS provider in a markerless project's directory and refresh its location services. Omitting provider defaults to git; built-in git and hg providers support initialization. An unknown provider returns 400; a registered provider without init returns 501.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.VcsInitRequest{}
client.Vcs.Init(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.VcsInitRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**provider:** `*string` — VCS provider to initialize. Defaults to git.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Vcs.Get() -> *v2.VcsGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get current and default branch information for the requested location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.VcsGetRequest{}
client.Vcs.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.VcsGetRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Vcs.Base() -> *v2.VcsBaseResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Infer a local review base from named branch creation history, or the repository default only when currently on that branch. Returns null before the first commit or when the provider lacks base metadata; ambiguous Git history requires an explicit base on diff requests.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.VcsBaseRequest{}
client.Vcs.Base(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.VcsBaseRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Vcs.Status() -> *v2.VcsStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List uncommitted working-copy changes relative to the requested location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.VcsStatusRequest{}
client.Vcs.Status(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.VcsStatusRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Vcs.BranchList() -> *v2.VcsBranchListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List local and remote branches available at the requested location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.VcsBranchListRequest{}
client.Vcs.BranchList(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.VcsBranchListRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**search:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `*string` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Vcs.Diff() -> *v2.VcsDiffResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Diff HEAD to the working copy (working), the base merge-base to the working copy (branch), or the base merge-base to HEAD (committed). Omitting base preserves repository-default comparison; supplying it overrides the comparison without saving it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.VcsDiffRequest{
        Mode: v2.VcsModeWorking,
    }
client.Vcs.Diff(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.VcsDiffRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**mode:** `*v2.VcsMode` 
    
</dd>
</dl>

<dl>
<dd>

**base:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**context:** `*string` 
    
</dd>
</dl>

<dl>
<dd>

**untracked:** `*v2.VcsUntracked` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## websearch
<details><summary><code>client.Websearch.Providers() -> *v2.WebsearchProvidersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the registered web search providers.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.WebsearchProvidersRequest{}
client.Websearch.Providers(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.WebsearchProvidersRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Websearch.Query(request) -> *v2.WebsearchQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run one web search through the selected provider. Specify a provider to override the configured default.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.WebsearchQueryRequest{
        Query: "query",
    }
client.Websearch.Query(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.WebsearchQueryRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>

<dl>
<dd>

**query:** `string` 
    
</dd>
</dl>

<dl>
<dd>

**providerID:** `*v2.WebSearchID` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## config
<details><summary><code>client.Config.Get() -> []*v2.ConfigEntry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return configuration documents and discovery sources for the requested location, from lowest to highest priority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
request := &v2.ConfigGetRequest{}
client.Config.Get(
        context.TODO(),
        request,
    )
}
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `*v2.ConfigGetRequestLocation` — Location to run the request in, sent as location[directory]. Omit to use the server's default location.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.Config.Shells() -> []*v2.ConfigShellOption</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return shells available to terminal and agent execution.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```go
client.Config.Shells(
        context.TODO(),
    )
}
```
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

