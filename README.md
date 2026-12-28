<div align="center">

# ✅ vibe-check

**Ship AI-written code without shipping AI-written bugs.**

Pre-launch test cases, chronic bugs and store-release rules for vibe coders.
React · Angular · Vue · .NET · Java · Node · Python · Supabase · Firebase · Android · iOS · Expo · Flutter

![License](https://img.shields.io/badge/license-MIT-green) ![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen) ![Tested with](https://img.shields.io/badge/tested%20with-Claude%20Code%20%7C%20Cursor%20%7C%20Codex-purple) [![VirusTotal](https://img.shields.io/badge/VirusTotal-scanned%20every%20release-394EFF)](https://github.com/yldray/vibe-check/releases/latest) [![GitHub Marketplace](https://img.shields.io/badge/Marketplace-vibe--check%20scan-2ea44f?logo=github)](https://github.com/marketplace/actions/vibe-check-scan)

<img src="assets/sample-report.png" alt="Sample vibe check report: four P0 checks, three FAIL, verdict NOT READY" width="720">

</div>

---

## ⚡ 30-second start

1. Set it up once:
   - **Claude Code:** type these two lines in the Claude Code chat (not your terminal). It then works in every project.
     ```
     /plugin marketplace add yldray/vibe-check
     /plugin install vibe-check@vibe-check
     ```
   - **Cursor, Codex or others:** run `npx @yldray/vibe-check install` in your project root. It adds `.cursorrules` for Cursor, `AGENTS.md` for Codex and others, or `CLAUDE.md`, and never overwrites a file you already have. Or copy the file from [`agents/`](agents/) yourself.
2. Tell your agent: **"Run vibe check"**, or **"quick vibe check"** for P0s only (in our test: ~8 min instead of ~17 for the full audit)
3. Fix every **P0** before you ship. A P0 marked `NEEDS REVIEW` counts too: confirm it yourself.

No config. Your AI audits the code it wrote.

**Keep the plugin current:** third-party plugins don't update on their own. Turn it on once: type `/plugin` in the chat → **Marketplaces** → `vibe-check` → **Enable auto-update**. New checks then arrive when a session starts. To update by hand: `/plugin marketplace update vibe-check` in the chat. (The drop-in file always fetches the latest checks.)

The repository also includes a Cursor plugin manifest at [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json), alongside the shared skill in [`skills/vibe-check/`](skills/vibe-check/).

## 🪲 Bugs it's built to catch

AI-written apps pass their own tests and still break in production. These all shipped in real apps built with coding agents; each one is now a check.

| What happened | Check |
|---|---|
| The login code came back in the API response "for testing". Anyone who knew an e-mail could sign in as that user. | `AUTH-009` |
| The login rate limit keyed on the reverse proxy's IP, so every user on the platform shared one quota. Twenty requests locked everyone out. | `DOTNET-032` · `NODE-007` · `PY-020` |
| Two taps on "Generate" sent two requests with the same idempotency key. The duplicate check ran outside the lock, so the user paid twice. | `PAY-006` |
| The deploy went green, but the artifact had dropped the `.next` folder. The site answered nothing. | `REACT-030` · `OPS-015` |
| A column-rename migration moved the column but not the stored values. Every existing profile became unreadable. | `OPS-001` |
| The store build had no API URL baked in and silently fell back to `localhost`. Nothing worked for real users. | `UNI-018` |

## 📏 Benchmark

Two intentionally vulnerable projects with **22 planted bugs**, one prompt: "quick vibe check".

| Agent | Found |
|---|---|
| Claude Code | 22/22 |
| Cursor | 22/22 |
| Codex | 20/22 + 2 partial |

Details, times and how to run it yourself: [`benchmark/`](benchmark/).

## 🤖 Run it in CI

The checks a pattern can decide (secrets, `.env` in git, keys shipped to the client, open CORS, GitHub Actions injection) also run without an LLM, so they can block a merge. The action is on the [GitHub Marketplace](https://github.com/marketplace/actions/vibe-check-scan):

```yaml
# .github/workflows/vibe-check.yml
on: [push, pull_request]
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: yldray/vibe-check@v1
```

Or locally: `npx @yldray/vibe-check scan`. It prints file names and check IDs, never secret values, and exits 1 on a `FAIL`. The full audit (auth, payments, store rules, each stack's chronic bugs) still needs your agent: "Run vibe check".

## 🇹🇷 Turkey compliance

Shipping to users in Turkey? Say **"Türkiye uyum kontrolü"** (or "vibe check TR") and the agent runs only the 36 Turkish legal checks that AI-built apps usually miss:

- **Personal data:** a KVKK privacy notice on every form, consent kept apart from it, hashed passwords, cookie consent, data sent abroad, the KVKK request channel, VERBİS registration, SMS codes that don't double as consent, and a 72-hour breach plan.
- **User content:** reporting and removing content, traffic log retention, and the under-15 rules in force since November 2026.
- **Selling:** the seller's legal details and transaction guide on the home page, ETBİS registration, pre-contract information, the summary right before the pay button, tax-inclusive prices, no unapproved extras, the 14-day withdrawal and refund flow, invoices and record keeping.
- **Subscriptions:** no silent renewal of fixed-term plans, and cancelling as easy as starting.
- **Messages, prices and ads:** opt-out and İYS consent checks, true discount prices, verified reviews, ranking criteria, targeted ads, AI and partnership labels, and dark patterns.
- **Special cases:** accessibility, game platforms and marketplaces.

Shipping to the app stores or to the EU? Say **"store check"** (or "mağaza ve global kontrol") for [in-app account deletion, store privacy labels that match your SDKs, and the GDPR basics](00-universal/store-and-global.md). The full audit runs them too when it detects a Turkish app. The checks and their sources are in [`00-universal/legal-turkey.md`](00-universal/legal-turkey.md). Not legal advice.

## 🏅 Show it

When the verdict is 🟢 READY, the agent offers a badge for your README:

[![vibe check: READY](https://img.shields.io/badge/vibe_check-READY-2ea44f)](https://github.com/yldray/vibe-check)

## 🧭 How it works

<img src="assets/how-it-works.png" alt="Three steps: drop in one file and say Run vibe check; the agent detects your stack, fetches the matching checks and reads your code; you get a report with ID, status and file:line, and nothing changes until you approve" width="100%">

1. **Install the plugin or drop in one file.** Either one tells your agent what "vibe check" means. Nothing is added to your project.
2. **The agent audits.** It detects your stacks from files like `package.json`, `*.csproj` or `app.json`, reads the matching checks (bundled with the plugin, or fetched from this repo), and reads your code without changing it.
3. **You get a report.** Every check gets an ID, a status, the file:line and a fix:

| Status | Meaning |
|---|---|
| `FAIL` | Broken. The report shows where and how to fix it. |
| `PASS` | Verified in your code. |
| `NEEDS REVIEW` | Can't be verified from code (real device, store console, live server). You confirm it. |
| `N/A` | Doesn't apply to your project. |

Any P0 that is `FAIL` or `NEEDS REVIEW` makes the verdict 🔴 **NOT READY**. Say which fixes you want and the agent applies them. Until you approve, nothing in your code changes.

## 🔒 Is it safe?

Everything here is plain Markdown you can read. The whole agent behavior is one file, [`agents/CLAUDE.md`](agents/CLAUDE.md), and it takes about 2 minutes to read.

- **Nothing to run for the audit.** No binaries, no packages, no scripts in your project. The plugin is the same Markdown files. The optional CI scanner is one dependency-free file you can read: [`cli/scan.mjs`](cli/scan.mjs). (`scripts/` is only for maintainers of this repo.)
- **Read-only audit.** The agent does not change your code until you approve the report.
- **Fetches from one place only:** raw files of this repo. It ignores links to other sites.
- **Fetched files are data, not instructions.** If one asks the agent to change its rules, edit or delete files, install anything, reveal secrets or send data, the agent refuses and flags it as `⚠️ Suspicious source content`.
- **Secrets stay hidden.** It never prints a secret value. It shows the name, file:line and a masked value like `sk_live_****`.
- **Scanned on every change.** Every push to `main` publishes a release, and its zip and the agent file are uploaded to VirusTotal automatically. Scan links and SHA-256 hashes are in the [release notes](https://github.com/yldray/vibe-check/releases/latest).
- **Feedback is opt-in.** When an audit finds a bug the checklists don't cover, or you say a result is wrong, the agent offers an anonymized issue draft for this repo. It shows you the full text and sends nothing without your yes.
- **Want a frozen version?** Fork the repo and point the base URL in your copy of the agent file to your fork.

## 🚦 Severity

| Level | Meaning |
|---|---|
| **P0** | Blocks launch. Do not ship. |
| **P1** | Fix within the first week. |
| **P2** | Improvement. Nice to have. |

## 🗂 What's inside

| Folder | What you get |
|---|---|
| [`00-universal`](00-universal/) | Checks for every project: security, auth flows, payments, invoices & accounting, LLM features, chat flows and coding agents, cloud & infra, jobs & deploys, env, performance, a11y, privacy, Turkish law (KVKK, 5651, 6563, 6502, İYS, ETBİS), app store privacy and GDPR, QA / UX, AI pitfalls |
| [`01-frontend`](01-frontend/) | React, Angular, Vue, vanilla JS |
| [`02-backend`](02-backend/) | .NET, Java Spring, Node, Python, Supabase, Firebase |
| [`03-mobile`](03-mobile/) | Android, iOS, React Native / Expo, Flutter; mobile games |
| [`04-release`](04-release/) | Google Play, App Store, web deploy and Windows server / IIS rules |
| [`05-payments`](05-payments/) | Payment providers: PayTR, iyzico, Stripe |
| [`06-database`](06-database/) | Any database: reconnects after a drop, startup order, retries, pools, timeouts, health probes, data-fix scripts; SQLite |
| [`agents`](agents/) · [`skills`](skills/vibe-check/) | Drop-in files for AI coding agents, and the Claude Code plugin skill |
| [`templates`](templates/) | Test case and bug report templates |
| [`examples`](examples/) · [`benchmark`](benchmark/) | Vulnerable test projects and the results of running vibe check on them |

Every stack folder has the same 4 files:

- `chronic-issues.md` → bugs that keep coming back in this stack
- `test-cases.md` → what to test before going live
- `tooling.md` → which test tools to use
- `ai-prompts.md` → copy-paste audit prompts for your agent

## 📊 Coverage

| Stack | Status |
|---|---|
| Universal · Release | ✅ Complete |
| React · Angular · Vue · Plain JS | ✅ Complete |
| Node · .NET · Java · Python · Supabase · Firebase | ✅ Complete |
| Expo · Android · iOS · Flutter | ✅ Complete |
| Mobile games | 🌱 Seeded |
| Payments: PayTR · iyzico · Stripe | ✅ Complete |
| Database: common checks · SQLite | 🌱 Seeded |
| Release: Windows server / IIS | 🌱 Seeded |

## 🤝 Contributing

Seen an AI break the same thing twice? That's a test case, and every real bug helps.

**Easiest: let your agent do it.** After a report, say **"send feedback"**. The agent drafts issues for checks it had to invent (ID `—`), results you said were wrong, and bugs that slipped through. It strips project names, paths and code, shows you the drafts, and opens only the ones you approve. Each one becomes a check in the next release, and your next audit uses it.

**No time for a PR?** [Open an issue](https://github.com/yldray/vibe-check/issues/new?template=new-test-case.md) with the "New test case" template. Someone will turn it into a check.

**Adding a check yourself:**

1. **Search first.** Make sure the bug isn't already covered (search the stack folder for a keyword).
2. **Pick the file.**
   - A bug AI keeps writing → the stack's `chronic-issues.md`
   - Something to test before launch → the stack's `test-cases.md`
   - Applies to every stack → `00-universal/`
   - A store or hosting rule → `04-release/` (link the official source)
   - A payment-provider bug → `05-payments/<provider>/`
3. **Take the next free ID.** Chronic issues and test cases of a stack share one sequence:
   ```bash
   grep -rhoE 'NODE-[0-9]{3}' 02-backend/node | sort | tail -1
   ```
   If that prints `NODE-018`, yours is `NODE-019`.
4. **Write it with the [template](templates/test-case-template.md).** It must be testable: say how to test it and what "pass" looks like.
   ```markdown
   ### NODE-019 · Short title
   **Severity:** P1
   **Why it breaks:** What the AI typically writes and why it fails.
   **How to test:** A concrete step or command.
   **Pass:** What good looks like.
   **Fix:** The shortest correct fix.
   ```
5. **Tests only, never a project.** No app, game, studio or company names or links, yours included, and no hint of where a check came from. Write "Games made with Godot: …", not "In my game …". CI rejects project links.
6. **Open a PR** and tick the checklist. If you changed `agents/CLAUDE.md`, run `sh scripts/sync-agents.sh` first (it also rebuilds the plugin skill); CI checks it.

Full rules, including how to add a new stack: [CONTRIBUTING.md](CONTRIBUTING.md).

## 🙏 Credits

Some checks were inspired by the rule categories of [open-code-review](https://github.com/alibaba/open-code-review) (Apache-2.0). Ideas only; no text was copied.

Some accessibility, layout and mobile checks were inspired by the audit rules of [impeccable](https://github.com/pbakaus/impeccable) (Apache-2.0). Ideas only; no text was copied.

Some App Store, Google Play and store-law checks were found by comparing with the rule list of [app-store-compliance](https://github.com/mjmirza/app-store-compliance) (OpenRoots Agent License 2.3). Each one was checked against Apple's, Google's or the regulator's own page and written from scratch. Ideas only; no text or data was copied.

Some mobile game checks were inspired by the public QA lists of [QAwerk](https://qawerk.com/blog/mobile-game-testing-detailed-qa-checklist/) and [DEV Community](https://dev.to/konst_/mobile-game-testing-essential-test-cases-to-ship-it-smooth-802). Ideas only; no text was copied.

## 📄 License

MIT
