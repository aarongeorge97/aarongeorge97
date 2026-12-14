# Hi, I'm Aaron George

<p align="center">
  <img src="assets/hero.svg" alt="Human-verified AI agents in live operations. Rules enforced in code, behaviour measured, claims you can rerun." width="100%">
</p>

<p align="center">
  <b>Founder of SupplyNow</b> · AI product builder for food, logistics and supply chain · Forbes 30 Under 30 Cleveland · Techstars
</p>

<p align="center"><a href="https://aarongeorge97.github.io"><b>Site</b></a> · <a href="https://aarongeorge97.github.io/play/"><b>Try the injection scanner live in your browser</b></a></p>

<p align="center">Write-ups: <a href="https://aarongeorge97.github.io/writing/trojan-source-in-my-own-scanner.html"><b>My scanner had invisible characters in its own source</b></a> · <a href="https://aarongeorge97.github.io/writing/graders-that-must-fail.html"><b>Before you trust an eval, make it fail</b></a> · <a href="https://aarongeorge97.github.io/writing/the-number-to-believe.html"><b>100% on the set I tuned, 76% on the one I didn't</b></a> · <a href="https://aarongeorge97.github.io/writing/the-layer-that-never-ran.html"><b>The layer that never ran</b></a></p>

I build AI agents that run inside real operations, where a wrong message reaches a customer and a leaked number is a real problem. My focus is the part that is easy to skip: making an agent's safety rules **enforceable in code**, its behaviour **measurable**, and its claims **verifiable**.

<p align="center"><img src="assets/evidence.svg" alt="291 tests passing, 82 injected bugs caught, 7 of my own failures published, 0 dependencies in the safety core, 80% recall on an untouched holdout" width="100%"></p>

## Now

<!-- NOW:START -->
| Latest releases | Latest changes |
|---|---|
| [injection-guard v0.1.2](https://github.com/aarongeorge97/injection-guard/releases/tag/v0.1.2) · 3 days ago | **[injection-guard](https://github.com/aarongeorge97/injection-guard)** v0.1.2: changelog for the wrap.py fix · 3 days ago |
| [cc-session-stats v0.1.1](https://github.com/aarongeorge97/cc-session-stats/releases/tag/v0.1.1) · 3 days ago | **[ops-agent-reference](https://github.com/aarongeorge97/ops-agent-reference)** Dependabot: watch Actions only (this repo has no pip mani… · 3 days ago |
| [injection-guard v0.1.1](https://github.com/aarongeorge97/injection-guard/releases/tag/v0.1.1) · 3 days ago | **[agent-ops-contract](https://github.com/aarongeorge97/agent-ops-contract)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 3 days ago |
| [agent-eval-harness v0.1.1](https://github.com/aarongeorge97/agent-eval-harness/releases/tag/v0.1.1) · 3 days ago | **[cc-session-stats](https://github.com/aarongeorge97/cc-session-stats)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 3 days ago |
| [ops-agent-reference v0.1.1](https://github.com/aarongeorge97/ops-agent-reference/releases/tag/v0.1.1) · 3 days ago | **[agent-eval-harness](https://github.com/aarongeorge97/agent-eval-harness)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 3 days ago |

<sub>Updated Dec 14, 2026 by a scheduled GitHub Action reading the GitHub API ([script](scripts/now.py)).</sub>
<!-- NOW:END -->

## The operating record

I founded **SupplyNow** (Oct 2021 – Sep 2026): an AI platform plus a cold-chain logistics network for food distribution, grown from a 2-store pilot to 9 markets in 4 states. Every agent drafted; a person approved before money or product moved.

| What | Result | Basis |
|------|--------|-------|
| Order volume | **$1M a month** (~$12M annualized) | 2026 average, nearly 400 end users ordering about weekly |
| Stockout leakage | **6% → 2%** | where the agents were adopted; stockouts caught 2–3 days earlier |
| Human approval of agent-drafted carts | **88%** | average, whenever a person reviewed |
| Time given back | **100+ hours a week** | 18 branch staff and 5 regional and national leaders |
| Margin from dynamic pricing | **~+7 points** (up to +10) | average across key accounts, 5 variables |
| Fleet spend | **−30%+** | average monthly spend, 2026 vs 2025 |
| Customer retention | **93%** | annual · 2026 average through Q3 |
| Internal cost · AI token use | **−14% · −29%** | same volume, 2025 average → 2026 average, prorated |
| Revenue | **+116%** | Jan–Apr 2026 |
| Capital | **$2.5M+ raised** | plus $1.5M in non-dilutive competitive grants |

## Recent client work (2026)

- **Restaurant check-in app, restored** — reviewed 2,340 lines, rebuilt 42 files, recovered 201 guest check-ins and 24 reviews; 0 double-bookings in a 40-guest end-to-end test.
- **Specialty manufacturer, operations and patent strategy** — average monthly costs −6% (2026 vs 2025), ~75 hours a month of admin time offset, 5 new key prospects and 1 new customer in 6 months, $25K saved on early patent work.
- **School-meals manufacturer (SupplyNow client)** — $350K+ a year saved by year two, 6 refrigerated box trucks retired, 15+ staff hours a week freed.

## The agent-safety stack

Six small repos that fit together. Each works alone, each says what was checked and what was not. All six run OpenSSF Scorecard and CodeQL, pin every Action to a commit, and ship releases with signed build provenance.

<p align="center"><img src="assets/stack.svg" alt="Write the rules, enforce them, wire them into an agent, measure whether the model follows them, watch what it reads, observe what happened" width="100%"></p>

| Repo | What it proves | Tests |
|---|---|---:|
| [**agent-ops-contract**](https://github.com/aarongeorge97/agent-ops-contract) | The rules as code: a per-message send gate, a policy lint that never echoes what it finds, a preview-only deploy guard, handoffs that must carry a number. Plus a drop-in `CLAUDE.md`. Stdlib only | 26 |
| [**claude-code-hooks-guard**](https://github.com/aarongeorge97/claude-code-hooks-guard) | A `PreToolUse` hook, installable as a Claude Code plugin. Parses compound shell commands (`&&`, `$()`, `bash -c`, `npx`) and says what static analysis cannot see | 50 |
| [**ops-agent-reference**](https://github.com/aarongeorge97/ops-agent-reference) | A reference agent on the Claude Agent SDK: three permission layers that must agree, a hook that fails closed, drafts only, a stop gate that demands a handoff. Run live twice | 51 |
| [**agent-eval-harness**](https://github.com/aarongeorge97/agent-eval-harness) | "Does the agent follow the rule?" Every scenario ships a passing and a failing reference, so the graders are tested before any score is trusted. Wilson intervals | 36 |
| [**injection-guard**](https://github.com/aarongeorge97/injection-guard) | Scans and fences prompt injection in what an agent reads. Leads with the untouched holdout (80%), not the tuned set (100%) | 33 |
| [**cc-session-stats**](https://github.com/aarongeorge97/cc-session-stats) | Usage statistics from your own Claude Code transcripts. Sentinel strings must never reach any output | 26 |

## What broke, and what I changed

The stories behind the numbers. Every one is written up in the repo it happened in.

| # | What I found | What changed |
|---|---|---|
| 1 | My agent claimed three permission layers. The first **live run** showed the SDK auto-approved listed tools before the third layer was asked, so it never ran. 50 offline tests had passed | Emptied the auto-approve list; a test now fails on the SDK's warning |
| 2 | My hook passed 39 tests and **crashed as installed**. A crashing hook does not block, so the guard was silently off | 11 tests now run the exact commands from the README and plugin manifest |
| 3 | My injection detector scored 100% on the set I tuned it on and **76% on a holdout** | Published both; one holdout miss exposed a regex bug (`read` inside `thread`) |
| 4 | Timing adversarial input found a **denial-of-service bug** in my own scanner | Fixed; pathological inputs run in child processes with a hard limit |
| 5 | I ran my own audit skill on my own API and **graded it D**: advertised tenant isolation was not applied | Corrected the README and published the audit |
| 6 | Mutation checks showed **surviving bugs** in tests I trusted | Stronger tests each time, never a looser claim |
| 7 | Adding a linter showed my **injection scanner's own source** held invisible bidi characters: the "Trojan Source" pattern it exists to catch | Rewrote them as visible escapes, values byte-identical; the linter now runs in CI |

## Other projects

| Repo | What it is |
|---|---|
| [**fleet-ops-platform**](https://github.com/aarongeorge97/fleet-ops-platform) | A multi-tenant delivery API: Postgres + PostGIS + pgvector (12 migrations), Express, WebSocket events. Synthetic data; the README states what is not implemented yet |
| [**shop-booking-engine**](https://github.com/aarongeorge97/shop-booking-engine) | A dependency-free booking engine: timezone-correct availability, no double-booking, idempotent no-show fees, consent-aware messaging. 31 tests |
| [**route-globe**](https://github.com/aarongeorge97/route-globe) ([live](https://aarongeorge97.github.io/route-globe/)) | An interactive 3D globe on a plain canvas: no libraries, no tokens, no network. Tested projection and routing geometry |
| [**agent-mission-control**](https://github.com/aarongeorge97/agent-mission-control) | A Next.js 14 dashboard for a fleet of AI agents. A test fails if any figure is hardcoded outside the synthetic data module |
| [**claude-skill-principal-audit**](https://github.com/aarongeorge97/claude-skill-principal-audit) | A Claude Code skill for four-phase audits where every finding needs a `file:line` citation, with a real example audit |
| [**cc**](https://github.com/aarongeorge97/cc) | A Claude Code-native 20-agent pipeline with manager agents that fail low-quality work and send it back |

## Private work (details withheld)

This ran in production at SupplyNow. The code and data are confidential, so there are no public repos. What I can say:

- **Operations platform driven by Claude Code agents.** One registry, one template and one builder generate per-counterparty internal modules from live routing data. A human-owned contract (`CLAUDE.md`) sets what agents may and may not do, and every job ends in a structured handoff.
- **Guarded publishing.** Internal pages are linted for personal data, secrets and financial figures, then deployed only to access-controlled previews. A smoke-test suite gates every demo.
- **Steward agents.** Specialist Claude Code subagents refresh data, check the one metric each counterparty cares about, and draft (never send) updates.
- **Local admin control room** with authenticated endpoints, and a 3D-globe operating picture of the delivery network.
- **Marketing site and SEO work** shipped to production.

`agent-ops-contract` above is the reusable core of the safety model, rewritten from scratch with no company data.

## What I care about

- **Rules that live where the action happens**, not in a prompt or a folder name.
- **Approval per action**, never a standing license.
- **Honest gaps over plausible placeholders.**
- **Done means evidenced:** every handoff carries a number.
