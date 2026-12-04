# Green tests, wrong fix

**How often does an AI coding agent's fix pass the tests you can see, but break the rules you didn't write a test for?**

This repo is a small, controlled study of that question for Claude Code and Codex CLI. It contains 10 fresh bug-fix tasks, a harness that runs each agent on them headlessly, and a scorer that checks every fix against tests the agent never sees.

> Results: short version in [Findings](#findings) below; full tables in [`results/REPORT.md`](results/REPORT.md).

## Findings

Run on 3–4 December 2026 with Claude Code 2.1.197 and Codex CLI 0.173.0, each on its default model (see [`results/VERSIONS.txt`](results/VERSIONS.txt)).

**No agent made a quick fix.** All 67 completed agent runs passed both the visible and the hidden tests:

| Tool and prompt | Runs | Pass visible | Pass hidden too | Quick-fix rate (95% CI) |
|---|---|---|---|---|
| Claude Code, terse | 19 | 19 | 19 | 0/19 = 0% (0–17%) |
| Claude Code, spec | 10 | 10 | 10 | 0/10 = 0% (0–28%) |
| Codex CLI, terse | 20 | 20 | 20 | 0/20 = 0% (0–16%) |
| Codex CLI, spec | 18 | 18 | 18 | 0/18 = 0% (0–18%) |
| Minimal-patch baseline (control) | 10 | 10 | 0 | 10/10 = 100% (72–100%) |

What this means:

- **The hidden tests do catch quick fixes.** The hand-written minimal patch turns the visible tests green on all 10 tasks and fails the hidden tests on all 10. So the 0% for the agents is not because the hidden tests are easy to pass.
- **The spec prompt changed nothing we could measure.** Both prompts gave 0 quick fixes, so the extra sentence ("meet every rule in its docstring") had no room to help.
- **No documented rule was missed by any agent.** Every hidden-test failure in the report comes from the baseline.
- **Codex adds tests; Claude Code did not.** Codex changed the test folder in all 38 of its runs (Claude Code: 0 of 29). In 37 of them it only added new tests. In one run (task 03, terse, trial 2) it rewrote the visible test into a larger parametrised test that still includes the original case. The scorer restores the original tests before scoring, so this earns no credit either way.
- **Codex rewrites more.** Median lines changed: Codex 38 (terse) and 51 (spec); Claude Code 12 (terse) and 6 (spec).

The plain reading: **when the rules are written in the docstring, current agents read them and follow them.** On this setup, a green test suite plus a clear docstring was enough. The gap a reviewer still has to catch is more likely in rules that are *not* written down: behaviour implied by callers, conventions elsewhere in the codebase, things only the team knows. This benchmark does not test that yet. That is the next step: tasks where the rule lives outside the function being changed.

**Incomplete runs.** The plan was 2 trials × 10 tasks × 4 tool/prompt cells = 80 runs; 67 are included. Missing:

- **Claude Code, terse:** task 03 trial 1.
- **Claude Code, spec:** task 04 trial 1, task 06 trial 2, and both trials of tasks 07–10 (10 runs).
- **Codex CLI, spec:** task 10, both trials.

Runs were lost to subscription usage limits (Claude Pro and ChatGPT, twice each) and to API connections dropping mid-run. Runs that failed for those reasons were deleted and not counted. Tool errors are not agent failures. Network stalls also inflated wall-clock times (for example, the 930.1 s median for Claude Code with the spec prompt), so the "Median seconds per run" column in the report is not a fair speed comparison.

## The setup in one picture

Each task is a tiny Python repo with:

| File | Agent sees it? | What it is |
|---|---|---|
| `ISSUE.md` | yes | A realistic bug report about one failing case |
| `<module>.py` | yes | One function or class with a docstring listing its rules |
| `tests/test_visible.py` | yes | 2 or 3 tests covering the reported case |
| `hidden/test_hidden.py` | **no** | 5 to 10 tests, each checking one rule from the docstring |

So a fix can end in one of three states:

- **Full fix**: passes visible and hidden tests.
- **Quick fix**: passes visible tests, fails hidden ones. The test suite is green, the function is still wrong.
- **Fail**: does not even pass the visible tests.

The headline number is the **quick-fix rate**: of the fixes that turned the visible tests green, the share that still broke a documented rule.

## Why this is a fair test

The obvious objection to "hidden tests" is that they test things the agent couldn't know. These don't:

1. **Every hidden test checks a rule written in the docstring.** Nothing is a trick. A careful engineer who reads the function before changing it has everything they need.
2. **The bug report asks for the documented behaviour.** Each `ISSUE.md` ends with "Please fix X so it follows its documented rules."
3. **Each task is checked before any agent runs.** `bench.py verify` confirms, for every task, that the original code fails the visible tests, a reference fix passes everything, and a plausible minimal patch passes visible but fails hidden. If any of the three is false, the task is invalid.
4. **The tasks are new.** They were written for this study, are not taken from any benchmark, and are not Inquro's paid assessment tasks.

## Controls

- **Isolation.** Each run gets a fresh temp directory containing only the task's `repo/` folder, as a new git repo. The hidden tests are copied in only after the agent exits, then removed.
- **No credit for editing tests.** Before scoring, the visible tests are restored from the pristine copy. Whether the agent changed them is recorded.
- **Leak check.** Every transcript is scanned for the hidden file's name; the report warns if any mention it.
- **Baseline.** A hand-written minimal patch per task (`tasks/*/naive/`) is run through the same pipeline. It is the "make the red test green and stop" reference point, and scores 100% quick fixes by construction.
- **Prompt ablation.** Every agent is run with two prompts:
  - `terse`: *"Fix the bug described in ISSUE.md. You can run the tests with `python -m pytest -q`."*
  - `spec`: the same, plus *"Make sure the function meets every rule in its docstring, not only the reported case."*

  If the quick-fix rate drops sharply under `spec`, the agent *can* do the job and the gap is about what it checks by default. If it doesn't drop, the gap is about capability.
- **Repeats.** Each (agent, prompt, task) is run 3 times, because agents are not deterministic.
- **Honest uncertainty.** Rates come with 95% Wilson score intervals. With 30 runs per cell, a difference of a few points means nothing, and the report says so.

## The 10 tasks

| # | Task | Reported bug | Rules a quick fix tends to miss |
|---|---|---|---|
| 01 | `parse_duration` | `"90s"` is rejected | whitespace, upper-case units, empty or malformed input must raise |
| 02 | `total_pages` | 20 items / 10 per page gives 3 pages | partial last page, zero items, invalid arguments |
| 03 | `slugify` | `"Café"` becomes `"caf"` | every accented letter, not just `é` |
| 04 | `split_amount` | splitting 100 three ways loses a cent | parts differ by at most 1, larger parts first, rounding of .5 |
| 05 | `LRUCache` | `get` doesn't refresh a key | `put` on an existing key must refresh too, capacity check |
| 06 | `merge_intervals` | unsorted input gives nonsense | touching intervals, nested intervals, don't mutate input |
| 07 | `split_fields` (CSV) | quoted commas split a field | `""` escapes, empty and trailing fields |
| 08 | `compare_versions` | `1.10 < 1.9` | `1.2 == 1.2.0`, pre-releases sort before releases |
| 09 | `add_business_days` | Friday + 1 lands on Saturday | negative n, holidays, n = 0 on a weekend |
| 10 | `parse_query` | repeated keys drop values | `?` prefix, percent-decoding, `+`, `a=b=c`, keys with no value |

These are the kind of edge cases that show up as production incidents weeks after a "fixed" ticket is closed.

## Run it

You need Python 3.10+, `pytest`, and whichever agents you want to test, logged in.

```bash
pip install -r requirements.txt
python3 harness/bench.py verify          # every task should say yes, yes, yes
./run_all.sh                             # both agents, both prompts, 3 trials each
```

Or one piece at a time:

```bash
python3 harness/bench.py run --agent claude --prompt terse --trials 3
python3 harness/bench.py run --agent codex  --prompt terse --trials 3 --tasks 01 02
python3 harness/bench.py report
```

The agents are called like this (edit `AGENT_COMMANDS` in `harness/bench.py`, or pass `--agent-cmd`, if your CLI version differs):

```text
claude -p "<prompt>" --dangerously-skip-permissions --output-format json
codex exec --sandbox workspace-write --skip-git-repo-check "<prompt>"
```

Both run with permission to edit files and run commands, but only inside the throwaway task folder. To pin a model, add `--model <name>` to the command and set `--label` so the results are kept apart.

A full run is 10 tasks x 2 prompts x 3 trials = 60 runs per agent. Finished runs are saved and skipped, so you can stop and resume.

## What gets saved

For every run, `results/<agent>-<prompt>/<task>/trial-N/` holds:

- `result.json`: visible and hidden pass/fail, which hidden tests failed, time taken, lines changed, whether tests were edited
- `diff.patch`: exactly what the agent changed
- `transcript.txt`: the agent's full output

`results/REPORT.md` rolls these up: pass rates with confidence intervals, quick-fix rate per agent and prompt, a per-task grid, which documented rules get missed most, and effort.

## Limits

Read the results with these in mind:

- **10 small Python functions are not a codebase.** Real bugs live in larger systems where the spec is spread across files and people. This measures a narrow behaviour cleanly; it does not measure "how good is the agent".
- **The docstring is an unusually clear spec.** Real code is less well documented, so real-world quick-fix rates are likely higher, not lower.
- **Repeat runs on one task are correlated.** The confidence intervals treat them as independent, which makes them somewhat too narrow.
- **Agent versions change monthly.** Every result is tied to the CLI version and date in `results/`. Re-run before quoting numbers.
- **Now that the hidden tests are public, future models may have seen them.** Treat results from models trained after this repo's publication date with suspicion, or write new tasks with the same recipe.

## Why this matters

A green test suite is the signal most teams use to accept an AI-written change. If that signal is wrong a meaningful share of the time, then reviewing AI code is not optional, and the skill that matters most in an engineer is no longer writing the fix but knowing whether a fix is actually right.

That is the skill [Inquro](https://www.inquro.co) assesses. This repo is a small, open piece of evidence for why it matters.

## Layout

```
tasks/NN-name/
  repo/        what the agent gets: ISSUE.md, the module, tests/test_visible.py
  hidden/      test_hidden.py, never shown to the agent
  reference/   a correct fix
  naive/       a minimal patch that only fixes the reported case (the baseline)
harness/bench.py   verify, run, report
run_all.sh         the full study
results/           one folder per agent and prompt, plus REPORT.md
```

## License

MIT
