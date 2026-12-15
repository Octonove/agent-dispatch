---
name: agent-dispatch
description: "Use before delegating to subagents, splitting parallel work or starting a review loop. Decide whether to delegate, assign write scopes, choose model and effort where supported, and set a stop condition. Can plan without launching."
license: MIT
metadata:
  version: "1.0.0"
---

# Agent Dispatch

Decide the smallest useful split before launching. Follow the user's limits and the client's
permissions. This skill grants no authority, changes no settings and never changes the session model.

## 1. Should anything leave the session?

- **Plan only** if asked for advice, a simulation or a proposed split. Give the proposed count,
  write scopes, target tiers, checks and cap. Label the plan and stop. Launch nothing and make no changes.
- **Stay inline** if delegation is forbidden, unavailable or requires authorization you lack.
  Say why. If the user requires an agent and you cannot use one, report the blocker.
- **Start at zero** otherwise. First try a direct check such as `git diff`, a log filter or
  a targeted test. A long file alone, a second vote on verified evidence or a sequence of
  dependent steps rarely justifies even one agent.

Unless explicitly requested, delegate only when independent work can overlap enough to repay
briefing and review, or the evidence still exceeds context after filtering and a worker can
return a verifiable subset. Keep decisions that unblock the rest inline. Honor an explicit
request for a particular split within the available limits.

## 2. Give each result one owner

Name the deliverable, inputs, allowed writes and check for each worker **including yourself**.
Combine duplicate assignments. If delegation is justified, start with one helper. Add another only for a distinct result
that can proceed now. Respect concurrency and budget limits.

Read-only is the default. Before edits, inspect existing changes and reserve exact paths.
Include indirect writes from generators, formatters, shared snapshots and lockfiles. If two
tasks write the same resource or one needs the other's unfinished output, serialize them or
collect read-only proposals and have one owner apply them. Never overwrite unrelated edits.
On unexpected changes, stop the affected work, explain the conflict and resolve ownership
before resuming. Do not retry while the original writer may still be active.

## 3. Choose by the evidence that would catch a bad answer

| Work | Check before handing it off | Target model · effort |
|---|---|---|
| Mechanical | A direct comparison catches errors, e.g. keys and placeholders in fixed glossary substitutions | small · low |
| Bounded analysis | A reviewer can check a defined spec, e.g. trace a call path or draft regression tests | mid · medium |
| Judgment | Someone must define correctness, weigh tradeoffs, synthesize or approve delivery | session · inline |

A passing suite alone cannot prove a new test works. Require a known bad input or implementation
that the test would reject and a valid one it accepts. If the expected behavior is ambiguous,
settle it inline first. If you cannot check meaning, keep that judgment inline too.

## 4. Check what the client can actually do

Use only available agents and supported settings within the session's ceiling. Choose the lower
tier only when you can catch a wrong result. Prefer an existing role that fits. If model or effort
is fixed or unknown, disclose it and reconsider whether delegation still pays. A requested tier
is a target until confirmed. Never assume inheritance, an empty context or a shared filesystem.

## 5. Bound the work

Give each agent a self-contained brief with 6 parts, even if it can see the conversation.

1. Goal and one deliverable.
2. Minimum context, stable input paths and decisions already made.
3. Allowed writes, forbidden operations and stop conditions. Pass on the user's restrictions.
   Forbid further delegation, publishing and external actions unless specifically authorized.
4. Review focus and a concrete failure case.
5. Return a verdict, paths or proposed patch, checks run with results, blockers and at most
   5 key findings. Flag additional unresolved issues. Never send secrets.
6. Definition of done and the round limit.

Before any loop, state success and maximum rounds. A user-requested watch may instead have a
stop condition. For doubtful output, allow at most 1 retry of the same approach within the
original cap, one tier up if available and authorized. Otherwise resolve inline within the
cap. A missing permission or scope conflict needs resolution, never a stronger model.

## 6. Announce the split first

State the count, owners, model limits, inline work, success check and cap in one line.
For an inline task without a loop, give a short reason.

```
Dispatch: 0 agents · inline · the failing test isolates the bug
Dispatch: 1 mid (tests only) · inline: implementation and review · pass on fix, fail on regression · cap: 1 fix round
```

## 7. Verify and report

Account for every assignment, including timeouts and partial results. Inspect the actual changes
against the starting state and allowed paths. Integrate accepted results once, run the relevant
combined checks and confirm they ran the intended cases. Keep final review and synthesis inline.
At the cap, mark each finding fixed, deferred or rejected with a reason. Never declare success
with an unmet requirement.

Report actual launches separately from the plan, including retries. Give measured usage with
units and scope, by tier only when available. With no figure say **not measured**. Never invent
savings or attribute a session total to individual agents.

[Worked decisions](https://github.com/Octonove/agent-dispatch/blob/main/examples/decisions.md)
