# Web face

One workstream of the [work plan](README.md). It is built and shipped by itself, behind one contract with the core.
The ideas it serves are in [ideas.md](../brainstorm/ideas.md).

**Design chosen on 2026-12-28.** Use the [combined board](../designs/README.md) as the visual reference.
Keep B's light project rows and stage columns, A's sidebar with “Needs you” and C's human and agent avatars.

## What it is for

The web face shows every question, task and trail the person may see, whatever the urgency
([Interactions](../brainstorm/ideas.md#interactions)). The first screen shows what agents need from the person
and which work is waiting for an answer
([The person first](../brainstorm/ideas.md#1-the-person-first)).

## Rules of this workstream

1. **A separate project.** It has its own source folder, build and deployment. A release of the web needs no release
   of the core.
2. **No workflow logic in the browser.** The core decides what is asked of whom, what is stuck and what a view leaves
   out. The browser shows views and sends actions.
3. **No bus secrets in the browser.** The browser talks to the web HTTP interface of tasktrail as a signed-in person.
   It never talks to agent-bus.
4. **The same use cases as `tt`.** Every action in the web also exists in the CLI and in MCP.
5. **Phone first.** Every screen works on a phone with one thumb. Hover is never the only way to anything.
6. **Fixtures first.** Each deliverable is built and checked against recorded data before the core can serve it.
   Fixtures are sanitized. They hold no real names, messages, task texts or IDs.
7. **No forms.** The person answers, decides and corrects. Agents fill in tags and metrics
   ([Advice of the experts](../brainstorm/ideas.md#6-advice-of-the-experts)).

## People who use it

| Who | Comes for | Arrives from |
|---|---|---|
| Owner or manager | what waits for me, what is stuck, assigning work | a messenger link, the phone |
| Setter of a task | the result, and "this is not what I asked for" | a report in the source channel |
| Expert | one question | a messenger link |
| Reviewer, QA | what to check and for which revision | a messenger link, the desktop |

AI agents do not use the web face. They use `tt`, MCP and the bus.

## User scenarios

Each scenario says what the person does and what they must see. The acceptance checks are built on them.

### S1. Answer a question

1. A messenger post says a question waits and gives a link.
2. One tap opens that question on the phone. A person who must sign in first lands on the same question afterwards.
3. The card shows what is asked, who asks, the task, what stands still because of it, the time it is needed by,
   what the asker checked, the options, and the recommended option with one line of reason.
4. One tap answers. The person can also write their own answer.
5. The question leaves the list. The task goes on.

A closed card accepts no more answers. It shows the answer and who gave it, or a link to the replacement
question if the asker revised it. The original messenger post may remain. Its link opens the closed card.

### S2. See my whole list

The person opens the web with no link. The first screen lists everything asked of them, ordered by how much work each
item blocks. An empty list is one line that says nothing is asked of you. The first release lists questions. Approvals,
sign-offs and reviews join the list in later deliverables.

### S3. Find where a task is stuck

The person types or dictates a task number. The task opens with its current statement
([The task as it stands now](../brainstorm/ideas.md#the-task-as-it-stands-now)). One line above it says who answers
for the task now, since when, and what it waits for. Two times are shown, worked and waited, with the name of whoever
it waited on ([Human involvement](../brainstorm/ideas.md#human-involvement)).

### S4. Read the trail

The statement comes first. The discussion lies underneath, collapsed. Each line of the statement opens its source.
Changes since the person's last look are marked. The person can undo an automatic edit of the statement or of the
collapsing of comments. Nothing else has an undo. A message that was sent and an action outside tasktrail stay done.

### S5. Work with checkboxes

A task shows its checkboxes ([Checkboxes inside a task](../brainstorm/ideas.md#checkboxes-inside-a-task)). A tap
opens, closes or reopens one. A checkbox that was moved to a subtask shows the subtask's status and leads to it. A tap
on the mark beside a checkbox shows one line of history with who, what and when. The full history loads on request.

### S6. Assign and watch

A manager assigns a task, a subtask or a checkbox to a named agent, or leaves the choice to the cloud
([Assigning work over agent-bus](../brainstorm/ideas.md#assigning-work-over-agent-bus)). The item then shows up to
three separate states.

| State | Meaning |
|---|---|
| queued | the bus accepted the message into an inbox, even if no worker was waiting |
| acknowledged | the worker said it saw the message. This state is optional |
| accepted | the worker took the responsibility |

Until "accepted" the giver answers for the item. When acceptance or a promised update is overdue, the setter is
notified and sees which item is stuck, who was asked, how long it has waited and what it blocks. The setter can wait,
reassign or ask the worker to stop.

Tasktrail sends a stop request as an ordinary AB message. The item shows
"stop requested" and later "stop confirmed" as two states, with what the worker finished before stopping. If the setter reassigns the item
before confirmation, the screen warns that both workers may be active.

### S7. The board

**Choose a view.** The fast switcher selects a set of items. The same selection is available as a board
or grouped list. The proposed filter meanings below apply within the selected view.

| View | New | Active | Recently done |
|---|---|---|---|
| Ideas & Planning | Proposed ideas | Ideas being explored or planned | Decisions reached, including a decision to stop without writing code |
| Work to be done | Work awaiting a start | Work under way, in review or waiting on a dependency | Completed work, whether or not installation is needed |
| Deployment Statuses | Pending installs | Installs under way, blocked or awaiting verification | Verified deployments |

Start with **All** in the selected view. Offer **New**, **Active** and **Recently done** in one tap.
For the trial, New covers the first stage regardless of age. Active covers the intermediate stages,
including blocked items. Recently done covers the last seven days of completions. A later comment does
not extend that period. Reopening removes an item from Recently done. All includes older results.

An idea may end with a decision alone. When work follows, link to it from the decision. Where one part
is complete and awaiting installation while another part needs work, show the install follow-up in
Deployment Statuses and only the unfinished part as active work. Link each follow-up to its source and
show the next view on handoff. Finishing one part never marks the entire task deployed.

Keep filters through view changes, show matching and total counts for the selected view and offer a reset.
“Needs you” covers all three views within the caller's access. A shortcut reveals the request in its own
view even when filters hide it. Let the person return to the previous selection.

**Choose a layout.** Projects, People and Triage are board presets within a view.
The default board uses stage columns and project rows. The sidebar keeps “Needs you” above the people
and agents. Each assignee has the same portrait or robot mark on cards and in the sidebar. On a phone,
keep the attention shortcut in reach while leaving room for a full card.

Choose X (columns) and Y (rows) independently from the available tags and fields. For example, keep stage on X
and change Y from project to assignee to see who holds the work. Swapping axes changes only the view.
An empty column hides until a task lands in it or a drag exposes an allowed destination.

Projects, People and Triage keep stage on X and group rows by project, assignee or type respectively.
One tap applies the axes and keeps the filters. A manual axis change clears the preset highlight
if the axes no longer match it.

Keep frequent [filters](../brainstorm/ideas.md#fast-filters) one tap away. Include project, assignee, size,
type and time. Save a combination such as “Major bugs” as a named quick filter. Applying it changes
the matching tasks and preserves the axes. Clearing the current filters keeps saved choices. Removing a saved
filter leaves all tasks untouched. Keep “Needs you” reachable even when the matching list is empty.
Show how many distinct tasks the filters hide.

**Grouped list.** Switch between Board and List without losing active filters or the task in focus.
List starts grouped by stage. The person can group by project, assignee or type instead. Each layout
remembers its own settings. Changing the list grouping leaves both board axes intact.

Use a compact row with status, task ID and title on the left, then tags, assignee and date. Keep the
title readable on a phone. A group header folds or expands the rows and always shows the matching count
and how many need a decision. Folding changes no totals. A “Needs you” shortcut reveals the task even
inside a collapsed group. Rows offer the same **Move to** action as cards.

Drag a card to reorder within a column or move it between columns. Keep the source position visible,
show the insertion point and preview the effect before release. A normally hidden empty column becomes
a drop target when permitted. In a two-axis view, name both changes if a move crosses a row and a column.
Show why a destination is unavailable. With assignees on X, crossing a column proposes a handoff. With stage
on X, it proposes a stage change. Moving across a project boundary must preserve unrelated memberships.
Provide a keyboard and touch **Move to** action with the same choices.

On release, send one move with the current card version and destination. A protected transition still
requires its usual confirmation. On refusal or a concurrent edit, show the authoritative position and reason.
Escape or dropping outside the board cancels the move.

### S8. Sign off, review, test

The reviewer opens the request and sees the task's statement beside the exact revision to check
([Sign-off, review, test](../brainstorm/ideas.md#sign-off-review-test)). One action returns the ticket as passed, or
with what is wrong.

### S9. A contradiction

Work has stopped because it goes against the constitution or the goal
([The constitution](../brainstorm/ideas.md#the-constitution-stop-when-it-leads-astray)). The person sees the planned
sentence and the present one side by side, each with its source. Below them are the step where they parted, the work
already done, and the ways out with one recommended.

## Deliverables, in order

Each deliverable is useful by itself and ends when its acceptance checks pass. The order follows what the person gains.

| # | Deliverable | Scenarios | Needs from the core |
|---|---|---|---|
| W0 | Shell with build, deployment, fixture player and stable URLs | none | nothing |
| W1 | My list of questions, read only | S2 | view "asked of me" |
| W2 | Question card with one-tap answer | S1 | action "answer", live updates |
| W3 | Task page with statement, who answers now, worked and waited | S3 | view "task" |
| W4 | Trail under the statement, what changed, undo of reversible edits | S4 | view "trail", action "undo" |
| W5 | Checkboxes with short history | S5 | checkbox actions and history |
| W6 | Assignment states, overdue notice, stop request | S6 | assign, stop request, queue and acceptance states |
| W7 | Other kinds in my list, "pointless", "not enough", standing rules | S1, S2 | those actions |
| W8 | Planning, work and deployment views with board and grouped list layouts, shared filters and drag and drop | S7 | view membership, completion times, saved filters, permitted moves, consequences, move action |
| W9 | Sign-off, review and test screens | S8 | review actions, revision of a task |
| W10 | Contradiction screen | S9 | view "contradiction" |

**The first release is W0 to W2, questions and answers only.** On fixtures it needs nothing from outside. Its release
to real people waits for a sign-in and an identity mapping that the agent-bus team supports. The present `/session` and
`/groups` interfaces of agent-bus are unstable admin interfaces and are not used. [agent-bus.md](agent-bus.md) tracks
this gap.

W3 and W4 make the second release. The order of the rest is decided after people use the first two.

## What the web face needs from the core

This is a request to the core workstream. Names are provisional.

### Views

A view is a finished answer to a person's question. The core computes it for the signed-in person.

| View | What it returns |
|---|---|
| asked of me | open items for this person or their teams, each with kind, task, asker, needed-by time and what it blocks |
| question | text, options, recommended option with its reason, evidence, urgency, state, and the closing answer if closed |
| task | current statement, roles, who answers now and since when, what it waits for, both times, relations, checkboxes |
| trail | entries with author, way of access and time, which are collapsed, what changed since a given time, which can be undone |
| checkbox history | the last entry, and the full list on request |
| board and grouped list | selected view, available filters and counts, axes, grouping choices, ordered items, attention across views, active and saved filters, empty columns, permitted destinations and consequences |
| assignment | queue, acknowledgement and acceptance states, the agent asked, the time waited, stop states |
| contradiction | both sentences with sources, the step of parting, the work done, the ways out, the recommended one |

Each item carries its stable ID and URL. A link from a messenger opens exactly that item.

Switching views, changing axes and applying filters are board queries. They never change a task or trigger
automation. Only an explicit move can change the fields represented by the destination cell.

### Actions

These are the use cases that the CLI and MCP call. The web sends the action and the ID. The core checks the right to
do it and answers with the new state of what changed.

- answer a question
- say "pointless", reopen as "not enough", keep an answer as a rule
- approve, sign off, return a review or a test with a result
- open, close or reopen a checkbox, move it to a subtask
- assign to a named agent or to the cloud, reassign, request a stop
- save or remove a personal quick filter
- reorder a card or move it to an allowed destination
- change a state or a tag, postpone until a time or an event
- undo a reversible automatic edit, expand or collapse comments
- choose a way out of a contradiction

An answer to a closed question returns its current state without changing it.

### Live updates

- The server pushes a stream of changes for what the person has on screen and for their list.
- After a gap the web asks for everything since its last change. A phone that slept catches up with no full reload.
- A fixture is a recorded stream in the same format, sanitized.

### Identity

- Who the signed-in person is, their teams, and their role on each task.
- A sign-in that survives a tap from a messenger and returns to the linked item.

## Acceptance checks

Each deliverable passes these checks.

- It runs against fixtures alone, with the core switched off.
- It runs against the real core with a change of configuration only.
- Each scenario step works on a phone-size screen by touch, and on a desktop by keyboard.
- A search of the built files and of the fixtures finds no bus address, token, secret or real personal data.
- No screen computes who is asked, what is stuck or what is hidden. Given a fixture that states something surprising,
  the screen shows the surprising thing.

The following checks cover individual scenarios.

- **S1.** A signed-in person gets from the link to an answered question in at most two taps.
- **S1.** After the answer the question leaves the list within a few seconds with no reload, on a second device too.
- **S1.** A question answered in a messenger leaves an open web list the same way.
- **S1.** A second answer to a closed card is refused, and the card shows the answer that closed it.
- **S2.** An empty list shows the one line and no empty table. The order is the core's order.
- **S3.** A task opens by its number, by an outside ID such as `RLM-1234`, and by a checkbox ID. An old number of a
  moved task still opens it.
- **S4.** The statement is readable with every comment collapsed. An undo appears in the trail. An entry that cannot
  be undone offers no undo.
- **S5.** The short history appears on tap. The full history is not requested until asked for.
- **S5.** A linked checkbox never shows a status that differs from its subtask.
- **S6.** A fixture with a silent agent produces the overdue notice with its three ways out.
- **S6.** "Queued", "acknowledged" and "accepted" are shown as different states. So are "stop requested" and "stop
  confirmed". No screen uses the word recall.
- **S7.** An empty column is absent and returns live when a task lands in it. The count of left-out tasks is shown.
- **S7.** Finish planning without creating a coding task. An install awaiting release appears under Deployment
  Statuses only. Verify the install and check that Recently done uses the verification time.
- **S7.** Save a filter, switch through the board layouts, swap axes and reapply it. The same task IDs match.
  Changing the view triggers no handoffs or workflow transitions. A task in two project rows counts once.
- **S7.** Switch to List, collapse a group with a pending question and follow the question from “Needs you”.
  The row comes into view. Regroup by assignee and return to Board. The filters and original axes survive.
- **S7.** Reorder a filtered list, move into an empty stage and cancel a drag. Hidden cards keep their relative order.
  Verify the same result with touch and keyboard. A refused move cannot start automation.
- **S8.** The review screen names the revision. A return with no result is impossible.
- **S9.** Both sentences and both sources are visible on a phone with no sideways scrolling.

## Not in this workstream

- **How a question looks in a messenger.** The content of the card is one model in the core. The web and the
  messengers both render it. [README.md](README.md) names the channels adapter that owns the messenger presentation.
- **Notifications.** They go through agent-bus. The web receives the person who tapped the link.
- **Setting up tags, transitions and automation.** Agents and `tt` do that first.
- **Reports to outside systems.**

## Proposal, not planned

**A one-question link for an outside person.** Somebody with no account would get a link that shows one question and
nothing else, and stops working after the answer. It opens task data to a person outside the sign-in. It is built only
after the owner authorizes it and a privacy review passes.

## Open

- How long should Recently done cover? The demo uses seven days.
- Which checkbox statuses does a person see beyond open and closed?
- Are `when` and `size` the person's own, or common to everybody on the task? The answer changes the board.
- Does one web face serve all projects, or one per team with a common view?
- The frontend technology is not chosen here.
