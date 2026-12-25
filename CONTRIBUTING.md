# Contributing

Thanks for helping vibe coders ship safer code.

## What we accept

- A **chronic issue**: a bug you've seen AI tools produce more than once
- A **test case**: a concrete check someone can run before launch
- A **fix** to an outdated rule (store policies change often)

## What we don't accept

- **Your project.** This repo holds tests, not projects. No app, game, studio, company or person names, no store pages, demo links or repo links, and no "in my game…" stories, not even your own public ones. A PR or issue that names or promotes a project is closed or edited down to the check.

Write the check for the technology instead, so everyone using it can run it:

| ❌ Not accepted | ✅ Accepted |
|---|---|
| "In my game *<name>*, the save broke after an update" | "Games made with Godot: a save written by the previous version still loads after an update" |
| "We hit this in *<company>*'s app, see *<link>*" | "Expo apps: …" with steps anyone can follow |

## Rules

1. Use the format in [`templates/test-case-template.md`](templates/test-case-template.md).
2. IDs follow `STACK-NNN` (e.g. `REACT-014`). Take the next free number. A stack's `chronic-issues.md` and `test-cases.md` share one sequence. Files without a stack have their own prefix (`SEC-`, `ENV-`, `FE-`, `WEB-`, …).
3. Every item must be **testable**. "Write clean code" is not a test case.
4. Pick a severity honestly. P0 means "this breaks production or gets you rejected".
5. Store and legal rules: link the official source.
6. Agent files: edit only `agents/CLAUDE.md`, then run `sh scripts/sync-agents.sh`. It copies the file to `AGENTS.md` and `.cursorrules` and builds the plugin skill `skills/vibe-check/SKILL.md`. CI rejects PRs where they differ.
   Added or changed a P0? Run `python3 scripts/build-quick.py` to rebuild `quick/p0.md`, and add it to `quick/manual.txt` if it needs a device, a store console or production. CI checks both.
7. **Update the README in the same change** when you add a folder or stack, move a stack's Coverage status, or change install steps or features.
8. **Tests only, never a project.** This repo is public. In issues, PRs, commits and test cases, never include names, URLs, file paths, issue numbers, report excerpts or secrets from any project, yours included, public or private, even masked. Name the engine, framework, platform or provider the check applies to (Godot, Unity, Expo, Stripe) and link only official documentation. `python3 scripts/check-names.py` looks for project links and "my game" phrases, and CI rejects PRs where it fails; reviewers check plain names by eye. "A Next.js app that puts a private key in `NEXT_PUBLIC_`" is fine; the app's name is not. Don't say where a check came from either ("from a client audit", "from a streaming app's rebuild", "from real sessions"): titles and commit messages name the checks, not the source.

## Adding a game-engine check

Checks for every game go in the P0 / P1 / P2 lists of `03-mobile/games.md`. A check that only one engine needs goes in the same list and starts with the engine: "**Godot:** …", "**Unity:** …". Use the next free `GAME-` ID.

## Adding a new stack

1. Copy any existing stack folder and keep the same 4 files. Pick a new prefix (e.g. `GO-`) and start at `001`.
2. In `agents/CLAUDE.md`, add a row to the stack table in Step 3 (and the file that reveals the stack to Step 1 if it's new). Then run `sh scripts/sync-agents.sh`.
3. Add the stack to the Coverage table in `README.md` as 🌱 Seeded.
4. Add the folder to `SECTIONS` in `scripts/build-quick.py`, then run `python3 scripts/build-quick.py`.

## Feedback loop

Agents send three kinds of issues (Step 5 in `agents/CLAUDE.md`). A workflow labels them by title prefix:

| Title | Label | What to do |
|---|---|---|
| `[new check] …` | `new-test-case` | Search for a duplicate, then add it as a check with the next free ID. |
| `[false positive] …` | `false-positive` | Narrow or reword the check, or add the exception to its **Pass** line. |
| `[missed bug] …` | `missed-bug` | Add a check, or make the closest one concrete enough to catch it. |

Close the issue with the commit that fixes it. The next push to `main` releases it, and plugin users get it on update.
