<p align="center"><a href="https://aarongeorge97.github.io"><img src="assets/hero.svg" alt="I ran the trucks. Then I built the agents. A truck drives a route: agent drafts, rules check it, a person approves, it ships." width="100%"></a></p>

<h3 align="center"><a href="https://aarongeorge97.github.io/#demo">Take a shift as the human in the loop</a> &nbsp;·&nbsp; <a href="https://aarongeorge97.github.io/lab/">Run the branch</a> &nbsp;·&nbsp; <a href="https://aarongeorge97.github.io/play/">Attack my injection scanner</a></h3>

I founded **SupplyNow** (Oct 2021 – Sep 2026), a refrigerated delivery network for food distribution and the AI platform that helped run it, from a 2-store pilot to 9 markets in 4 states. Agents drafted; a person approved before money or product moved.

That is the edge I build from: **I know what a wrong order costs, because I ran the network that had to deliver it.** So my agents keep their rules in code, get measured, and come with a record of what broke.

<sub>Forbes 30 Under 30 Cleveland · Techstars · $2.5M+ raised, plus $1.5M in non-dilutive competitive grants</sub>

### Start here

| You have | Go to | You'll see |
|---|---|---|
| 1 minute | [Take a shift as the human in the loop](https://aarongeorge97.github.io/#demo) | Six agent drafts; four are wrong in ways that look fine |
| 5 minutes | [Check the strange ones](https://aarongeorge97.github.io/writing/check-the-strange-ones.html) | How little human review an agent can get away with |
| 15 minutes | [replenishment-lab](https://github.com/aarongeorge97/replenishment-lab) | A rerunnable experiment, its limits, and a learner that lost |
| An afternoon | [The agent-safety stack](#the-agent-safety-stack) | Six small repos: rules, guards, evals, defence, observation |

## New: when should an agent order alone?

<p align="center"><a href="https://aarongeorge97.github.io/lab/"><img src="assets/lab.svg" alt="The tuned rule is cheapest on all three branches. Having a person read 4 percent of orders cost the same as reading all of them." width="100%"></a></p>

[**replenishment-lab**](https://github.com/aarongeorge97/replenishment-lab) races a simple reorder rule against Q-learning on a steady branch, one where staff keep changing, and one with an unreliable supplier. Then it adds an agent that makes mistakes and asks how much a person needs to read. Synthetic data; every number can be rerun.

- **The simple rule won all three races**, even against the learner's best of 12 training runs.
- **Reading 4% of orders cost the same as reading all of them**, when the mistake is an extra zero.
- **The light check misses small mistakes, and they barely cost anything.** It catches 18% of 1.5× slips and 95% of 10× slips.

## What the agents changed

<p align="center"><img src="assets/results.svg" alt="Stockout leakage 6% to 2% where agents were adopted. 88% of agent carts approved. 93% average retention. Fleet spend down 30% or more. AI tokens down 29% at the same volume." width="100%"></p>

<details><summary><b>More results, and how each was measured</b></summary><br>

| What | Result | Basis |
|------|--------|-------|
| Stockout leakage | **6% → 2%** | where the agents were adopted; stockouts caught 2–3 days earlier |
| Approval of agent-drafted carts | **88%** | average, whenever a person reviewed |
| Margin from dynamic pricing | **~+7 points** (up to +10) | average across key accounts, 5 variables |
| Fleet spend | **−30%+** | average monthly spend, 2026 vs 2025 |
| Customer retention | **93%** | average |
| Internal cost · AI token use | **−14% · −29%** | same volume, 2025 average → 2026 average, prorated |
| Revenue | **+116%** | Jan–Apr 2026 |

**Recent client work (2026)**

- **Restaurant check-in app, restored** — reviewed 2,340 lines, rebuilt 42 files, recovered 201 guest check-ins and 24 reviews; 0 double-bookings in a 40-guest end-to-end test.
- **Specialty manufacturer, operations and patent strategy** — average monthly costs −6% (2026 vs 2025), ~75 hours a month of admin time offset, 5 new key prospects and 1 new customer in 6 months, $25K saved on early patent work.
- **School-meals manufacturer (SupplyNow client)** — $350K+ a year saved by year two, 6 refrigerated box trucks retired, 15+ staff hours a week freed.

</details>

## What I learned lately

<p align="center"><img src="assets/learned.svg" alt="750 installed skills cost 100,000 tokens a turn; 3 skills cost 13,700. A compatible API passed the first message and the tool call, then failed on the follow-up." width="100%"></p>

| When | Lesson | What I do now |
|---|---|---|
| Dec 2026 | **Scheduled jobs fail by going quiet.** A daily job skipped days without an error | Show when a report last ran; treat a stale date as a failure |
| Sep 2026 | **Installed means running.** 750 skill descriptions rode along in every prompt. [Where 100,000 tokens went](https://aarongeorge97.github.io/writing/where-100000-tokens-went.html) | Read one full prompt before tuning anything |
| Sep 2026 | **"Compatible" broke on the second request.** [It worked on the first message](https://aarongeorge97.github.io/writing/it-worked-on-the-first-message.html) | The smallest agent test has a tool in it |
| Sep 2026 | **My test sent a real message.** The safety gate I was counting on had not been switched on | Nothing that can send runs in a test without a dry-run switch |

**Earlier write-ups:** [My scanner had invisible characters in its own source](https://aarongeorge97.github.io/writing/trojan-source-in-my-own-scanner.html) · [Before you trust an eval, make it fail](https://aarongeorge97.github.io/writing/graders-that-must-fail.html) · [100% on the set I tuned, 76% on the one I didn't](https://aarongeorge97.github.io/writing/the-number-to-believe.html) · [The layer that never ran](https://aarongeorge97.github.io/writing/the-layer-that-never-ran.html)

## What I believe about agents

- **Confidence is a ledger, not a number a model gives itself.** Who confirmed it, what it cost when it was wrong, and whether it still holds.
- **Memory should age at the speed of staff turnover.** Learning from confirmed outcomes is table stakes; the harder problem is when the people who confirmed them leave.
- **The margin is in the rules that live in one person's head.** Write those down before you automate around them.
- **Tune the boring thing first, then make the clever thing race it.**

## The agent-safety stack

Six small repos that fit together. Each works alone and says what was checked and what was not. All six run OpenSSF Scorecard and CodeQL, pin every Action to a commit, and ship releases with signed build provenance.

<p align="center"><img src="assets/stack.svg" alt="Write the rules, enforce them, wire them into an agent, measure whether the model follows them, watch what it reads, observe what happened" width="100%"></p>
<p align="center"><img src="assets/evidence.svg" alt="291 tests passing, 82 injected bugs caught, 7 of my own failures published, 0 dependencies in the safety core, 80% recall on an untouched holdout" width="100%"></p>

| Repo | What it proves | Tests |
|---|---|---:|
| [**agent-ops-contract**](https://github.com/aarongeorge97/agent-ops-contract) | The rules as code: a per-message send gate, a policy lint that never echoes what it finds, a preview-only deploy guard, handoffs that must carry a number. Plus a drop-in `CLAUDE.md`. Stdlib only | 26 |
| [**claude-code-hooks-guard**](https://github.com/aarongeorge97/claude-code-hooks-guard) | A `PreToolUse` hook, installable as a Claude Code plugin. Parses compound shell commands (`&&`, `$()`, `bash -c`, `npx`) and says what static analysis cannot see | 50 |
| [**ops-agent-reference**](https://github.com/aarongeorge97/ops-agent-reference) | A reference agent on the Claude Agent SDK: three permission layers that must agree, a hook that fails closed, drafts only, a stop gate that demands a handoff. Run live twice | 51 |
| [**agent-eval-harness**](https://github.com/aarongeorge97/agent-eval-harness) | "Does the agent follow the rule?" Every scenario ships a passing and a failing reference, so the graders are tested before any score is trusted. Wilson intervals | 36 |
| [**injection-guard**](https://github.com/aarongeorge97/injection-guard) | Scans and fences prompt injection in what an agent reads. Leads with the untouched holdout (80%), not the tuned set (100%) | 33 |
| [**cc-session-stats**](https://github.com/aarongeorge97/cc-session-stats) | Usage statistics from your own Claude Code transcripts. Sentinel strings must never reach any output | 26 |

<details><summary><b>Seven things that broke, and what I changed</b></summary><br>

| # | What I found | What changed |
|---|---|---|
| 1 | My agent claimed three permission layers. The first **live run** showed the SDK auto-approved listed tools before the third layer was asked, so it never ran. 50 offline tests had passed | Emptied the auto-approve list; a test now fails on the SDK's warning |
| 2 | My hook passed 39 tests and **crashed as installed**. A crashing hook does not block, so the guard was silently off | 11 tests now run the exact commands from the README and plugin manifest |
| 3 | My injection detector scored 100% on the set I tuned it on and **76% on a holdout** | Published both; one holdout miss exposed a regex bug (`read` inside `thread`) |
| 4 | Timing adversarial input found a **denial-of-service bug** in my own scanner | Fixed; pathological inputs run in child processes with a hard limit |
| 5 | I ran my own audit skill on my own API and **graded it D**: advertised tenant isolation was not applied | Corrected the README and published the audit |
| 6 | Mutation checks showed **surviving bugs** in tests I trusted | Stronger tests each time, never a looser claim |
| 7 | Adding a linter showed my **injection scanner's own source** held invisible bidi characters: the "Trojan Source" pattern it exists to catch | Rewrote them as visible escapes, values byte-identical; the linter now runs in CI |

</details>

## More builds

<table><tr>
<td width="50%" valign="top"><a href="https://aarongeorge97.github.io/route-globe/"><img src="assets/shots/route-globe.jpg" alt="Dotted globe with delivery routes" width="100%"></a><br><b><a href="https://github.com/aarongeorge97/route-globe">route-globe</a></b><br>A 3D delivery network on a plain canvas: no libraries, no tokens, no network calls. 19 tests.</td>
<td width="50%" valign="top"><a href="https://github.com/aarongeorge97/agent-mission-control"><img src="assets/shots/agent-mission-control.jpg" alt="Dashboard of active agents, token cost and a live feed" width="100%"></a><br><b><a href="https://github.com/aarongeorge97/agent-mission-control">agent-mission-control</a></b><br>A Next.js dashboard for a fleet of agents. A test fails if any figure is hardcoded. Synthetic data.</td>
</tr></table>

| Repo | What it is |
|---|---|
| [**fleet-ops-platform**](https://github.com/aarongeorge97/fleet-ops-platform) | A multi-tenant delivery API: Postgres + PostGIS + pgvector (12 migrations), Express, WebSocket events. Synthetic data; the README states what is not implemented yet |
| [**shop-booking-engine**](https://github.com/aarongeorge97/shop-booking-engine) | A dependency-free booking engine: timezone-correct availability, no double-booking, idempotent no-show fees, consent-aware messaging. 31 tests |
| [**claude-skill-principal-audit**](https://github.com/aarongeorge97/claude-skill-principal-audit) | A Claude Code skill for four-phase audits where every finding needs a `file:line` citation, with a real example audit |
| [**cc**](https://github.com/aarongeorge97/cc) | A Claude Code-native 20-agent pipeline with manager agents that fail low-quality work and send it back |

<details><summary><b>Private production work (details withheld)</b></summary><br>

This ran in production at SupplyNow. The code and data are confidential, so there are no public repos. What I can say:

- **Operations platform driven by Claude Code agents.** One registry, one template and one builder generate per-counterparty internal modules from live routing data. A human-owned contract (`CLAUDE.md`) sets what agents may and may not do, and every job ends in a structured handoff.
- **Guarded publishing.** Internal pages are linted for personal data, secrets and financial figures, then deployed only to access-controlled previews. A smoke-test suite gates every demo.
- **Steward agents.** Specialist Claude Code subagents refresh data, check the one metric each counterparty cares about, and draft (never send) updates.
- **Local admin control room** with authenticated endpoints, and a 3D-globe operating picture of the delivery network.
- **Marketing site and SEO work** shipped to production.

`agent-ops-contract` above is the reusable core of the safety model, rewritten from scratch with no company data.

</details>

## Now

<!-- NOW:START -->
| Latest releases | Latest changes |
|---|---|
| [injection-guard v0.1.2](https://github.com/aarongeorge97/injection-guard/releases/tag/v0.1.2) · 15 days ago | **[cc-session-stats](https://github.com/aarongeorge97/cc-session-stats)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 2 days ago |
| [cc-session-stats v0.1.1](https://github.com/aarongeorge97/cc-session-stats/releases/tag/v0.1.1) · 15 days ago | **[claude-code-hooks-guard](https://github.com/aarongeorge97/claude-code-hooks-guard)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 2 days ago |
| [injection-guard v0.1.1](https://github.com/aarongeorge97/injection-guard/releases/tag/v0.1.1) · 15 days ago | **[ops-agent-reference](https://github.com/aarongeorge97/ops-agent-reference)** Dependabot: watch Actions only (this repo has no pip mani… · 2 days ago |
| [agent-eval-harness v0.1.1](https://github.com/aarongeorge97/agent-eval-harness/releases/tag/v0.1.1) · 15 days ago | **[injection-guard](https://github.com/aarongeorge97/injection-guard)** v0.1.2: changelog for the wrap.py fix · 2 days ago |
| [ops-agent-reference v0.1.1](https://github.com/aarongeorge97/ops-agent-reference/releases/tag/v0.1.1) · 15 days ago | **[agent-ops-contract](https://github.com/aarongeorge97/agent-ops-contract)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 2 days ago |

<sub>Updated Dec 26, 2026 by a scheduled GitHub Action reading the GitHub API ([script](scripts/now.py)).</sub>
<!-- NOW:END -->
