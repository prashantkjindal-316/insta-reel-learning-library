# Build workflow

From the "Vibe Coding Blueprint" PDF and the Fable 5.2 builds letter.

## Context before code

For anything bigger than a single page or script, write the smallest useful set of these
in `docs/`, with every placeholder replaced by a decision or an open question.

| File | Must answer |
|---|---|
| PRD.md | Problem, users, user stories, features with acceptance criteria and edge cases, non-goals, MVP, success metrics, assumptions, open questions |
| DESIGN_SYSTEM.md | Direction and mood, colour tokens, type scale, spacing scale (4 px base), radius, shadows, button and input states, loading/empty/error/success states, breakpoints, accessibility |
| ARCHITECTURE.md | Pattern and why, stack, components, data flow, folder structure, dependency rules, decisions with alternatives, behaviour when database, API, third party or auth fails |
| DATABASE.md | Tables, relations, constraints, indexes with reasons, sensitive fields, migration rules, seed data |
| SECURITY.md | Auth, roles enforced server-side, secrets, input validation, rate limits, logging without secrets, upload rules |
| CODE_STYLE.md | Naming, structure, error handling, formatter, linter, type checking |
| TESTING.md | Critical user flows with expected results, test types, exact commands |
| AGENTS.md | Read the docs first, reuse existing code, no invented requirements, no unrelated changes, ask on conflicts. A root file points to `docs/` |

Add UX_FLOWS.md (each journey with success, failure, loading, empty) and API.md
(auth, errors, status codes, ownership checks, behaviour on retries) for larger apps.

## Per feature

One coherent feature at a time, with file references and acceptance criteria. Plan:
relevant docs, relevant code, affected files, data or API changes, tests. Review
migrations and destructive steps before running them.

## Done means

Requirements met, tests, lint, type check and build run, critical flow tried by hand,
changed files reviewed, docs updated, unrun checks written down.

## Verify loop

- Define what the finished thing is and how it will be checked before starting.
- Films: render test frames. Games: play the level. Interfaces: look in a browser.
- When quality matters, have a separate reviewer check; self-review runs lenient.
- Large one-shot builds can run for hours and cost real money. Scope a prototype first.

## Bug fix

Observed, expected, reproduction steps, root cause, focused fix, reproduce again,
check neighbouring behaviour.
