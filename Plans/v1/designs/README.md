# Which board makes the next action easiest to find?

Open [index.html](index.html) locally. Choose A, B or C in the top bar. Each study shows 12 fictional tasks.
Six titles recur, including TT-224. Other tasks, positions and assignees vary with the example.
Compare them at desktop width and on a phone. These are static HTML design studies.
Filters and moves illustrate the proposed interaction. Product implementation waits for the owner's choice.

| Board | What to look for |
|---|---|
| [A · Focus](focus.html) | Can you spot the question that needs you without reading every card? |
| [B · Lanes](lanes.html) | Can you follow a project across stages while keeping other projects visible? |
| [C · Night](night.html) | Can you identify the person or agent holding up work on a dark board? |

**Astra recommends B.** Project rows make it easy to compare stages across projects.
For the next iteration, try A's prominent question shortcut and C's distinction between people and agents.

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
No move in a design document sends a message or changes a task.
