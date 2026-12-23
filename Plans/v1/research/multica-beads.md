# Multica and Beads

Read 2026-12-22 from public documentation and some source; neither was run.

| | Multica v0.17.1 | Beads 1.4.0 |
|---|---|---|
| What | A shared board where people and agents take issues; its daemon starts the agents | A task graph for coding agents, used from the command line |
| License | Source-available: free inside one organization, no hosting for or selling to others | MIT |
| Statuses | 7 built in, plus custom, in 4 categories | 7 built in, plus labels |
| Handoff | Entering a workflow step hands the issue to that step's agent | A comment and a new assignee; no acceptance by the receiver found |
| Waiting for a person | An inbox | `human` label with list and respond; `human` gates |
| Waiting for an event | Wakeups on an issue | Gates: timer, GitHub run or pull request, another task |
| Dead worker | Runs are retried | A claim expires without a heartbeat; `reclaim` returns the task |

## Worth taking

- Multica: a run whose issue was moved on by someone else cannot advance it. "Blocked" and "send back" are different.
- Beads: a wait is an object of its own that blocks the task until it closes. `set-state` keeps one value per dimension
  and records each change as an event.

## Why not simply use one

- Multica starts agents itself; our sessions are long-lived and talk over agent-bus.
- Beads has no handoff acceptance in the pages read, and its `human respond` page describes a comment and a close: no
  delivery to a phone and no check of who answered.

Sources: `multica-ai/multica` (docs for workflows, issues, squads, runs), `gastownhall/beads` (README, docs for human,
gates, coordination, reclaim, set-state; `internal/types/types.go`).
