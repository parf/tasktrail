# Tasktrail team

The [shared launcher](start-agents.sh) delegates to `~/src/ai-team/bin/ai-team`. Set `AI_TEAM_HOME` if the
engine lives elsewhere. [team.conf](team.conf) selects the herdr space and core roles. The [roster](roster)
is the single source of account assignments. Run these commands from the project root.

| Purpose | Command |
|---|---|
| Check the configuration | `.ai-team/start-agents.sh --check` |
| See roles, usage and live sessions | `.ai-team/start-agents.sh --roster` |
| Preview the normal start | `.ai-team/start-agents.sh --run --dry-run` |
| Start missing leads | `.ai-team/start-agents.sh --run` |
| Start the whole team | `.ai-team/start-agents.sh --run ceo cto w1 w2 w3 w4 qa review astra fable` |
| Add the four implementation roles when needed | `.ai-team/start-agents.sh --run w1 w2 w3 w4` |
| Add testing or review | `.ai-team/start-agents.sh --run qa review` |
| Consult the experts | `.ai-team/start-agents.sh --run astra fable` |

Starting a role opens a session. An assignment arrives separately over agent-bus. A role may already be live.
Check the roster first. Do not restart a busy session to change its account.

## Responsibilities and first assignments

These are the proposed owners of the [work plan](../Plans/v1/work/README.md) once implementation is authorized.
Each role starts in its own directory under `.ai-team/`. Read the row for your role and the working rules below.

| Bus name | Responsibility | First deliverable |
|---|---|---|
| `#tt/ceo` | Owner contact, priorities and decisions | Confirm the first messenger and what counts as a successful pilot. Keep scope aligned with the owner. |
| `#tt/cto` | Work split, usage, dependencies, review and integration | Agree on P0.1 with W1 and W4. Give each worker a base revision, owned paths, acceptance check and estimate. Verify results together. |
| `#tt/w1` | Rust core, application and `tt` interfaces | P0.1. Own the task, question, answer and change contract. Supply examples for the other workers. Then P1.1. |
| `#tt/w2` | Bus and channels | P0.2. Test the existing Rust client against an isolated bus, including offline delivery and refusal. Then P1.2 through one messenger. |
| `#tt/w3` | Storage and history | P0.3. Compare recovery around an interrupted write. Prove one answer and at most one pending notification for the same request. |
| `#tt/w4` | [Web Face](../Plans/v1/work/web-face.md) | P0.4. Build W0 independently using the P0.1 examples. Then W1 and W2 screens for P1.3. |
| `#tt/qa` | Acceptance and regression tests | Reproduce a simultaneous answer, restart and sleeping phone. Report the exact revision, expected result and evidence. |
| `#tt/review` | Independent read-only review | Review a specified diff and revision against its acceptance criteria. Flag unnecessary complexity or duplicated [AB capabilities](../Plans/v1/work/agent-bus.md). |
| [`#tt/astra`](astra.md) | Systems expert | Plans and optional reviews of contracts, ownership and failure cases. No implementation. |
| [`#tt/fable`](fable.md) | Product expert | Plans and optional reviews of questions, user experience and Web Face scenarios. No implementation. |

## Working rules

- Work only within an explicit assignment. The CEO owns communication with the owner. The CTO coordinates
  implementation and integration. Escalate blockers to the person who assigned the work.
- The CTO runs `~/bin/ai-usage -c` at least hourly during active work and before assigning if the snapshot
  is older than an hour. Compare both windows, their reset times and the live roster. Lower P is preferred.
  Skip X and held accounts. Start with weight 4 for claude-2, claude-3 and glm, and 3 for claude and codex.
  Reduce load on accounts ahead of pace. Count aliases against their underlying pools.
  For one run on a different account, name the stopped role explicitly, as in
  `.ai-team/start-agents.sh --run w1 --as w1=claude-3`. The roster stays unchanged.
- The CTO sends each task to one owner and confirms acceptance. Assign separate worktrees for overlapping
  edits. Role directories hold instructions. Use the assigned checkout for work and stage only owned paths.
- Use the shared pairing guide at `~/src/ai-team/guide/pairs.md` when available.
  Review architecture before implementation. A fresh reviewer
  checks nontrivial work. Risky changes get two independent reviews. Reviewers report findings to the author.
- Workers report the exact revision, checks, remaining gaps and blockers. QA verifies the combined result.
  The CTO tracks the accepted revision. A task does not grant permission to publish, deploy or contact other teams.
- Keep this repository in English. Private owner quotes and private material stay in the separate private checkout.
  For the two expert roles also follow the [expert rules](common.md).
