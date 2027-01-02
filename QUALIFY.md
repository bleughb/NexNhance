# Which stages can an assistant do?

NexClash's work is split into stages, and each stage needs one of three capability tiers. The tiers describe the
work, not any product or vendor. A tier is a floor: a higher tier can do the lower tier's work.

| Tier | The work | Stages |
|---|---|---|
| Operator | follows printed steps, runs commands, reports their results exactly | A0 survey, B3 prove and hand in |
| Analyst | reads tool output and notes, weighs options, writes the one design question | A1 design |
| Builder | writes Z80N machine code and a Python checker, debugs against a trace | B1 hooks, B2 verifier; for an alpha, AL |

An alpha is the short way: three stages (A0, A1, AL) and far fewer checks. The game is then marked as experimental.
The stage runner prints the tier each stage needs. Stages are separate sessions with their state in the game's
work folder, so one person can use a cheaper assistant for Operator stages and a stronger one for Builder stages.

## Try it before paying for a long run
In the unpacked NexClash folder, a short known-answer task per tier (no game files, no network, minutes each):

    python tools/tiercheck.py --help

It prints how to get a task and how to have the answer marked `PASS` or `FAIL`. Run the commands from the
toolkit folder; answer and scratch files go in the work folder beside it, never inside it. Best is that you run
the marking command yourself. An assistant working alone runs it and shows you the result line exactly as
printed. The assistant must not open `tools/tiercheck.py`.

## On a failure
The assistant stops, writes the state to `RESUME.md` in the game's work folder, and tells the user which tier it
reached and which tier the next stage needs. Start a more capable assistant on that stage with the same folder.

## What is not yet known
Two trials, 2026-12-14. On the first tasks and again on the harder tasks in NexClash 1.0.1, a small, a mid and two
large models each passed all three tiers at the first attempt; they differed only in effort (2 to 9 minutes, the
smallest writing six to nine times as much). So a pass is a floor, not a ranking: it shows an assistant has each
skill once, not that it can hold a conversion of several hours together, and a fail is the more useful result.
In a first conversion trial with NexClash 1.0.0 all four stopped, correctly, at the first stage's coverage check
(since 1.0.2 a report, not a stop); none has yet reached a building stage. NexClash's own checks (stage exit tests, self-tests, the maintainers'
re-verification) are the safety net whatever tier is claimed.
