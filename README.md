# Agent Dispatch

[![MIT](https://img.shields.io/github/license/Octonove/agent-dispatch)](LICENSE)
[![checks](https://github.com/Octonove/agent-dispatch/actions/workflows/checks.yml/badge.svg)](https://github.com/Octonove/agent-dispatch/actions/workflows/checks.yml)
[Español](README.es.md) · [Install](#install) · [Read the skill](skills/agent-dispatch/SKILL.md) · [Examples](examples/decisions.md) · [Try the examples on Invokard](https://invokard.com/tools/agent-dispatch)

**Should you launch any subagents at all?** Agent Dispatch is a free skill for Codex and
Claude Code. It starts at zero, checks which tasks can run together and gives each writer
a clear boundary. You see the split before launch and the evidence after.

> **Try it in plan mode**
> “Plan only. Update the web app and CLI in parallel. Both share one lockfile.
> Who can edit what? Launch nothing.”

```text
Plan · 2 helpers (one manifest each) · session owns the lockfile and runs both suites
Success · both suites pass with one consistent lockfile · cap 1 fix round · launched 0
```

If the package edits themselves regenerate the lockfile, schedule them in sequence.
[See how one changed constraint changes the plan](examples/decisions.md).

## Install

Choose one method per client. The English skill is `agent-dispatch` and the
[Spanish edition](es/skills/agent-dispatch-es/SKILL.md) is `agent-dispatch-es`.
Both can coexist. For predictable selection, call the one you want explicitly.

### Codex

In a Codex conversation, ask the [skill installer](https://developers.openai.com/codex/skills/)
for just the English folder.

```text
$skill-installer install https://github.com/Octonove/agent-dispatch/tree/main/skills/agent-dispatch
```

Start a fresh session if needed. Try `$agent-dispatch Plan only. Should I delegate a test rerun?`
Expect zero launches and a direct test command as the next step.

Prefer the [Codex CLI marketplace](https://developers.openai.com/codex/cli/reference/)?
Run these in a shell with plugin support. Use the qualified name shown by the skill picker for the plugin.

```sh
codex plugin marketplace add Octonove/agent-dispatch
codex plugin add agent-dispatch@agent-dispatch
codex plugin list --marketplace agent-dispatch
```

### Claude Code

Run these inside [Claude Code](https://code.claude.com/docs/en/discover-plugins).

```text
/plugin marketplace add Octonove/agent-dispatch
/plugin install agent-dispatch@agent-dispatch
```

Check `/skills` in a fresh session. Try `/agent-dispatch:agent-dispatch Plan only. Should I delegate a test rerun?`
The [standalone skill](https://code.claude.com/docs/en/skills) below uses `/agent-dispatch`.

### One file, no marketplace

Save [the English SKILL.md](https://raw.githubusercontent.com/Octonove/agent-dispatch/main/SKILL.md)
at **one** of these destinations. Create the parent folder first. Review any existing file before replacing it.

| Client | This repository | All your projects |
|---|---|---|
| Codex | `.agents/skills/agent-dispatch/SKILL.md` | `~/.agents/skills/agent-dispatch/SKILL.md` |
| Claude Code | `.claude/skills/agent-dispatch/SKILL.md` | `~/.claude/skills/agent-dispatch/SKILL.md` |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/agent-dispatch/SKILL.md` | `~/.cursor/skills/agent-dispatch/SKILL.md` |

For other [Agent Skills](https://agentskills.io/specification) clients, copy the
[skill folder](skills/agent-dispatch) into the client's skills directory. Without skill support,
paste the instructions below the frontmatter into the project instructions.

**Upgrading Spanish?** Earlier standalone copies used `agent-dispatch` too. Check the language
before moving your Spanish copy to `agent-dispatch-es` and updating the file. The Spanish plugin
ID is unchanged. Its command is now `/agent-dispatch-es:agent-dispatch-es`.

## How the decision works

| If the task is… | Example | Suggested model and effort |
|---|---|---|
| Directly checkable by a command | Filter 40,000 log lines for failed tests | Inline |
| Mechanical with a reliable check | Apply a fixed glossary and preserve placeholders | Small · low |
| Bounded by an agreed spec | Write a test that catches the original bug | Mid · medium |
| A judgment call | Decide the rounding rule or approve the result | Session · inline |

Model and effort depend on the [client and available roles](examples/decisions.md#model-names-per-client).
The skill is a set of instructions. It cannot grant permissions, lock files, enable subagents
or guarantee automatic activation. Ask for a plan to preview a split without executing it.
At completion, expect actual launches including retries, verification results and reported usage
or **“not measured”**. A token count alone cannot show savings.

## Worked example — a Chrome extension

![Illustrative dispatch plan for tests and translations](https://raw.githubusercontent.com/Octonove/agent-dispatch/main/docs/demo.gif)

Once the conversion rules and English strings are stable, one agent can draft tests and four
can each fill a separate locale. The session owns the implementation, checks a known regression
and reviews the translations. For a handful of labels, doing it all inline may be quicker.

[Read the briefs and acceptance checks](examples/chrome-extension.md) · [See the illustrated split](docs/example-chrome-extension.png)

## Contributing

Run `python scripts/check.py` with Python 3.9+ and PyYAML. Edit both languages together.
Keep the single-file downloads `SKILL.md` and `es/SKILL.md` identical to their packaged copies.
CI also runs `claude plugin validate .` and `claude plugin validate es`. The
[decision cases](examples/decisions.md) are manual acceptance examples. Static checks do not run agents.

## Related

- [Invokard](https://invokard.com/invokard) — The Orchestrator includes a delegation rule alongside specialist selection.
- [CRBRO](https://github.com/Octonove/crbro-memory) — local memory for comparing results across sessions.

## Support Agent Dispatch

<!-- invokard-coffee -->
**&#9749; If this saves you time, buy me a coffee.** [![Buy me a coffee with PayPal](https://img.shields.io/badge/PayPal-Buy%20me%20a%20coffee-00457C?logo=paypal&logoColor=white)](https://www.paypal.com/donate/?business=stradoxx%40gmail.com&no_recurring=0&currency_code=EUR&item_name=Support%20agent%20dispatch)

Or in USDC. Send **USDC only** and **only on the network shown**; on any other network it is lost with no way to recover it.

| Network | USDC address |
|---|---|
| **Solana** | `5n6Gfosk7SdwbvdtE9xiLWpcGPBBBGDZYRfAkWyCk86g` |
| **Ethereum** (ERC-20) | `0xe176866f9d7fdb498e0d4a983d3e34d84dcd6bfc` |

## License

[MIT](LICENSE) · Built by [Octonove](https://github.com/Octonove).
