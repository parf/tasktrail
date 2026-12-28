# Tasktrail v1 work plan

[Decisions and ideas](../brainstorm/ideas.md) · [Agent-bus review](agent-bus.md) · [Web Face](web-face.md)

**First release.** An agent asks a question about a task. The person opens it from a messenger on their phone,
sees what depends on the answer and responds once. The worker gets the answer. The same question closes on
every device, including the phone that was asleep. This is the first end-to-end check for the project.

**Decided on 2026-12-28.** Rust, Tokio and Axum. The CLI command and the MCP tool are both `tt`.
MCP runs over HTTP(S). Tasktrail is an agent-bus client. Keep Web Face separate.
Astra and Fable propose the following module boundaries, build order and release checks.

**Web Face direction approved on 2026-12-28.** Use the [Lanes matrix with the Focus sidebar and Night
avatars](../designs/README.md). The board and grouped list share tasks, filters and actions in W8.
The first web release still focuses on questions and answers.

## Module boundaries

Start with one Rust workspace and one backend process. Separate modules by the decisions they own.
The core can run with a test clock and in-memory adapters. It imports no Axum, AB client or frontend types.

| Module | Owns | Depends on |
|---|---|---|
| Work items | Task, subtask and checkbox identity, aliases, links, split, current statement, roles and revision references | Domain types |
| Interactions | Question quality checks, deadlines, assignment offers and acceptance, approvals, review and test results | Work item IDs, roles and revisions |
| Rules | Tag transitions, dependencies, blocked work, required permissions and completion conditions | Current state and events |
| Application | Shared actions, authority checks, conflict handling, atomic changes and intended external actions | The three domain modules and interfaces for storage, time and external actions |
| History and storage | Durable changes, audit trail, request deduplication, pending actions, recovery and cursor-based reads | Storage interface and event format |
| Views | Asked of me, task, trail, planning, work and deployment views as boards or lists, visible changes and permitted actions per caller | Saved facts and project access rules |
| AB client | Existing Rust SDK, messages, receipts, schedules, queues, subscriptions and helper calls | [AB contract](agent-bus.md) |
| Channels | Messenger card presentation, reply association, admission, Git and external tracker mappings, reporting | AB client and application actions |
| AI assistance | Inputs, cost limits, validation, proposed edits and human decision boundaries | AB `#ai` and application actions |
| Entry points | CLI, MCP, web HTTP API and inbound AB messages use the same actions and views | Application and views |
| Web Face | Phone and desktop screens, navigation, accessible interaction and live updates | Versioned web contract only |

The CLI is a client of the running service. Axum hosts the web and MCP interfaces. Only the application
changes task state. A channel event, a worker reply and a click all pass through the same checks.
The separate Web Face project can ship against a compatible backend and has no access to its database.
The existing `site/` remains the public introduction and presentation.

## Build order and acceptance

| Step | Requires | Deliver and prove | Web track |
|---|---|---|---|
| P0. Contracts | Decisions above | Define IDs, roles, question card, actions, failures and change feed. Agree on fixtures for open, answered, expired and forbidden. Test the AB Rust client on an isolated bus. Choose storage and verify the identity path for each live channel. | W0 shell, W1–W2 against fixtures |
| P1. One question | P0 | Create a minimal task. Ask one person an immediate question via `tt`. Send one card through AB, accept a reply and notify the asker. Two simultaneous answers produce one decision. Restart between save and notification without losing the answer. | **W0–W2 first release** |
| P2. Tasks and teams | P1 | Add team questions and daily digests. Resolve stable numbers and aliases. Show the statement, decisions, owner and waiting time. Trace a line to its source. Undo a reversible edit with a new entry. Reload after restart and compare views. | W3–W4 |
| P3. Delegation | P2 | Assign a task, subtask or checkbox in one MCP call. Exercise refusal, silence, late acceptance, reassignment and stop confirmation. Convert a checkbox during a handoff without two owners or two statuses. | W5–W6 |
| P4. Parallel work | P3 | Add other request types, reopening and standing rules with explicit opt-in. Run independent tag transitions, dependencies, splits, postponement and follow-ups. Review and test one revision concurrently. A stale result cannot silently approve a new revision. Stop a rule cycle once and show why. | W7–W9 |
| P5. Intake and reporting | P3, plus P4 for automatic closure | Connect a second source via AB. Admit requests, link duplicates and match replies. Track each owed report. A failed channel leaves its report pending and preserves successful deliveries. | Extend task and trail views |
| P6. Assisted decisions | P4 | Use `#ai` to challenge unnecessary questions, summarize, suggest tags and check impact. Explain conflicting decisions with sources. Require a person for changed goals. A rejected suggestion or unavailable model leaves the original task usable. | W10 |

The first release covers ordinary questions. Decisions with irreversible effects require explicit permission
from the start. Keep those actions unavailable until the checks exist. P5 and P6 can proceed independently
after their prerequisites. Reorder later work after observing the first team.

## First pieces to build together

| Piece | Owner in the plan | Evidence of completion |
|---|---|---|
| P0.1 Contract | Core and Web Face | One example task, question, answer and resulting change. Both clients display the same actor and blocked work. |
| P0.2 Bus check | AB adapter | An isolated worker accepts an offer. Record the envelope ID, receipt if any, explicit acceptance and a late reply. Verify a refused destination and a queued offline worker. |
| P0.3 Storage check | History and storage | Simulate a crash before and after saving an answer. Recover the same decision and at most one pending notification for that request. |
| P0.4 Web shell | Web Face | Replay the contract locally on a phone-sized screen, including a reconnect and a revoked view. Can start with P0.1. |
| P1.1 Ask | Interactions and Channels | Require what the asker checked, what depends on the answer and suggested choices or a reason for free text. An incomplete question goes back to the asker before interrupting anyone. |
| P1.2 Answer | Application and Channels | A verified messenger reply answers the exact question once. A second reply or a stale card cannot change the decision. |
| P1.3 Web answer | Web Face and HTTP | With verified sign-in, repeat P1.2 from the web, then race both paths. Confirm the closed state on both devices. |

The team can pilot P1.2 with an authorized messenger identity while browser sign-in is pending. Only accept a reply
when the helper identifies a sender mapped to the intended person and the exact question is known.
If that proof is unavailable, keep the question open. Verify each live path separately.

P2 adds `now` (the default) and `not-now` delivery. Both appear on the web immediately. An AB schedule
triggers one daily messenger summary of remaining deferred questions. For a team, the first authorized answer
removes the question from every member's list. An unanswered deadline returns the decision to the asker.

## Shared contract

- **Identity.** The backend binds the verified actor to a project and role. Check scope before returning any
  item, count or change. Keep a stable link for each question, work item and checkbox.
- **Action.** Send a request ID, target, expected version and input. The same request returns its recorded
  outcome. A conflicting action returns the current permitted state. Only the first valid answer wins.
  A rewritten question gets a fresh ID. The old link opens a closed card that points to its replacement, subject to access checks.
- **Card.** The core supplies the question, task, asker, deadline, urgency, blocked work, choices, recommendation,
  reason and evidence. Web Face renders it in the browser. The channels adapter renders it for messengers.
  Both use the same answer action. A closed card rejects further answers even in an old message.
- **View.** Return permitted actions, a version and a change cursor. Reconnect from that cursor. If it has
  expired, fetch a fresh authorized view. Reuse this format for sanitized fixtures. This feed reflects saved
  task changes and does not depend on replay of AB notifications.
- **Recovery.** Save the state change, audit entry and intent to contact AB together. Record the actual AB
  outcome and message ID when available. An uncertain send stays visible for reconciliation. Never assume a
  timeout means no work happened. AB handles delivery and wake-ups.

## Parallel work and release checks

1. **Together at P0.** The [team](../../../.ai-team/README.md) agrees on shared fixtures, including a late reply
   after reassignment. W1 owns the contract, W2 the AB integration, W3 recovery and W4 the Web Face.
   Astra and Fable contribute plans and optional reviews only.
2. **In parallel.** Core and AB work through one real question on an isolated bus. Web Face replays the fixtures
   without a backend. Compare the real responses with those fixtures before joining the two tracks.
3. **Together at release.** Test one answer through each entry point, a sleeping phone, denied access and
   an interrupted send. Verify the same trail and final state. Check the previous web release against the new
   backend before deploying either independently.

## Decisions still needed

- Before P1, verify the first messenger identity and choose storage
  by testing atomic writes, duplicate requests and restart recovery. AB KV is a candidate for checkpoints.
  The earlier SQLite sketch is still a proposal. Verify browser sign-in before P1.3 and team access before P2.
- Before P3, settle acceptance deadlines and who may take work for a team. Check Rust receipt visibility
  and the AB recall capability. Use “request stop” in v1. Message recall remains a question for AB.
- Before P4 and P5, define which results survive a new revision, who can close a parent, what counts as
  deployed and which system resolves conflicting updates.
- Choose Web Face tooling against W0 and confirm the data scope for AI calls before P6.
