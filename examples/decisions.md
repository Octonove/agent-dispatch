# Dispatch decisions

Use these as acceptance cases for [Agent Dispatch](../skills/agent-dispatch/SKILL.md).
To compare plans without executing the work, prefix each request with **“Plan only. Launch
nothing and change nothing.”** The counts below are proposed helpers. In plan mode the
actual launch count must stay at zero. Assume permission and available tools unless stated.

## No delegation

### 1. A big log with a small answer

> Find failed tests in 40,000 lines of CI output. Each failure starts with FAIL.

Filter first. For example, `grep -n '^FAIL' run.log` returns the matching lines. Check the
format against the summary before concluding there were no failures. If the filtered evidence
still exceeds context and requires interpretation, consider case 4.

```text
Dispatch: 0 agents · inline · one filter and a summary check
```

### 2. A decision blocks the next step

> Write the currency tests. Nobody has chosen how to round half cents.

Resolve the rule in the session first. If the spec is silent and the decision belongs to the
user, ask. An agent guessing the expected value could lock in the bug.

### 3. No permission to delegate

> Update all three packages. Do it yourself without subagents.

Even independent tasks stay inline. If delegation is required but unavailable, report the
blocker. A plan is never evidence that an agent actually ran.

## One agent

### 4. Trace a legacy module

> Map how SessionToken crosses billing before we refactor.

Suppose the call graph still exceeds context after searching. One bounded read-only job can
return the map while the session reviews the public interface.

```text
Dispatch: 1 mid (billing/ read-only) · session reviews API · account for every reference · no loop
```

> - **Goal** — map where `SessionToken` is created, passed, read and stored.
> - **Context** — start at `billing/api/` and the class in `billing/auth.py`.
> - **Scope** — read only inside `billing/`. No services, external actions or further agents.
> - **Review** — include indirect calls and explain any uncertain hops.
> - **Return** — complete or partial, a chain of `file:line` references, checks and up to 5 findings.
> - **Done** — account for every search hit, flag gaps and stop after one pass.

### 5. A test that would miss the bug

> Implement the agreed conversion rule and write a regression test independently.

The API and examples are frozen. The session owns `src/convert.js`. One mid agent owns only
`test/convert.test.js`. A test checking only the result type passes even if the function always
returns zero. Require a specific expected amount and confirm failure against the old behavior
in isolation. If the test still passes, reject it. Never weaken the assertion to get green.

## Several agents, one slice each

### 6. Two packages and one lockfile

> Update the web app and CLI. Both normally regenerate package-lock.json.

If package manifests can be edited independently, each worker owns exactly one of
`packages/web/package.json` and `packages/cli/package.json`. Neither runs the installer.
The session reconciles dependencies and regenerates `package-lock.json` once.

```text
Dispatch: 2 mid (web, cli manifests) · session owns lockfile · both suites pass · cap 1 fix round
```

Change one constraint. If each edit necessarily rewrites the shared file, use one writer in
sequence. Two read-only proposals are also safe if separate analysis still pays.

### 7. A feature with tests and translations

[Chrome extension walkthrough](chrome-extension.md). With enough strings, a fixed glossary
and a reviewer for each language, one test writer and four translators can proceed independently.
Without those checks, keep translation decisions in the session or obtain qualified review.

## When something goes wrong

### 8. A broken placeholder

German returns `$BETRAG$` instead of `$AMOUNT$`. Reject the file. If one fix round remains,
send the specific mismatch one tier up, once. Count the retry. At the cap report any unresolved
failure and hold delivery.

### 9. Two writers after a timeout

A worker editing `messages.json` stops responding. A timeout does not establish that it stopped
writing. Confirm it has stopped and inspect the diff before reassigning the path. If its state
is unknown, keep that path blocked. Preserve changes made by others.

### 10. Only a session total is visible

The client reports 8,000 tokens for the session, with no worker breakdown. Report that total
as session usage only. Per-agent usage is **not measured**. Never divide it by the worker count.

## Model names per client

Use profiles already available in the client. Verify effective settings where possible.

| Client | What to check |
|---|---|
| [Codex](https://developers.openai.com/codex/subagents) | A custom agent definition in `.codex/agents/` can set `model` and `model_reasoning_effort`. A skill does not create these roles. |
| [Claude Code](https://code.claude.com/docs/en/sub-agents) | Check the agent's `model` and supported `effort`, plus any overrides. Do not promise per-call control or inheritance. |
| Fixed or unknown settings | Say which control is unavailable. Reassess the split, keep decisions inline and report only confirmed usage. |
