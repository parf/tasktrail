# Parked details

Historical first draft. The [current work plan](../work/README.md) supersedes this list, including the
old language options in Q3. See [ideas.md](ideas.md) for the original concepts.

## Part 1: what waits for the person

A **question card** holds:

- the question in one sentence, the asking role and its project;
- what stands still until it is answered, and for how long already;
- the options as buttons, with the agent's recommendation;
- what happens without an answer.

Behaviour:

- Agents ask early and go on with other work.
- A small reversible question may carry a deadline and a default; the default taken is recorded
 . Deploy, publish, push, deletion, money and production never have a default.
- Duplicates are merged. A question that no longer matters is withdrawn by its asker.
- An answer in one place closes the card everywhere and goes to the asker at once.
- No secrets in a card: its text passes through outside services.

Delivery climbs only when needed:

| Step | When | Channel | State |
|---|---|---|---|
| 1 | always | the list, and a digest | to build |
| 2 | work stands still | Telegram with buttons | bus helper exists |
| 3 | no answer | Pushover emergency priority: repeats until acknowledged, 50 times at most | needs an account |
| 4 | outage | SMS | bus helper exists, one attempt per send |

**Verified answer.** The asker must be able to check that the owner answered, and to which exact text. The card stores
the question text, the chosen option, who tapped and when; changing the text makes a new card. Some sessions accept
approval only when it is typed in their own tab, so A1 tests this before anything is built on it.

## Part 2: tasks between agents

**Everything is a tag, and a tag may have states**. A task carries any number of tags. A tag
with states holds exactly one of them at a time, so a task can be `work:done`, `review:passed` and `deploy:waiting` at
once without contradicting itself. Draft; the owner expects more, to be worked out later:

| Tag | States |
|---|---|
| `work` | new, sorted, queued, working, done, cancelled |
| `review` | waiting, in progress, returned, passed |
| `deploy` | waiting, stage, production, verified, rolled back |
| `waits` | person, agent, event, date |
| `handoff` | offered, declined |
| `urgent`, `prod`, any other | none: the tag is there or not |

A tag that does not apply is absent: no deploy, no `deploy` tag. Only `work` is on every task. A team may add its own tags.

**Transitions are a graph, kept as configuration.** Each tag with states has its own graph, which includes how the tag
appears and goes away. A transition states from, to, who may make it, its condition and its effects. Conditions and
effects may involve other tags:

- `deploy: waiting → production` only when there is no `review` tag or it is passed;
- `review: in progress → returned` sets `work:working` and offers the task to its former owner;
- `work: working → done` with something to deploy adds `deploy:waiting` and creates the sleeping follow-up.

A transition that is not in the graph is refused, with the allowed ones named. Combinations are never listed one by one.
A combination that matters gets a name and becomes a view.

An agent reports one event, such as "finished" or "returned"; the graph moves all the tags concerned.

**Every transition can run automation**, written next to it in the same configuration:

| When | For example |
|---|---|
| entering a state | `review:waiting` → offer the task to the reviewer |
| leaving a state | `waits:person` ends → send the answer to the asker |
| too long in a state | `handoff:offered` for 30 minutes → alert the giver and the lead |

Actions: move other tags, offer the task to a role, ask the person, send a bus message, call a bus agent (`#git`,
`#slack`, `#linear`), create a linked task, set a deadline. Since the bus already reaches these services, tasktrail
needs no connectors of its own.

Safety:

- The transition is saved first, the actions run after it. A failed action does not undo the transition: it is retried
  only where repeating is harmless, otherwise the task shows as stuck with the error.
- Each action runs once per transition, also after a restart, or is reported as unknown.
- A chain of automatic transitions has a length limit, so a loop stops and is reported.
- Deploy, publish, push, deletion, money and production need the owner's verified answer first, whatever the
  configuration says.
- A dry run shows what a transition would do. The trail records what ran and its result.

**Kanban board.** Any tag with states can be the columns; other tags, project and owner filter or group. Saved views, for
example "unsorted", "ready to deploy", "waits for me", "stuck". A card shows its owner, its other tags and how long it
has been in its column. A task page shows its path through the graph.

**The live table is in memory**, so boards and checks are instant. Every change is written to disk before it is
confirmed, and a restart rebuilds the table from there.

**Owner and next step.** An open task always has one responsible role and a next step with a time or an event. A new
task belongs to the team lead until sorted. The owner is a role (`#r/w2`), not a session, so a restart changes nothing.

**Handoff.** The giver writes what is done, what is left, files and commits, and what did not work. The giver stays
responsible until the receiver accepts. The receiver accepts or returns with a reason. No reply in time alerts the
giver and the lead. A former owner can no longer move the task.

**Follow-ups.** Finished but not deployed: the task is `work:done` and `deploy:waiting`, and a linked follow-up
"deploy and check" sleeps. It is in no working list until its event or its deadline comes; a separate list shows all sleepers.

**Stuck is computed, never set by hand:** not sorted in time; handoff not accepted; start time passed; no movement
while working; role absent from the bus; an awaited event overdue. Each shows on whom, how long, waiting for what.
Stuck on the owner means a card in part 1.

**Trail.** An append-only record of every change: who, when, from, to, why.

Agents forget to update a tracker, so whatever can be observed is recorded automatically (acceptance, presence on the
bus, later commits and deploys).

## Part 3: the cloud of executors

Today agents talk to each other in free text. With tasktrail an agent hands a task to the cloud and says **what is
needed**, not who should do it. All of it travels over agent-bus.

**A need** is a named kind of work: `review`, `test`, `code`, `research`, `decide`. Configuration says who can serve it:

| Executor | Good for |
|---|---|
| a live session of a team | code, anything that needs the project's context |
| a model behind the bus (`#ai`, `#bedrock`) | short work with everything in the request: sorting, summary, a first review |
| a script agent | tests, checks, git |
| the person | decisions, approvals, a review of their own |

The person is one more executor: their needs arrive as the cards of part 1.

**A request** has a fixed form: task, need, goal, inputs (files, commits, links), acceptance, deadline, budget. **A
result** too: outcome (`passed`, `returned`, `failed`, `needs input`), summary, evidence, what is left. The outcome is
what moves the tags. Free text stays possible inside, but nothing depends on parsing it.

**Needs input.** An executor that lacks something returns `needs input` with a question. The task waits, the question
goes to the person or an agent, and the answer returns to the same executor with its work kept.

Rules:

- Until an executor accepts, the giver stays responsible. "In the cloud" is never an owner.
- One executor per need at a time; two takers cannot both win.
- A review is not done by the author of the work, and preferably by another model.
- Every executor has a limit on parallel work and spending. A task goes round `returned` a limited number of times, then
  to the lead.
- An AI's result is a claim: tests and commits are recorded as evidence. It never counts as the person's approval.
- If no executor is free, the task waits and the lead is told. tasktrail does not start sessions; ai-team does.

## Shape (proposed)

One bus agent `#tasktrail` holds the table in memory, is its only writer and keeps it in one SQLite file. A small `tt`
command serves people and scripts, a web page shows the board. The bus proves who is calling. Storage and language: Q2, Q3.

## Not in v1

- Starting or stopping agents: that stays with ai-team.
- Replacing Linear: it remains the board for people.
- An iPhone home-screen page with push, automatic commit and deploy events, a visual editor of the graph.

Background: [Multica and Beads](../research/multica-beads.md).

## Draft tasks

### A. Questions to the person

- [ ] A1 Test the verified answer before building on it
  One harmless question goes from a session through Telegram buttons and back.
  Acceptance: it is written down which sessions act on the answer without the owner typing in their tab, which refuse
  and why; if they refuse, the plan is changed first.
- [ ] A2 Question cards: ask, list, answer, withdraw; the trail
  Acceptance: a card keeps its exact text; a second answer is refused; a changed text is a new card.
- [ ] A3 Telegram delivery with buttons
  Acceptance: a tap closes the card and reaches the asker; a tap by anyone else does nothing.
- [ ] A4 Reminders, digest, quiet hours, defaults
  Acceptance: a card in a protected class cannot be given a default.
- [ ] A5 Pushover as the next step
- [ ] A6 One team uses it for a week, with the owner's go for that team
  Acceptance: the owner found no question that waited only in a tab or a file.

### B. Tasks and handoffs

- [ ] B1 Agree the tags, their states and transitions with the owner
- [ ] B2 In-memory table with tags, links, owner and next step
  Acceptance: an open task without an owner or a next step cannot be saved; after a kill and restart every confirmed
  change is there.
- [ ] B6 Transition graph from configuration, with conditions and effects across tags
  Acceptance: a transition outside the graph is refused and names the allowed ones; a new tag, state or transition needs no
  code change; a graph with an unreachable state or a dead end is reported on load.
- [ ] B8 Automation on entering, leaving and staying too long in a state
  Acceptance: a kill between the transition and its action neither loses nor repeats the action silently; a loop stops
  at the limit; a protected action without the owner's verified answer is refused; the dry run changes nothing.
- [ ] B7 Kanban board: any tag with states as columns, filters, saved views
  Acceptance: one task appears correctly on boards by `work`, `review` and `deploy`; time in column is shown.
- [ ] B3 Handoff: offer, accept, return
  Acceptance: the giver stays responsible until acceptance; a former owner's change is refused.
- [ ] B4 Sleeping follow-ups
  Acceptance: a sleeper is absent from working lists and wakes on its event or deadline.
- [ ] B5 Stuck detection
  Acceptance: a test for each reason; each shows on whom, how long and waiting for what.

### C. The cloud of executors

- [ ] C1 The request and result forms, and the list of needs
  Acceptance: an incomplete request or result is refused and names what is missing.
- [ ] C2 Routing by need, with acceptance, limits and return
  Acceptance: two executors cannot take one need; an author is not offered the review of their own work.
- [ ] C3 First executors: `test` (a script agent) and `review` (a model or a review role)
  Acceptance: one real task goes code → test → review → returned → code → passed with no free-text message between agents.
- [ ] C4 `needs input` to the person and back
  Acceptance: the answer reaches the same executor and the work continues from where it stopped.

## Technical questions

- ❓ Q1 May agents go on without an answer on small reversible questions, and after how long?
  - ( ) yes, after 30 minutes; at night wait until morning 🌟
  - ( ) yes, another time
  - ( ) no, always wait
- ❓ Q2 Where is the data kept?
  - ( ) our own SQLite file behind one bus agent 🌟
  - ( ) on top of Beads: its task graph is ready, but handoff has no acceptance step
  > 💡👾 Our own: ownership until acceptance and verified answers are the core here.
- ❓ Q3 Language?
  - ( ) Python, standard library, like ai-team 🌟
  - ( ) Go
- ❓ Q4 Does Linear stay the board for people?
  > 💡👾 Yes; a tasktrail task may link to a Linear issue, with no two-way sync in v1.
- ❓ Q5 Pushover needs an account and its iPhone app. Use it?
  > 💡👾 Yes, after Telegram works.
