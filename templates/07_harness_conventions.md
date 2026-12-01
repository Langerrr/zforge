# Harness Conventions — {Feature Name}

> Last updated: {DATE}
> Written by whoever learns the fact, at the moment of learning

How this project's code is **run and observed**. Facts about the harness, not about the product:
which commands interact, which tear down state, which defaults bound nothing, and which ways an
observation can read as a pass without having checked anything.

Listed under `## Read first` in every phase that runs the project's commands.

Each row states what is true and what to do about it. A row arrives when someone pays for a fact
once, and it is here so nobody pays for it again.

---

## Commands

<!-- Interactions, side effects, and false greens. The third column is what a phase should do
     differently, stated as an instruction rather than as a warning. -->

| Command | What is true | Write specs accordingly |
|---------|--------------|-------------------------|

<!-- Worked examples of the row shape:

| `pnpm test` | Probes are written and deleted mid-run, so a concurrent `tsc` fails TS6053. Not independent of `typecheck` or `lint` | Run the three serially |
| `pnpm image:smoke` | Ends in `down()` → `docker rm --force --volumes` | Destroys the corpus. Run it last, with nothing after it depending on container state |
| `pnpm test -t <name>` | A filter matching nothing exits 0 | Assert the selected count. Exit code alone cannot tell a pass from an empty selection |

-->

## Test harness

<!-- Framework defaults and lifecycle facts — what runs before what, what inherits what,
     and where an exception is swallowed. -->

| What is true | Write specs accordingly |
|--------------|-------------------------|

<!-- Worked examples:

| `use.actionTimeout` defaults to `0` — no bound. A `click()` on an absent control waits out the whole test timeout | Set an explicit `actionTimeout`. A hung run means a missing control, not a slow one |
| `page.addInitScript` runs before `document.documentElement` necessarily exists, and an init script's exception does not fail the navigation | Guard the observe target. A watch reporting nothing and a watch that never ran read identically |
| `browser.newContext()` inherits the project's `use` options | Name the storage state explicitly, or a second context arrives holding the suite's session |

-->

## Destructive steps

<!-- Commands that destroy state. Run them only where that state can be thrown away. -->

| Command | What it destroys | What depends on that state |
|---------|------------------|----------------------------|

---

## When the feature is finished

The facts still true move to the project's own conventions document, in their simplest form. This
file holds what the feature learned; the project file states what is true of the harness now.
