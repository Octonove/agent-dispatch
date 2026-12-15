# A Chrome extension in five independent pieces

> Highlight prices and convert them to euros. Add a currency picker, conversion tests and
> translations from English into Spanish, French, German and Italian.

This is an illustrative plan. Assume a large catalog of fixed phrases, an approved glossary,
available model tiers and permission to delegate. For ten labels, the session could finish
before the helpers even got their briefs.

![Illustrated split](../docs/example-chrome-extension.png)

## First, freeze the inputs

The session chooses the interface, implements the extension and prepares the English catalog.
For this example, the spec defines a numeric amount, an explicit rate in euros per source unit
and a result rounded to cents. Our fixture uses 0.80 EUR per USD. Unknown currencies throw.
All helpers read stable inputs. The session checks for existing edits before assigning paths.

## Declare the split

```text
Dispatch: 1 mid (conversion tests) + 4 small (one locale each) · session owns code and review · regression caught, catalogs match · cap 1 fix round
```

| Owner | Only allowed output | Target effort |
|---|---|---|
| Test writer | `test/convert.test.js` | medium |
| Spanish | `_locales/es/messages.json` | low |
| French | `_locales/fr/messages.json` | low |
| German | `_locales/de/messages.json` | low |
| Italian | `_locales/it/messages.json` | low |

## Brief for each translator

Substitute the assigned language and path. Send these shared limits with **every** brief,
including the test writer's. No dependency changes, global formatting, further delegation,
publication or external calls. Stop on competing edits. One pass, then return to the session.

> - **Goal** — produce the French catalog.
> - **Inputs** — `_locales/en/messages.json` and the approved French glossary supplied with this brief.
> - **Writes** — only `_locales/fr/messages.json`. Edit message values alone.
> - **Review** — preserve keys and placeholder counts. Never translate `$AMOUNT$`.
> - **Return** — done or blocked, path, checks and up to 5 uncertain entries.
> - **Done** — valid JSON, matching structure and glossary. Flag missing translations.

## Brief for the test writer

> - **Goal** — test `convert(amount, from, to, rates)` exported by `src/convert.js`.
> - **Inputs** — rates give euros per unit. For `{USD: 0.80, EUR: 1}`, USD 10 yields EUR 8.
> - **Writes** — only `test/convert.test.js`. Leave source and test configuration untouched.
> - **Review** — cover zero, rounding (USD 1.23 gives EUR 0.98) and an unknown currency throwing.
> - **Return** — verdict, path, checks run, cases and up to 5 failures with line numbers.
> - **Done** — the test runner discovers the file and assertions check exact results. Report failures.

## Acceptance checks in the session

1. Compare each diff to its assigned path. Reject extra writes and resolve conflicts before integrating.
2. Run the new test against an isolated faulty conversion that returns the original amount.
   The USD 10 case must fail with 10 instead of 8. Confirm it passes on the real implementation.
3. Parse every catalog. Compare keys and placeholder counts per message. Review the wording too.
4. Check manifest permissions against actual calls, run `npm run lint` and `npm test` and verify
   the intended tests ran. If a placeholder broke, allow one targeted retry a tier up inside the cap.

## Close the run

For a hypothetical run with five successful jobs and no usage data, the report could read

```text
5 launched · 0 retries · regression caught · 4 catalogs checked · lint and tests passed · usage not measured
```

If any check is missing, name it and keep the result pending. [More failure cases](decisions.md).
