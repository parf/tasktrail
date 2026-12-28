# Main ideas

Concepts only. 👤 came from the owner, 👾 is the agent's suggestion and still open. The exact words are
kept privately, in `private/brainstorm/owner-words.md`.

## 0. Its place: under the systems people use

- 👤 It is secondary. The main systems are Jira, Linear, Asana, Notion, even Slack; we talk to all of them.
- 👤 It tracks what we do, so that in the end the work is marked as done in a normal system that people can open.
- 👤 It is for micro-tasks: a task exists, we break it into many components, and none of them, no commit, gets lost.
- 👤 The flow between agents is meaningful and correct.
- 👤 It complements Linear: part of the work now done in Linear moves here. Later some tasks may live only here, without
  Linear.
- 👾 So a link to an outside system is optional: a task may have one, or be complete without it.
- 👤 A fully universal system is possible in some distant future, not now.
- 👾 Two levels: a big task, often from the people's system, and its components, which live here and know their big task.
- 👾 People's systems get only what matters to people: started, needs you, done, with a short summary. Not every small step.
- 👾 A big task counts as done only when no component is open and every commit has a place.

### Input channels

- 👤 Linear is one input channel of many: Slack, Telegram, a voicemail, an email that asks for something.
- 👾 Everything arrives in one place as new and unsorted, with a link to the original.
- 👤 The channels are the ones agent-bus already has, simply connected; our AI agents sort out what each message is.
- 👤 Our outgoing messages carry a tag. A reply to one is recognised as a reply to, say, a comment on a certain task, and
  is tagged accordingly.
- 👤 A reply needs both: which agent to answer, and which tag it was about. If we talked about task 555, it is task 555.
- 👾 The task number is the lasting part. The agent may have changed since; the reply goes to whoever has the task now.
- 👾 The same number goes everywhere: in the channel, in bus messages between agents (which already carry a topic and a
  tag), in commits.
- 👾 How a reply finds its task, surest first: the channel's own reply or thread, then our tag in the text, then an AI's
  guess, which is shown as a guess.
- 👾 A reply is one of: an answer to our question, a correction, a new request, or nothing to do ("thanks"). Each moves
  the task differently.
- 👾 A reply to a finished task opens it again or starts a linked one; it never disappears because the task is closed.
- 👾 An AI prepares it: is it a task at all, a short title, which project, is it a repeat of a known task.
- 👾 One task may have several sources: an email, then a Slack message about the same thing.
- 👤 When the task is done, we report in the channel it came from: what was done, the git commits, "task completed".
- 👤 Or that a part is done and the other parts were put off to something else.
- 👾 What was put off stays a live task with its own time or event, and is reported to the same channel when done.
- 👾 The report is built from the trail, not from an agent's memory, so it names only what really happened.
- 👾 It fits the reader: commits for developers, plain words for a client.
- 👾 A task is not finished until its report is sent, to every channel it came from.
- 👾 A message from outside is a request, not an order: agents do not start on it until the person, or a rule the person
  made, lets it in.

## 1. The person first

- 👤 The first thing to see is what the agents need from the person, so that the person never holds up the work.
- 👤 Use every possible way to reach them, iPhone notifications included.
- 👾 Each question shows what stands still because of it, and can be answered with one tap.
- 👾 Agents ask early, and some small questions need not wait for an answer.

## 2. Tasks do not get lost

- 👤 A handoff from one agent to another is explicit and visible.
- 👤 It is always possible to see where a task is stuck.
- 👾 A task always has someone responsible; the giver answers for it until the receiver accepts.
- 👾 The system itself notices that a task is stuck; nobody has to report it.

### Checkboxes inside a task

- 👤 Each checkbox keeps its ID. If it has none, tasktrail assigns one. You can open, close or reopen the item
  and give it other statuses.
- 👤 You can move the item to a subtask. The checkbox stays in place as a link and shows the subtask's status
  automatically.
- 👤 Every action goes into the checkbox's audit trail. Hover over the checkbox to load and show its history on demand.
- 👾 On a phone, tap for the same history. Show who did what and when.
- 👾 Editing the wording or moving the line preserves the ID. A checkbox ID adds no level to the
  [task number](#numbers). After conversion, the old ID still leads to the subtask and its earlier history.
- 👾 The linked checkbox and the subtask count as one piece of work. Closing or reopening it from either place
  changes the same status.
- 👾 If someone ticks the checkbox while another worker is doing the subtask, notify that worker immediately.
  Closing the item does not confirm that the worker has stopped.

### Assigning work over agent-bus

- 👤 A manager (person or AI) can assign a task, a subtask or a single checkbox directly to an agent on
  agent-bus (AB). The checkbox can stay inside the task.
- 👤 One call to the `tt` MCP tool is enough. Tasktrail sends the assignment to the worker over AB. The manager makes
  no separate bus calls.
- 👤 If the agent does not respond, tasktrail alerts the setter so the assignment cannot disappear unnoticed.
- 👤 Each AB Message ID belongs in the audit trail of the task, subtask or checkbox the message concerns.
- 👾 Delivery and acceptance are separate. The giver remains responsible for that item until the worker accepts.
  Accepting one checkbox leaves responsibility for the parent task unchanged.
- 👾 Report a known delivery failure immediately. Otherwise alert the setter when acceptance or a promised update
  is overdue. Show which item is stuck, who was asked, how long it has waited and what it blocks.
- 👾 Keep the sender, recipient, time and action alongside each message ID. Reassignment preserves earlier IDs.
  A late reply stays with the original assignment.
- 👤 Open question for AB — could the sender recall a message by its AB Message ID?
- 👾 Before delivery, recall would withdraw the message. After delivery, it would ask the worker to stop.
  Show what the worker finished and whether they confirmed the stop. Warn the setter if they try to reassign
  the item while the first worker may still be working.

### People on a task

- 👤 Many people can be attached to a task, and there is always one who answers for it now.
- 👤 It passes along: first the one who set it, then the implementer, then QA; others join, for example as experts.
- 👾 Two separate things: the role on the task (setter, implementer, QA, expert) lasts; "answers for it now" moves.
- 👾 A role may be held by a person or an agent.
- 👾 An expert is asked and answers; being asked does not make them responsible.
- 👾 The setter is the one who gets the report and can say "this is not what I asked for".
- 👾 Each sees what concerns their role: the setter the result, QA what to check, an expert only the question.

### Interactions

- 👤 There are several kinds of interaction inside a task. One is a question: somebody asks another for their experience
  or opinion ("red or blue?").
- 👤 Once answered, it disappears from the one who was asked. The task goes on, or is enriched with the new knowledge.
- 👾 Other kinds: approval (may I?), review (is it right?), handoff (take it over), notice (for your information).
- 👾 They differ in what the other side must do, and in whether the task waits meanwhile.
- 👾 The answer is kept as knowledge of the task: whoever takes it later sees "blue, because…" and does not ask again.
- 👾 Each person has one short list of what is asked of them, across all tasks and kinds. Answered means gone from it.
- 👤 A question usually belongs to a task or a project.
- 👤 It is asked of a person, an AI or a team. The first answer closes it and returns to the person or AI who asked.
- 👤 It appears in messengers, or on the web.
- 👤 It usually needs a fast, instant answer.
- 👾 Asked of a team, it goes from everybody else's list once one member has answered; the answer says who gave it.
- 👾 The first answer may be the quickest, not the best: the asker can say "not enough" and open it again, and another
  member can correct it afterwards.
- 👤 A question has an urgency of two levels, and it decides how the question is shown: now (the default) is posted to
  the person at once; not-now waits for the daily post in the messenger ("x questions are waiting").
- 👤 The web is always on: every open question is there, whatever its urgency.
- 👤 Now is the default because a question is usually asked when the task cannot fully move on without the answer.
- 👾 So a lower urgency is the exception: the asker picks it when the task can go on meanwhile.
- 👤 A question carries the time by which it is needed. When that passes it goes back to the asker: what do you want?
- 👾 The asker then chooses: wait longer, ask somebody else, go on with a provisional answer, or drop the question.
- 👾 The answer to a question at project level is kept for the project, so later tasks do not ask it again.

### Sign-off, review, test

- 👤 Three more kinds of interaction:

| 👤 Kind | What happens |
|---|---|
| sign-off | somebody signs the work off |
| review | somebody reviews it and returns the ticket, through the event system |
| test | somebody tests it and returns the ticket |

- 👾 Returned means back to the one who sent it, with a result: passed, or what is wrong. The return is an event, so it
  can start automation.
- 👾 Sign-off is the "approval" named under Interactions: a decision by someone with the right to make it. Review and test
  produce findings.

### Workers

- 👤 Workers take tasks and add their progress to them.
- 👤 An agent can report which Git revision completes a task, for example `done in XXXX`.
- 👤 This makes it easy for another agent to review the work.
- 👾 Include the task and that exact revision in the review request so the reviewer can compare the change
  with what was asked for, even if the branch has moved on.
- 👾 If there was nothing to commit, say so in the completion report and point the reviewer to the result.
- 👤 A worker can postpone a task for a while.
- 👤 Or start reviews and tests in parallel, each for a specific commit.
- 👾 So the worker can go on meanwhile, and a result says which commit it is about.
- 👾 Open: when newer commits exist by the time a result arrives, does it still count, or is the check repeated?
- 👾 A postponed task says until when or for what it waits, so that it comes back by itself.

### The task as it stands now

- 👤 What disturbs the owner most in existing systems: a huge trail of comments that soon lose their meaning, because
  things are redone and rethought.
- 👤 After some questions and discussion the original task changes a lot, and half of the comments no longer matter.
- 👤 So the statement of the task must be updated constantly, with the help of AI: what is still relevant.
- 👾 A task opens with its current statement: what we do, what is decided and why, what is open, what is left. The
  discussion lies underneath as an archive and is not needed to understand the task.
- 👾 An answer or a decision changes the statement, not just the list of comments.
- 👾 What was dropped stays as one line, "red: rejected, means an error here", so nobody proposes it again.
- 👾 Each line of the statement leads to where it came from.
- 👤 The AI takes a very active part. Where a decision is on the borderline and it might go too far, it proposes and the
  person decides.
- 👤 The form is the one from the owner's plans: the AI offers options 1, 2, 3, or "write your own"; the person answers,
  for example "yes, collapse these comments, they no longer matter".
- 👾 The AI marks the option it recommends and says why in one line, as 🌟 does in the plans.
- 👤 Simple cases, obvious and clear, it does automatically.
- 👾 Every automatic change is visible in the trail and can be undone.
- 👾 Collapsed is not deleted: the comments can be opened again.
- 👾 A proposal without an answer holds up nothing: the comments simply stay as they are.
- 👾 A change of the goal is always such a proposal, never a silent edit. Whoever is working on the task is told at once.

### Is it worth asking, is it worth doing

- 👤 What infuriates the owner: an AI asks whether to run a check it could run itself, or proposes a solution whose
  impact, once somebody looks, is next to nothing.
- 👤 So decisions are checked too: checks before and checks after, whether it makes sense and is worth doing at all.
- 👾 Before a question reaches a person, it passes a gate, held by another AI than the one asking:
  could the asker find it out itself? then go and find out; is the impact measured? then show the number; is the impact
  negligible? then drop it, with one line in the trail; is the step harmless and reversible? then do it.
- 👾 What does reach the person carries its evidence: what was checked, how many are affected, what it costs, what
  happens if nothing is done.
- 👾 The same gate stands before work: a task is weighed before anybody starts on it.
- 👾 After the work: did it have the effect that was promised? The gate and the proposers learn from the answer.
- 👾 "Pointless" is one of the answers a person can give, and similar questions stop coming.
- 👤 An answer is checked too: is it relevant, does it make sense. Sometimes the question is unclear, and the person
  answers something other than what was needed.
- 👾 The check: does it answer this question; does it fit what is already decided; can it be acted on without guessing.
- 👾 If the answer misses, suspect the question first: the AI rewrites it more plainly, with an example or a picture,
  instead of repeating it. Asked again once, not in a circle.
- 👾 Clear answer: act on it, without "did I get you right?". Unclear: show "I understood it so: …, therefore I do …", to be
  fixed in one tap. Work that can be undone goes on meanwhile; work that cannot waits for a clear "yes".
- 👾 The check judges whether the answer was understood, not whether the person is right. If the AI disagrees, it says so
  once, with the reason, and the person decides.
- 👾 An answer may hold more than was asked: a new task, a changed goal, an answer to another question. Nothing of it is lost.
- 👾 Misunderstood questions are counted by who asked: that agent learns to ask better.
- 👾 The gate itself stays cheap: a tiny task is not weighed longer than it takes to do.

### The constitution: stop when it leads astray

👤parf 2026-12-22, about this section: "GREAT !!!"

- 👤 A project has a constitution, as in the owner's plans (http://md/agents/plans.md): CONSTITUTION = LAW. Code, plans and
  decisions comply with it; what the code already does is no excuse; an exception counts only when written in the article.
- 👤 When answers or decisions led to the wrong place, breaking something that was planned, stop and describe the
  contradictions openly.
- 👾 Each step may be sensible and the sum still wrong. So the check compares with the start: the constitution, the goal of
  the task, the decisions made. It is done at every decision, handoff and "done", not only at the end.
- 👾 A contradiction is shown as two sentences side by side, each with its source: "planned: …" and "now: …"; then the step
  where they parted, what is already done because of it, and the ways out.
- 👾 The ways out: go back to the plan; change the plan, openly; for an article, an exception written into it by the owner.
  The AI recommends one. It never smooths a contradiction over, and never calls a change of meaning a clarification.
- 👾 What stops is the work that rests on the contradiction, and everything irreversible. Independent components go on.
- 👾 Three weights: an article is broken: stop, only the owner decides. A goal or a decision is broken: stop, the one who
  decided it chooses. A detail of the plan changed and the goal holds: update the statement, leave a line in the trail.
- 👾 It holds for people too: an owner's answer that breaks an article is not carried out silently. The person sees "this
  goes against article 4", and either takes it back or changes the article.
- 👾 A standing rule made from an answer never outranks the constitution.
- 👾 After the way out is chosen, all that grew from the wrong step is found by the trail and checked again.

### Impact

- 👤 A task has a metric, its impact: how important it is and whether it is worth doing at all.
- 👤 AI agents assess it automatically and really look at the value.
- 👤 It can change after a review and be updated several times.
- 👾 Impact stands next to cost: a small gain for a minute of work is fine, for a week it is not.
- 👾 It says what it rests on: measured, estimated or guessed. A guess on an expensive task is measured first.
- 👾 It is assessed by another agent than the one who proposed the task.
- 👾 It is assessed anew when something changes: a new fact, a changed goal, cost far above the estimate, a review, and
  after the work, when the real effect is known.
- 👾 If it falls below what makes sense while the work is going on, that is a reason to stop and say so.
- 👾 A component is judged by its big task: a dull step may be needed for a valuable whole.
- 👾 The person's word is above the metric: "do it anyway" and "not worth it" both stand until the person changes them.
- 👾 Impact is not urgency: urgent says when, impact says whether.

### More metrics, perpendicular to impact

- 👤 Impact is probably not the only metric; there are several, perpendicular to each other. The set below was
  proposed by the agent and liked by the owner.
- 👾 The test: each metric answers its own question and changes its own decision. If two change the same one, drop one.

| 👤 Metric | Question | Decides |
|---|---|---|
| impact | what does it give? | whether to do it |
| cost | how much time and money? | whether it is worth it, and who does it |
| urgency | what is lost by waiting? | when |
| risk | what can break, can it be undone? | how many checks, and whether the person must agree |
| clarity | is it obvious what to do? | start, or find out first |
| human involvement | how many people are needed, how much of them, how long will we wait? | how to need them less |

- 👾 Confidence is a mark on each metric (measured, estimated, guessed), not a metric of its own.
- 👾 Age, how many tasks wait for this one, and "stuck" are computed, and raise the urgency.
- 👾 No single total score: a high risk would disappear behind a high impact. Rules use the metrics separately.
- 👾 A metric is a tag with states (`risk:high`, `clarity:low`), so transitions, automation and views work on it too.
- 👾 For example the view "high impact, low cost, low risk, clear, needs no person": what agents may do at night.

### Human involvement

- 👤 People almost always slow the whole system down: we may wait a day or several days for an answer from some outside
  person who is involved, when we could do it all in one, two or three hours.
- 👾 So a task shows two times: worked and waited, and on whom it waited.
- 👾 Before the work starts, the agents look ahead for what will be needed from people, and ask for all of it at once and
  early, while they do what does not depend on it.
- 👾 For each person involved: is this person needed at all? Can it be found out, tried out, or decided provisionally and
  corrected later?
- 👾 When a person is silent: remind, then another channel, then somebody else who can answer, then the owner is told
  "three days of waiting for one answer", with a way around it.
- 👾 Going around a person never means going around a permission: what needs a "yes" waits for the "yes".
- 👾 The usual answering time of a person is known from the past, so the plan counts with it.

### Numbers

- 👤 A task has a number, and people discuss it by that number in Slack, Telegram or anywhere else.
- 👤 Numbers are not plain digits but a hierarchy: short for important tasks, longer for small ones, so that people carry
  no extra mental load. The owner has more ideas on this; to be worked out.
- 👾 A number once given always leads to its task, even if the task moves or becomes more important.
- 👾 It should be easy to say aloud and hard to mishear, since the owner often dictates.
- 👤 A task that has an outside source keeps that source's ID, for example Linear's `RLM-1234`.
- 👤 Our own parts get a numeric suffix: `RLM-1234.2`, at most `RLM-1234.1.2`. Two levels are most likely enough.
- 👤 Tasks with no outside source get our own prefix; there may be several prefixes.
- 👾 If such a task later gets an outside ID, or a task has several sources, one ID is the main one and the others keep
  leading to it.

### Splitting

- 👤 When a significant part of a task is done, or parts of it are held by other tasks, the task splits by itself: the
  done part becomes a done task, the rest becomes a new task.
- 👤 It can split many times, and into several new related tasks.
- 👤 Example: the importer is started; we wait 7 days for it to finish and only then do the next minor task.
- 👾 A split never changes the top ID. The rest becomes a sibling (`.4`), not a third level, so two levels stay enough.
- 👾 The new task inherits the current statement: what is decided, dropped and open, so nobody asks again.
- 👾 Split when the rest waits for something else and the done part is useful by itself. If the result does not work
  without the rest, a split would be a false "done".
- 👾 The obvious case, such as waiting on a timer, splits automatically; a borderline one is proposed to the person.
- 👾 The setter is told: this part is done, the rest is in task N and waits for this.

### Relations between tasks

- 👤 related, blocked-by, blocking, follows (soft).
- 👤 duplicate-of, and split-from / continues: where the rest of a split came from.
- 👾 blocked-by and blocking are one link seen from two sides, kept once.
- 👾 follows is an order by preference: an agent may take the task earlier if that breaks nothing.
- 👾 A link may point to an outside task that was never brought in here, by its outside ID.
- 👾 Waiting for a date is a `waits` tag, not a relation; "7 days after the import" is blocked-by the importer task plus
  a time.
- 👾 Relations start automation: when the blocking task closes, the waiting one moves into the queue by itself.

## 3. Many states at once

- 👤 The main difference from Linear: very many states, with transitions between them, a many-dimensional graph.
- 👤 Everything is a tag, and a tag may have several states.
- 👤 New and unsorted, queued with a planned time, done but not deployed are clearly different things.
- 👤 What waits for a deploy lives as a follow-up and does not distract from other work.
- 👤 A live in-memory table with a kanban board over it.
- 👾 The same tasks can be laid out on the board by any tag.

### Views

- 👤 A board is one of many ways to look at the tasks. The owner's Linear board is an example, not the model.
- 👤 A view leaves out what is not interesting now, and tasks in internal states.
- 👾 A state can be internal: agents see it, the person's views leave it out unless asked.
- 👾 Hidden is not lost: a view says how many tasks it leaves out, and what is stuck or waits for the person comes
  through any filter.
- 👾 One view shows the big tasks with a summary of what is inside each: parts done, being done, waiting for the person.
- 👤 The owner already uses many statuses, and Linear projects as extra dimensions, though they are not really projects.
  Linear is not flexible enough for this; that is why the owner wants to move part of the work here.
- 👾 So the person's own dimensions are tags with states too, for example `when`: now, near future, future, paused.
- 👤 The person chooses what goes on the X axis (columns) and the Y axis (rows).
- 👤 Provide a fast switcher for three conceptual views.

| 👤 View | What belongs here |
|---|---|
| Ideas & Planning | Ideas and plans before any code. Some may never lead to code. |
| Work to be done | Work to carry out. Exclude pending installs. |
| Deployment Statuses | Track deployments separately. |

- 👾 A planning decision can finish without creating an implementation task. If work proceeds, link it to
  the decision. If only installation remains, track that follow-up in Deployment Statuses.
- 👾 Choose the view first, then use a board or a grouped list for the same selection.
- 👤 Include a conventional compact task list with groups, as in the owner's example.
- 👾 Start with collapsible groups by stage. Keep the same tasks and filters when switching between the
  board and the list. A closed group still says how many tasks need a decision.
- 👾 Offer Projects, People and Triage as board layouts. Each keeps stage on X and changes Y to project,
  assignee or type. Keep the active quick filters when switching layouts.
- 👾 Start with stage across and project down. Swap axes without changing the tasks or their order within a group.
- 👤 A column with nothing in it is not shown, and comes back when a task lands in it. On the owner's board Needs More
  Work, In Review and QA were away because he had dealt with everything.
- 👾 Those are the columns where a task waits for the person, so "empty" means "nothing is asked of me", and the view
  says so in one line.

### Fast filters

- 👤 Offer New, Active and RecentlyDone filters.
- 👾 Apply the filter within the chosen view. A finished implementation and its pending install have
  different outcomes. Only a verified deployment counts as recently done in Deployment Statuses.
- 👾 Try seven days from completion for RecentlyDone. Editing a comment does not restart the clock.
- 👤 Provide many fast filters, including custom ones. The first three groups are below.

| 👤 Tag | Values |
|---|---|
| size | major, minor |
| type | idea, bug, feature, empty = a plain task |
| when | Near Future, Future, Paused |

- 👤 Empty is the default and means the most common value.
- 👤 Agents fill in what they can, especially the tags of a request that came from Slack.
- 👾 A fast filter is one tap above the board, not a query builder.
- 👾 Give a combination of filters a name and reuse it in one tap. Changing axes keeps the filter active.
- 👾 "Not sorted yet" is therefore a state of its own, not an empty tag.
- 👾 major is the person's word and stands above the computed impact; it is also what earns a short number.
- 👾 Open: are `when` and `size` the person's own (another person sees their own values) or common to all on the task?

### Projects as tags

- 👤 The owner likes Asana's way: a task can be in many projects, a project is a filter, and each project has its own
  subtags inside.
- 👾 This needs no new concept: a project is a tag, and its subtag is the state of that tag. One task is at once
  `Revenue: test` and `Infra: queued`.
- 👾 The subtags of a project are set by whoever leads the project, not by each participant.
- 👾 An outside system that allows one project gets the task's main project; the others live only here.

### People and teams

- 👤 The system must support people and teams.
- 👾 A role or a question may be addressed to a team; one member takes it, so there is still one who answers now.

### What the owner's Linear shows

Looked at on 2026-12-23: the configuration of team RLM (statuses, projects, labels, views), not the tasks themselves.

- 👾 Its 11 statuses answer six different questions in one line: stage of work (Todo, In Progress, Done), review (In
  Review), QA (QA, Needs More Work), deploy (Waiting for Deploy), when (Backlog, Future), outcome (Canceled, Duplicate).
- 👾 The line misleads in three places: Future counts as canceled, Needs More Work stands beside Todo and loses who
  returned it and why, Waiting for Deploy counts as active work.
- 👾 There is no status for "new, unsorted" and none for "waits for a person".
- 👾 Its 17 projects are three things: real projects with an end, endless themes (Revenue, Retention, Infra), and the
  owner's own dimensions (parf-major, Near Future, Paused). A task has one project, so these exclude each other.
- 👤 Projects as dimensions were the owner's uncanonical use, for lack of an alternative; they made his usual board
  possible.
- 👾 On that board "when" is written twice and disagrees: a task in the row Near Future and the column Future.
- 👾 Tasks in work lay in "No project", so that row really meant "not sorted by me yet".
- 👾 Hypothesis Status is a second state machine made of labels: a tag with states already in use.
- 👾 The status of a project does not follow from its tasks: one is 100% done and still In Progress.
- 👾 To keep: label groups with one value as the model of a tag with states; Type, Component, Area as plain tags; a
  one-line description of each state; views by role (My Issues, QA Queue, My Tasks for Others, Delivery Report).
- 👾 Not to repeat: one line of statuses; Duplicate as a status (it is a relation); a big task's status set by hand.
- 👾 Back to Linear: its single status is computed from our tags by a table. A status moved by hand in Linear is an
  incoming event for us, not an overwrite.

## 4. Transitions do the work

- 👤 Every transition runs some automation.
- 👾 Staying in one state for too long is a trigger too.
- 👾 Some steps always wait for the person, whatever the automation says: deploy, deletion, money.

## 5. The cloud

- 👤 Much of the work is done by backend AI systems: automatic testing, review and so on.
- 👤 Agents talk formally instead of in free text, over agent-bus.
- 👤 A task is handed to a cloud, where it gets done. When input or a review from the person is needed, it can be had.
- 👾 When the manager has not [named a worker](#assigning-work-over-agent-bus), the cloud chooses one based on
  the kind of work needed.
- 👾 A worker who needs help mid-task describes the work needed and leaves the choice of colleague to the cloud.
- 👾 The person is one of the executors in the cloud.

## 6. Advice of the experts

2026-12-22, from `#tt/fable` (product and people) and `#tt/astra` (the system). All of it is 👾: suggestions, not agreed.

- 👾 **An answer becomes a rule.** Any answer can be kept in one tap as a standing rule ("buttons are always blue"). Rules
  are listed, can be switched off, and show how many questions they saved. The person's list gets shorter every week.
- 👾 **Dependencies.** A big task says what belongs together, not what waits for what. A component names the result it
  needs, so documentation can go on while QA waits for the code.
- 👾 **An answer belongs to a question, not only to a task.** On task 555 two questions may be open; a late "yes" must not
  approve the wrong one. Questions that no longer apply are withdrawn.
- 👾 **Silence has an agreed outcome.** A blocking question has a deadline and says what happens without an answer: a default
  where it can be undone, otherwise only the dependent work is parked. Silence never grants permission.
- 👾 **Tags may pull in opposite directions.** A restriction wins over urgency. A cycle of rules is stopped and shown once.
- 👾 **Trust in the AI's tidying.** The statement shows what changed since the person last looked. What the gate dropped
  lies in one list, with "this should have reached me"; the misses are counted.
- 👾 **An attention budget per person.** Only what blocks the most interrupts; the rest comes in one batch at a chosen time.
  Outsiders get one ordinary message. Who was waited for is shown to the owner, not to that person.
- 👾 **No forms.** The person never sets a tag or a metric; agents do. Each field has one owning side: Linear for the big
  task, tasktrail for its components.
- 👾 **Merge** the gate before work with the impact and cost metrics: both decide whether to start. The gate before a
  question to a person stays.

## 7. Ways of access

- 👤 Four ways in are the CLI, the web interface, MCP and agent-bus.
- 👤 The CLI command and the MCP tool share the name `tt`.
- 👤 Tasktrail serves MCP over HTTP(S).
- 👤 Messengers and email come through agent-bus, which has a system of events.
- 👤 Git is a way of access too.
- 👤 So are outside task systems, ideally by agent-bus logic.
- 👾 So tasktrail is one more subscriber on the bus, and each outside system is a helper on it, as Linear already is.
- 👤 The Linear helper needs events added, most likely by polling about every 10 minutes.
- 👾 Polling asks "what changed since the last time", so after a gap it catches up by itself and nothing is missed.
- 👾 A commit that carries a task ID takes its place in the trail by itself. A commit without one is not lost: an AI
  places it, or it is shown as unplaced.
- 👾 What happens in git moves states: a pull request opens the review, a merge ends it, a deploy closes the wait.
- 👾 A helper subscription forwards new matches once without replay. After a gap, reconcile through the
  source helper. If it cannot recover the missing interval, show the gap and ask the AB team for support.
- 👾 One set of actions (create, hand over, ask, answer, change a state, split) behind every way of access.
- 👾 A manager can start a [handoff](#assigning-work-over-agent-bus) from the CLI, web or MCP. Tasktrail delivers
  handoffs, questions and notices over the bus.
- 👾 The trail records who did each action and through which way.
- 👾 A messenger is not a protocol of its own, but for most people it is the only face they see, so how a question
  looks there is designed, not left to the channel.

## 8. Work plan

- 👤 Build the backend in Rust with Tokio and Axum. Keep the system modular and release the Web Face separately.
- 👤 Tasktrail is a client of agent-bus. Reuse its capabilities, including `#ai`. Bring gaps to the AB team.
- 👾 The [work plan](../work/README.md) maps these decisions to releases. The
  [AB review](../work/agent-bus.md) records what the bus already provides.

## Together

A big task comes from a system people use or starts here. Its components can be as small as a checkbox. Tags
describe their states. A transition starts automation. Tasktrail sends work to a named agent or lets the cloud
choose a worker. The worker's result triggers the next transition. Agents involve people only for decisions
that people alone can make. When all components are done, tasktrail reports back to the originating system,
if there is one.

## Still to discuss

- Who can accept an assignment on behalf of a team?
- If AB supports message recall, should the sender have to give a reason?
- Which checkbox statuses should people see beyond open and closed?
- For a task that is in both systems: which side decides its status when they differ?
- Who breaks a big task into components, and how small is too small?
- When all components are done, does the system close the big task itself, or does the person?
- What does the person want to see besides what waits for them?
- Which reports go out by themselves, and which wait for the person's look first?
- Does "done" mean the code is ready, or that it works in production?
- When an agent answers for a task, is there always a person behind it, and who?
- Which senders and channels are let in without asking the person?
- memex already collects and sorts mail and notes: does it pass tasks on, or does tasktrail read the channels itself?
- One tracker for all projects, or one per team with a common view?
