# Tasktrail as an agent-bus client

[Work plan](README.md) · Capability review, 2026-12-28

**Decision.** Tasktrail (TT) uses agent-bus (AB) as a client. Use the existing Tokio-based
[Rust client](https://github.com/parf/ai-agent-bus/tree/b62794523ed57a18db5e6374101df368674396eb/src/clients/rust).
Keep bus types inside the AB adapter. A missing general capability belongs with the AB team.
TT owns the meaning and history of work.

**Evidence.** Checked the running `#bus` version (1.1.45, protocol 1), the visible catalog and the live
`#ai` help (1.0.16). Compared the relevant Rust sources and guides with the
[1.1.45 source snapshot](https://github.com/parf/ai-agent-bus/tree/b62794523ed57a18db5e6374101df368674396eb).
Helper availability and rights vary by installation. This is an interface review. The integration checks below
are planned.

## Division of work

Use the AB-provided Rust crate from a pinned checkout or its packaged archive. The reviewed crate has
`publish = false`. Check protocol compatibility at connection time. Keep SDK upgrades and their integration
tests in the adapter so that a bus change does not require changes to the task rules.

| Need | Use from AB | TT responsibility |
|---|---|---|
| Identity and access | [Names, groups and ACLs](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/01-identity-and-authority.md), discovery, configured credentials | Bind the verified caller to a project role. Check who can accept, change a goal, sign off or see a task. |
| Delegation | [Inbox, queue and pub/sub](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/03-records-channel.md), routing, replies, receipts, TTL | Address a worker or a shared work queue. Keep exactly one current assignment per item. Use fan-out for notices. |
| Time | [One-off and recurring schedules](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/03-records-schedules.md) | Store due times and conditions. Recheck current state on wake-up and on recovery. Ignore obsolete reminders. |
| Coordination and files | Shared locks, [record KV and bigfiles](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/03-records-kv.md) | Use these for shared coordination, checkpoints and file exchange when needed. Keep durable task decisions and evidence references in the task trail. |
| Channels | [Helper subscriptions](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/agents/subscriptions.md), Slack, Telegram, IMAP, SMTP and webhooks | Link sources and threads, classify requests, enforce admission, track each owed report. Reconcile missed events through the source helper. |
| External work | [Git](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/agents/git.md) and [Linear](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/agents/linear.md) helpers | Attach a revision to the right task and review, define status mappings and handle conflicts. |
| Operations | Runner, configuration, secrets and [event logs](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/agents/eventlog.md) | Report operational failures through AB. Expiring logs cannot be the only copy of a decision. |

### Reachability and phone delivery

- AB CLI and MCP calls can refuse a known impossible return path before sending. The Rust `send` path
  returns the accepted envelope or an error. Check reply permissions with an isolated worker before rollout.
  Ask AB for Rust support for the same check if needed. A reader count cannot measure available quota.
- Prefer an authorized capacity signal from AB or the team running workers. No general worker-quota helper
  was evident in the visible catalog. A model provider's balance is a different measure.
- Start with existing messenger notifications. For dedicated iPhone push, check with AB for an approved
  helper before adding a channel. For voicemail, route an approved recording through the
  [transcription helper](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/agents/transcribe.md)
  where available and permitted. Keep the source link. Treat the transcript as an incoming request.

## Identity for the separate Web Face

The [AB dashboard](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/05-discovery.md#signing-in)
uses a daemon session. The [route inventory](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/09-daemon-api.md)
marks `/status` stable, and `/session` and `/groups` unstable. Checking the TT service's own status only identifies
that service. It cannot identify the person who tapped a link.

Before the first live web release, agree with AB on a supported way to verify the individual caller and resolve
their current AB principal and team memberships. Apply TT project permissions to that verified identity on every
read, action and stream reconnect. Keep credentials and dashboard cookies out of the frontend. Use fixture
identities while the contract is open. Verify sign-in returns to the linked item, and revoked access removes it
from the next request and subsequent updates.

## One assignment, end to end

1. A manager calls the `tt` MCP tool once over HTTP(S). TT checks access and records the item, giver,
   proposed worker, assignment ID and acceptance deadline. Repeating the same request returns the same assignment.
2. Use the Rust client's `send` for the offer. Keep the task reference in the payload, a fresh tag per exchange
   and the accepted envelope's destination and message ID. Return the current state without waiting for the job.
   A refusal alerts the setter. Zero waiting readers can still mean a successful enqueue.
3. An AB `ack` means receipt. The client can emit it before the handler runs. Only an authorized acceptance for
   the current assignment transfers responsibility. A worker waits for TT to confirm acceptance before starting.
   An AB `done` ends processing of a message. TT checks the task result against its own completion conditions.
4. Match replies by sender, exchange and assignment, checking `re` against the original message ID when present.
   Record each observed AB message ID on the relevant task, subtask or checkbox. A stale response stays in
   history and cannot change the new assignment.
5. On an overdue acceptance or progress update, alert the setter once for that wait. A lost send response
   means the outcome is unknown. Reconcile before sending again. A worker who received an old offer cannot
   claim it after reassignment. If work was accepted, track the stop request and confirmation separately.

See [messaging guarantees](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/04-messaging.md)
and the [Rust message and handler code](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/src/clients/rust/src/lib.rs).

## AI work through `#ai`

Use the [AI helper](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/agents/ai.md) through ordinary AB calls.
Its live MCP discovery returned no tools. The user-facing `tt` tool remains the entry point.

| TT question | Existing method | What TT does with the result |
|---|---|---|
| What changed in this discussion? | `ask` with text or a chat request | Propose an updated statement with links to the source messages. A goal change needs human approval. |
| Which kind of request is this? | `decide` for typed decisions where available | Validate the answer. Route ambiguous or high-risk cases for review. A prediction grants no permission. |
| Have we seen this request? | `embed` or an authorized [RAG helper](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/agents/rag.md) | Show candidates within the caller's scope. Exact task IDs resolve directly. |
| Can old items be classified together? | `batch`, progress messages and `batch-get` | Track the job and its results only for approved, non-urgent inputs. Check retention and spending limits first. |
| Which model fits the job? | `models`, `model`, usage and cost when returned | Apply the project's budget and data policy. Leave provider keys, transports and model catalogs with AB. |

Discover capabilities per instance. For example, the documented Bedrock backend lacks `decide` and `batch`.
Keep manual work available during AI outages. Do not send private content to a different provider on fallback.

## Questions for the AB team

| When | Observation and request | How to verify |
|---|---|---|
| Before live web access | Ask which supported interface verifies a person and team membership for a separate client. | Open a private question from a messenger, recheck identity and deny the same link to a different account. |
| Before reliable intake | The [daemon](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/04-messaging.md#confirmed-hand-over) supports confirmed hand-over for an exclusive reader. The reviewed Rust `ConsumeOptions` lacks `confirm`. Ask for supported Rust access if TT needs recovery between intake and storage. | Stop the reader before saving, restart, observe the same message and record it once. Confirm only after saving. |
| Before promising complete receipt history | Rust `serve.on_reply` receives replies with `re`, filtering out receipts. Check whether a dedicated SDK consumer covers the required events. Otherwise request an observation hook. | Capture the offer, ack, answer or done with their IDs, including a late reply, without two readers competing for one inbox. |
| Before queued recall | The [client API](https://github.com/parf/ai-agent-bus/blob/b62794523ed57a18db5e6374101df368674396eb/docs/09-daemon-api.md) exposes no sender recall by message ID. Ask AB for withdrawal of a pending message with a clear outcome. | Race withdrawal against pickup. Only a confirmed withdrawal can be shown as withdrawn. After pickup, request a stop. |
| Before Linear event sync | The helper documents list/get and writes. No change subscription was documented or visible to this caller. Confirm deployment and ask for change events with a way to catch up. | Change an issue during downtime. On reconnect, apply it once and avoid an echo back to Linear. |

These questions are open. Check the installed version and the TT identity's grants before
requesting an extension. If an operation is missing, keep its outcome visible and leave that feature pending.
