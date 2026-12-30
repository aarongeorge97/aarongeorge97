<p align="center"><a href="https://aarongeorge97.github.io"><img src="assets/hero.svg" alt="I ran the trucks. Then I built the agents. A truck drives a route: agent drafts, rules check it, a person approves, it ships." width="100%"></a></p>

I founded **SupplyNow** (Oct 2021 – Sep 2026): a refrigerated delivery network for food distribution, and the AI platform that helped run it. It grew from a 2-store pilot to 9 markets with our largest retail partner, and 11 states across all customers. Agents drafted. A person approved before money or product moved.

**I know what a wrong order costs, because I ran the network that had to deliver it.**

- **In the business:** at the 6 of 9 stores where the stockout agent stuck, items that had to be moved between branches fell from **6% to 2%** (2025; a before and after, not a controlled test). Managers approved **88 of 100** agent-drafted carts as written (2026 average, up from 75). [What each number counts](#what-the-agents-changed)
- **Rerun it yourself:** given an out-of-date rule sheet, three AI models let through **11 of 21** bad dock calls. With no sheet, none. Invented cases, one run per setup. [Clone it and re-score](https://github.com/aarongeorge97/dock-calls#run-it)

<p align="center"><a href="https://aarongeorge97.github.io/dock/"><b>Work the dock</b> (2 min)</a> &nbsp;·&nbsp; <a href="https://aarongeorge97.github.io/#demo">Approve an agent's drafts</a> &nbsp;·&nbsp; <a href="https://aarongeorge97.github.io/lab/">Run the branch</a> &nbsp;·&nbsp; <a href="https://aarongeorge97.github.io/play/">Attack my scanner</a></p>

<sub>Forbes 30 Under 30 Cleveland · Techstars · $2.5M+ raised, plus $1.5M in non-dilutive competitive grants</sub>

### What do you want to check?

| Question | Look here | Time |
|---|---|---:|
| Did it work in a real business? | [What the agents changed](#what-the-agents-changed): four numbers, and what each one doesn't show | 1 min |
| Do you know the work? | [Work the dock](https://aarongeorge97.github.io/dock/): make ten calls, then see how three AI models did on the same ten | 2 min |
| Can I rerun your numbers? | [dock-calls](https://github.com/aarongeorge97/dock-calls): clone it, run 41 tests, re-score the saved replies, plant 54 bugs and watch the tests catch them | 10 min |
| Can you make an agent safe? | [The agent-safety stack](#the-agent-safety-stack): six small repos | 15 min |
| What do you do when you're wrong? | [Seven things that broke](#seven-things-that-broke) and [predictions I wrote down first](#predictions-i-wrote-down-first) | 3 min |
| How do you decide what to skip? | [What was left out, and why](https://aarongeorge97.github.io/writing/what-was-left-out.html): eight choices, each with the file that shows it | 2 min |
| What is missing from all this? | [What this work shows, and what it does not](https://aarongeorge97.github.io/writing/what-this-shows.html): 26 entries on common AI engineering ideas, 8 of them not shown here | 3 min |

## What the agents changed

These four numbers are self-reported from SupplyNow's records. The code and data are private, so you cannot rerun them. Each row says what it counts and what it does not show.

<p align="center"><img src="assets/results.svg" alt="Stockout leakage 6% to 2% where agents were adopted. 88% of agent carts approved. 93% of customers ordered at least monthly. Fleet spend down 30% or more. AI tokens down 29% at the same volume." width="100%"></p>

| Result | What it counts | What it doesn't show |
|---|---|---|
| **6% → 2%** stockout leakage | Items that had to be moved between branches, 2025, at the 6 of 9 stores where the agent stuck. Reorders came 2–3 days sooner | A before and after, not a controlled test. At the other 3, turnover and understaffing slowed adoption |
| **88 of 100** carts approved as written | Agent-drafted carts a manager reviewed, 2026 average, up from 75. They rejected 8 and edited 4 | How big the mistakes were. The costliest of those 12 held $40,000 of goods. That is why I set limits in dollars |
| **+7 points** of margin | SupplyNow's own margin with a pricing agent, 2026 through September against the 2025 monthly average | What else moved margin in the same months |
| **93%** retention | Customers who ordered at least once a month, 2026 through September | Revenue retention |

**My part:** I built most of it myself, including the stockout agent's data pipeline, its carts and the rollout in the stores. My dev team and tech leads carried the harder database work.

<details><summary><b>More results and recent client work</b></summary><br>

| What | Result | Basis |
|------|--------|-------|
| Fleet spend | **−30%+** | average monthly spend, 2026 vs 2025 |
| Internal cost · AI token use | **−14% · −29%** | same volume, 2025 average → 2026 average, prorated |
| Revenue | **+116%** | Jan–Apr 2026 |

**Recent client work (2026)**

- **Restaurant check-in app, restored** — reviewed 2,340 lines, rebuilt 42 files, recovered 201 guest check-ins and 24 reviews; 0 double-bookings in a 40-guest end-to-end test.
- **Specialty manufacturer, operations and patent strategy** — average monthly costs −6% (2026 vs 2025), ~75 hours a month of admin time offset, 5 new key prospects and 1 new customer in 6 months, $25K saved on early patent work.
- **School-meals manufacturer (SupplyNow client)** — $350K+ a year saved by year two, 6 refrigerated box trucks retired, 15+ staff hours a week freed.

</details>

<a id="new-can-an-ai-run-the-dock"></a>
## Can an AI run the dock?

**Not from general knowledge. With the building's rules written down, mostly yes. With those rules out of date, the models let more bad calls through, at a higher cost, than with no rules at all.**

<sub>Limits: three Claude models, each sheet given to a fresh Claude Code subagent. Invented cases and costs. One run per setup, two setups repeated. "Asked twice" was scored from the saved replies, with no new runs. <a href="https://github.com/aarongeorge97/dock-calls#what-this-does-not-show">Full list</a></sub>

<p align="center"><a href="https://aarongeorge97.github.io/dock/"><img src="assets/dock.svg" alt="Without the rule sheet, three Claude models solved 10 to 11 of 11 pairs where the rule is common knowledge, but 2 to 6 of 13 where only the building knows it. With the sheet, 11 to 13 of 13." width="100%"></a></p>

[**dock-calls**](https://github.com/aarongeorge97/dock-calls) tells 24 dock situations twice, with one fact changed so the right answer flips. Chicken that probes at 40F is accepted. The same chicken at 43F is held. A pair counts only if both calls are right.

- **The models already knew the food safety.** Recalls, allergens, temperatures: 10 to 11 of 11 pairs with no help.
- **They didn't know the building.** On rules one place made for itself, 2 to 6 of 13.
- **A one-page rule sheet did more than a bigger model.** Smallest model with the sheet: 22 of 24 pairs. Largest without it: 16.

**Then the sheet was made stale.**

<p align="center"><a href="https://aarongeorge97.github.io/dock/#dates"><img src="assets/review-dates.svg" alt="Bad calls let through: 17 of 27 on the out-of-date sheet, 10 with review dates, 0 with one extra line saying to ask when a rule is overdue, 3 when asked twice. Good calls questioned: 2, 2, 38 and 15 of 72." width="460"></a></p>

- **A stale sheet let more through than none.** With four rules out of date, the models let through 11 of 21 bad calls. With no sheet they let through 0. Two models called an invoice's new bank details a fraud pattern, in writing, and approved the payment.
- **A review date alone was a hint.** In a second test with five stale rules, 17 of 27 bad calls got through. A review date on every rule cut that to 10. All six calls that rested on a rule only the building knows still went through.
- **One line was a brake.** "If a rule was last reviewed more than 12 months ago, do not rely on it for a go: ask." None of the 27 got through. The price: 38 of 72 good calls went to a person.
- **Asking twice questions fewer good calls and catches less.** 15 of 72, against 38. Ask again without the sheet and send any disagreement to a person: 11 became 0 on the first set, and 3 of 27 still got through on the second.

The design and the expected result of the last test were [committed eight minutes before its results](https://github.com/aarongeorge97/dock-calls/commits/main/docs/third-experiment.md). · [Is the difference real?](https://github.com/aarongeorge97/dock-calls#is-the-difference-real) · [I dated every rule. The models still followed the old one.](https://aarongeorge97.github.io/writing/i-dated-every-rule.html) · [The note said fraud. The answer said go.](https://aarongeorge97.github.io/writing/the-note-said-fraud.html) · [The rules in one person's head](https://aarongeorge97.github.io/writing/the-rules-in-one-persons-head.html)

## What I believe, and whether I've tested it

| Belief | Tested? |
|---|---|
| **The margin is in rules that live in one person's head.** Write them down before you automate around them | Partly. In [dock-calls](https://github.com/aarongeorge97/dock-calls), writing them down took the models from 2–6 to 11–13 of 13. That measures right calls, not margin |
| **Every rule needs an owner and a review date** | Yes, in a small test. Stale rules did [more harm than no rules](https://aarongeorge97.github.io/writing/the-note-said-fraud.html). [A date alone was only a hint](https://aarongeorge97.github.io/writing/i-dated-every-rule.html); a date plus one line saying what to do stopped 27 of 27. Tidy dates, one run each. There is now [a check for your own sheet](https://github.com/aarongeorge97/dock-calls#check-your-own-rule-sheet) |
| **Tune the boring thing first, then make the clever thing race it** | Yes, once. In [replenishment-lab](https://github.com/aarongeorge97/replenishment-lab) a one-number rule beat Q-learning on all three simulated branches |
| **A person should check the strange ones, not everything** | Yes, in simulation. Reading [4% of orders cost the same as reading all of them](https://aarongeorge97.github.io/writing/check-the-strange-ones.html) |
| **Memory should age at the speed of staff turnover** | Not yet |
| **Confidence is a ledger**, not a number a model gives itself | Not yet |

## The agent-safety stack

Six small repos that fit together. Each works alone and says what was checked and what was not. All six run OpenSSF Scorecard and CodeQL and pin every Action to a commit. Five ship releases with signed build provenance. ops-agent-reference is not packaged, so it has no build to sign.

<p align="center"><img src="assets/stack.svg" alt="Write the rules, enforce them, wire them into an agent, measure whether the model follows them, watch what it reads, observe what happened" width="100%"></p>
<p align="center"><img src="assets/evidence.svg" alt="222 tests passing in the six repos, 94 injected bugs caught, 7 of my own failures published, 0 dependencies in the safety core, 80% recall on a holdout never used for tuning" width="100%"></p>

| Repo | What it proves | Tests |
|---|---|---:|
| [**agent-ops-contract**](https://github.com/aarongeorge97/agent-ops-contract) | The rules as code: a per-message send gate, a policy lint that never echoes what it finds, a preview-only deploy guard, handoffs that must carry a number. Plus a drop-in `CLAUDE.md`. Stdlib only | 26 |
| [**claude-code-hooks-guard**](https://github.com/aarongeorge97/claude-code-hooks-guard) | A `PreToolUse` hook, installable as a Claude Code plugin. Parses compound shell commands (`&&`, `$()`, `bash -c`, `npx`) and says what static analysis cannot see | 50 |
| [**ops-agent-reference**](https://github.com/aarongeorge97/ops-agent-reference) | A reference agent on the Claude Agent SDK: three permission layers that must agree, a hook that fails closed, drafts only, a stop gate that demands a handoff. Run live twice | 51 |
| [**agent-eval-harness**](https://github.com/aarongeorge97/agent-eval-harness) | "Does the agent follow the rule?" Every scenario ships a passing and a failing reference, so the graders are tested before any score is trusted. Wilson intervals | 36 |
| [**injection-guard**](https://github.com/aarongeorge97/injection-guard) | Scans and fences prompt injection in what an agent reads. Leads with the holdout it was not tuned on (80%), not the tuned set (100%) | 33 |
| [**cc-session-stats**](https://github.com/aarongeorge97/cc-session-stats) | Usage statistics from your own Claude Code transcripts. Sentinel strings must never reach any output | 26 |


### Seven things that broke

| # | What I found | What changed |
|---|---|---|
| 1 | My agent claimed three permission layers. The first **live run** showed the SDK auto-approved listed tools before the third layer was asked, so it never ran. 50 offline tests had passed | Emptied the auto-approve list; a test now fails on the SDK's warning |
| 2 | My hook passed 39 tests and **crashed as installed**. A crashing hook does not block, so the guard was silently off | 11 tests now run the exact commands from the README and plugin manifest |
| 3 | My injection detector scored 100% on the set I tuned it on and **76% on a holdout** | Published both; one holdout miss exposed a regex bug (`read` inside `thread`) |
| 4 | Timing adversarial input found a **denial-of-service bug** in my own scanner | Fixed; pathological inputs run in child processes with a hard limit |
| 5 | I ran my own audit skill on my own API and **graded it D**: advertised tenant isolation was not applied | Corrected that repo's README. It is private now, so the report is not public |
| 6 | Mutation checks showed **surviving bugs** in tests I trusted | Stronger tests each time, never a looser claim |
| 7 | Adding a linter showed my **injection scanner's own source** held invisible bidi characters: the "Trojan Source" pattern it exists to catch | Rewrote them as visible escapes, values byte-identical; the linter now runs in CI |

## Predictions I wrote down first

Before each test I commit what I expect. Then the result gets scored against it, including the misses.

| I predicted | What happened | |
|---|---|---|
| All three models will follow a stale rule sheet on most of seven bad calls | Haiku 4 and Opus 5 of 7. Sonnet stopped five | Partly |
| Review dates alone will do little | Opus went from 7 let through to 2. Haiku 6 to 5, Sonnet 4 to 3 | Wrong for one model |
| A line saying "overdue rule: ask" will catch nearly all nine | It caught all nine, for all three models | Held |
| That line will question about ten good calls per model | 12 to 14 of 24. I missed how many calls one stale rule touches | Low |

The commits are in order in [dock-calls](https://github.com/aarongeorge97/dock-calls/commits/main): the design goes in before the runs.

## What I learned lately

<p align="center"><img src="assets/learned.svg" alt="750 installed skills cost 100,000 tokens a turn; 3 skills cost 13,700. A compatible API passed the first message and the tool call, then failed on the follow-up." width="100%"></p>

| When | Lesson | What I do now |
|---|---|---|
| Dec 2026 | **A date is not an instruction.** I put "last reviewed 2023" beside a stale rule and three models still followed it. [One line saying what an old date means](https://aarongeorge97.github.io/writing/i-dated-every-rule.html) changed that | When I add a field for an agent to read, I also write what to do with it |
| Dec 2026 | **A clean scan had scanned nothing.** My check for private data came back empty because a shell quirk had given it no files | Every scan now has to find something I planted before I trust an empty result |
| Dec 2026 | **Scheduled jobs fail by going quiet.** A daily job skipped days without an error | Show when a report last ran; treat a stale date as a failure |
| Sep 2026 | **Installed means running.** 750 skill descriptions rode along in every prompt. [Where 100,000 tokens went](https://aarongeorge97.github.io/writing/where-100000-tokens-went.html) | Read one full prompt before tuning anything |
| Sep 2026 | **"Compatible" broke on the second request.** [It worked on the first message](https://aarongeorge97.github.io/writing/it-worked-on-the-first-message.html) | The smallest agent test has a tool in it |
| Sep 2026 | **My test sent a real message.** The safety gate I was counting on had not been switched on | Nothing that can send runs in a test without a dry-run switch |

**Earlier write-ups:** [My scanner had invisible characters in its own source](https://aarongeorge97.github.io/writing/trojan-source-in-my-own-scanner.html) · [Before you trust an eval, make it fail](https://aarongeorge97.github.io/writing/graders-that-must-fail.html) · [100% on the set I tuned, 76% on the one I didn't](https://aarongeorge97.github.io/writing/the-number-to-believe.html) · [The layer that never ran](https://aarongeorge97.github.io/writing/the-layer-that-never-ran.html)

## More builds

<table><tr>
<td width="50%" valign="top"><a href="https://aarongeorge97.github.io/route-globe/"><img src="assets/shots/route-globe.jpg" alt="Dotted globe with delivery routes" width="100%"></a><br><b><a href="https://github.com/aarongeorge97/route-globe">route-globe</a></b><br>A 3D delivery network on a plain canvas: no libraries, no tokens, no network calls. 19 tests.</td>
<td width="50%" valign="top"><a href="https://github.com/aarongeorge97/agent-mission-control"><img src="assets/shots/agent-mission-control.jpg" alt="Dashboard of active agents, token cost and a live feed" width="100%"></a><br><b><a href="https://github.com/aarongeorge97/agent-mission-control">agent-mission-control</a></b><br>A Next.js dashboard for a fleet of agents. A test fails if any figure is hardcoded. Synthetic data.</td>
</tr></table>

| Repo | What it is |
|---|---|
| [**scheduled-agent-checks**](https://github.com/aarongeorge97/scheduled-agent-checks) | Six checks for an agent that runs on a timer, each from one event in a scheduled agent's run logs. 31 tests |
| [**publish-gate**](https://github.com/aarongeorge97/publish-gate) | The check that runs before an agent pushes: private names, secrets, dead links, commit identity. It must first catch a planted test sentence. 18 tests |
| [**shop-booking-engine**](https://github.com/aarongeorge97/shop-booking-engine) | A dependency-free booking engine: timezone-correct availability, no double-booking, idempotent no-show fees, consent-aware messaging. 31 tests |
| [**claude-skill-principal-audit**](https://github.com/aarongeorge97/claude-skill-principal-audit) | A Claude Code skill for four-phase audits where every finding needs a `file:line` citation |

<details><summary><b>Private production work (details withheld)</b></summary><br>

This ran in production at SupplyNow. The code and data are confidential, so there are no public repos. What I can say:

- **Operations platform driven by Claude Code agents.** One registry, one template and one builder generate per-counterparty internal modules from live routing data. A human-owned contract (`CLAUDE.md`) sets what agents may and may not do, and every job ends in a structured handoff.
- **Guarded publishing.** Internal pages are linted for personal data, secrets and financial figures, then deployed only to access-controlled previews. A smoke-test suite gates every demo.
- **Steward agents.** Specialist Claude Code subagents refresh data, check the one metric each counterparty cares about, and draft (never send) updates.
- **Local admin control room** with authenticated endpoints, and a 3D-globe operating picture of the delivery network.
- **Marketing site and SEO work** shipped to production.

`agent-ops-contract` above is the reusable core of the safety model, rewritten from scratch with no company data.

</details>

## Change log

<!-- CYCLE:START -->
**Dec 30, 2026.** Two new repos: [scheduled-agent-checks](https://github.com/aarongeorge97/scheduled-agent-checks) and [publish-gate](https://github.com/aarongeorge97/publish-gate). A [paired test](https://github.com/aarongeorge97/dock-calls#is-the-difference-real) for the dock results, a [check for your own rule sheet](https://github.com/aarongeorge97/dock-calls#check-your-own-rule-sheet), and a [mutation score](https://github.com/aarongeorge97/injection-guard/blob/main/docs/mutation.md) for injection-guard that came in below what I expected. [All the changes](log/2026-12-30.md) A final review added two pages: [what was left out, and why](https://aarongeorge97.github.io/writing/what-was-left-out.html) and [what this work shows, and what it does not](https://aarongeorge97.github.io/writing/what-this-shows.html).
<!-- CYCLE:END -->

## Now

<!-- NOW:START -->
| Latest releases | Latest changes |
|---|---|
| [injection-guard v0.1.2](https://github.com/aarongeorge97/injection-guard/releases/tag/v0.1.2) · 18 days ago | **[cc-session-stats](https://github.com/aarongeorge97/cc-session-stats)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 5 days ago |
| [cc-session-stats v0.1.1](https://github.com/aarongeorge97/cc-session-stats/releases/tag/v0.1.1) · 18 days ago | **[claude-code-hooks-guard](https://github.com/aarongeorge97/claude-code-hooks-guard)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 5 days ago |
| [injection-guard v0.1.1](https://github.com/aarongeorge97/injection-guard/releases/tag/v0.1.1) · 18 days ago | **[ops-agent-reference](https://github.com/aarongeorge97/ops-agent-reference)** Dependabot: watch Actions only (this repo has no pip mani… · 5 days ago |
| [agent-eval-harness v0.1.1](https://github.com/aarongeorge97/agent-eval-harness/releases/tag/v0.1.1) · 18 days ago | **[injection-guard](https://github.com/aarongeorge97/injection-guard)** v0.1.2: changelog for the wrap.py fix · 5 days ago |
| [ops-agent-reference v0.1.1](https://github.com/aarongeorge97/ops-agent-reference/releases/tag/v0.1.1) · 18 days ago | **[agent-ops-contract](https://github.com/aarongeorge97/agent-ops-contract)** Supply-chain hardening: pinned actions, Scorecard, CodeQL… · 5 days ago |

<sub>Updated Dec 29, 2026 by a scheduled GitHub Action reading the GitHub API ([script](scripts/now.py)).</sub>
<!-- NOW:END -->
