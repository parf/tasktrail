# Tasktrail board and grouped list

**Approved on 2026-12-28.** Keep the light project rows and stage columns of B · Lanes. Add A · Focus's
sidebar with “Needs you” and C · Night's distinct human portraits and agent avatars. The dark background
belongs to the original Night study.

Download [board.html](board.html) and open it in a browser. The demo uses fictional examples and works
offline. Reloading restores the sample data and clears saved filters. No agent receives a message.

## Try the view switcher

Choose **Ideas & Planning**, **Work to be done** or **Deployment Statuses**. Each view has its own
stages. **New** shows the first stage, **Active** the intermediate stages and **Recently done** the
final stage within the last seven days of the sample. **All** includes older results.

- In **Ideas & Planning**, try **Recently done**. TT-248 ended in a decision to keep manual confirmation.
- In **Work to be done**, TT-203 is complete. Its installation is a separate follow-up, TT-196, under
  **Deployment Statuses → New**. Answering the scheduling question on TT-189 leaves it blocked until
  the installer reports a change.

Switch between **Board** and **List** to see the same selection. The sidebar counts requests across
all three views. The **Needs you** filter above the board narrows the current view. In this demo,
drag and **Move to** are available in **Work to be done** only.

## Try the board layouts

Start in **Work to be done** with all filters cleared.

1. In **Projects**, filter by **Major** and **Feature**. Save that combination as “Major features”.
2. Switch to **People** to see who owns the work, then **Triage** to group by type. Both views should
   still show TT-224 and TT-219.
3. Swap X and Y. Clear the filters, then select “Major features” again. The same two tasks return and
   the axes stay where you put them.

Projects, People and Triage change the board axes and preserve the selection.
**Columns** and **Rows** offer stage, project, assignee and type. Choose **None** for rows to get a
single lane. The demo keeps empty columns visible as drop targets. The planned board hides them until needed.

## Try the grouped list

With filters cleared, switch to **List**. Collapse **In progress** and follow **TT-221** from **Needs you**.
Change the grouping to **Assignee**, then return to **Board**. The board keeps its previous axes.

## Original studies

Open [index.html](index.html) locally. Choose A, B or C in the top bar. Each study shows 12 fictional tasks.
Six titles recur, including TT-224. Other tasks, positions and assignees vary with the example.
The three originals show static examples of the filters and the proposed drag interaction.

| Board | What to look for |
|---|---|
| [A · Focus](focus.html) | Can you spot the question that needs you without reading every card? |
| [B · Lanes](lanes.html) | Can you follow a project across stages while keeping other projects visible? |
| [C · Night](night.html) | Can you identify the person or agent holding up work on a dark board? |

## Color and shape

The three fixed meanings come from the owner. **Red signals an alert, green means done or OK, blue means
information.** Use shape and text with color. The proposed hierarchy combines MDHouse's UI and glyph guides
with the status vocabulary referenced by Realty.

| Signal | Background | Border | Foreground |
|---|---|---|---|
| Alert | Light red tint for a live problem | Red edge for urgent action | Alert triangle and specific issue |
| Your decision | Warm tint | Amber edge by default, explicit severity takes precedence | Question mark, or `!?` for conflicting evidence |
| Waiting on an agent | Neutral grey | Quiet outline | Hourglass, owner and elapsed time |
| Information | Subtle blue tint | Fine outline | Blue information mark and short note |
| Done or verified | Muted surface | Quiet outline | Green check and evidence when available |
| Ordinary work | Plain surface | Neutral outline | Title and owner, no status marker needed |

Reserve the strongest edge for a request that needs attention. A task can be important without having failed.
Use a cross only for an attempted check that failed, a stop bar for blocked work, a slashed circle for a
deliberate cancellation and pause bars for postponement. Give projects and people distinct silhouettes.
Keep human portraits and agent marks recognizable at small sizes. A status glyph never doubles as a type icon.

## Move a card

Follow **TT-224 · Add CSV preview** from In progress to Review. The source leaves a gap, the lifted card keeps
its identity and the target previews the review of revision `7c9a3d`. Done is unavailable until review passes.
Reserve a separate outline and insertion marker for movement. Green stays reserved for a completed result.

The [Web Face plan](../work/web-face.md#s7-the-board) describes the intended drag, keyboard and touch behavior.
Moves in the demo change only the sample data.
