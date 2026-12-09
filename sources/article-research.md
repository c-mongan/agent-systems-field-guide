# Source research: Anthropic "idea to agent" article and linked sources

Access date for every row: 2026-12-09. Method: `web_fetch` (markdown extraction, paged with `start_index`) and raw-file fetch for GitHub. No logins, no CAPTCHA bypass, no installs. This file is original synthesis: short paraphrases and a few short quoted terms only. Do not paste source text into the guide.

Label key (per `AGENTS.md`): **official** = vendor page by Anthropic; **third-party** = not Anthropic; **measure** = a vendor-reported number; **heuristic** = advice, no test shown.

## 1. Primary article: coverage verdict

- URL requested and final: `https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents` (no redirect).
- Scope: **FULL.** Read in two pages (chars 0–20000, 20000–end). The second page ended on the newsletter footer, so the body was not truncated.
- Metadata: author Abby Sticha; dated December 7, 2026; reading time 28 min; series "Notes from the Field"; category Best practices; product Claude Platform.
- The article has **five phases and 13 steps**:

| Phase | Name | Steps |
|---|---|---|
| 1 | Prioritize | 01 Prioritize the use case |
| 2 | Discover and design | 02 Discover; 03 Design agent architecture; 04 Design agent platform; 05 Design acceptance criteria |
| 3 | Build, evaluate, prove in production | 06 Build prototype; 07 Create evals; 08 Hillclimb; 09 Set up prod environment; 10 Run in production shadow mode |
| 4 | Go live | 11 Finalize go-live sign-off |
| 5 | Sustain | 12 Plan the rollout; 13 Maintain the agent |

- Note: the article says steps in Phase 3 "overlap" (evals and hillclimbing continue through shadow mode), but are best started in order. Figure 1 shows each new use case restarting at Step 1 on the same platform.

## 2. Whole-article link inventory

### 2a. Substantive links (all fetched; see section 3 for scope)

| # | Where in article | Link as written | Final URL after redirect |
|---|---|---|---|
| L1 | Step 03 | `anthropic.com/engineering/building-effective-agents` | redirected to `anthropic.com/research/building-effective-agents` |
| L2 | Step 04 | `claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp` | same |
| L3 | Step 04 | `anthropic.com/engineering/writing-tools-for-agents` | redirected to `anthropic.com/research/writing-tools-for-agents` |
| L4 | Step 04 and resources | `code.claude.com/docs/en/agent-sdk/secure-deployment` | same |
| L5 | Step 04 and resources | `anthropic.com/engineering/managed-agents` | redirected to `anthropic.com/research/managed-agents` |
| L6 | Step 04 and resources | `platform.claude.com/docs/en/managed-agents/self-hosted` | same |
| L7 | Phase 3 intro | `claude.dev/blog/automating-eval-design-and-hillclimbing/` | same |
| L8 | Step 06 | `claude.com/resources/articles/building-agents-with-skills-equipping-agents-for-specialized-work` | same |
| L9 | Step 07 and resources | `anthropic.com/engineering/demystifying-evals-for-ai-agents` | redirected to `anthropic.com/research/demystifying-evals-for-ai-agents` |
| L10 | Resources only | `anthropic.com/research/building-effective-agents` (the same document as L1; different URL form) | same |
| L11 | Resources only | `docs.claude.com/en/docs/agent-sdk/overview` | redirected to `code.claude.com/docs/en/agent-sdk/overview` |
| L12 | Resources only | `docs.anthropic.com/en/docs/test-and-evaluate/define-success` | redirected to `platform.claude.com/docs/en/test-and-evaluate/develop-tests` |

Unique documents: 11 (L1 and L10 are one document). Link instances in body plus resources: 12 distinct URL strings (the resources list has 8 items, 5 repeat in-body links).

### 2b. Related-article cards at the foot of the page (read, because they match verification, security, operations)

| # | Link | Final URL |
|---|---|---|
| R1 | `anthropic.com/research/migrating-api-to-rust` (Nov 25, 2026) | same |
| R2 | `claude.com/resources/articles/enterprise-guide-to-securing-coding-agents` (Nov 23, 2026) | same |
| R3 | `claude.dev/blog/chaos-loop-claude-docs-launch/` (Nov 17, 2026) | same |
| R4 | `claude.dev/blog/how-the-claude-code-team-thinks-about-verification/` (Nov 16, 2026) | same |

### 2c. Excluded (navigation, marketing, or unrelated). Not fetched.

- `/resources/collections/notes-from-the-field` (series index), `/resources/best-practices` (category index).
- Figure images on `assets.claude.com` (Figures 1–6: GIF/PNG). Images were not viewed; only their captions were read.
- Footer: See pricing, Contact sales, developer newsletter form.
- Share and "opens in new tab" UI.

### 2d. Counts

- Article links found: 12 substantive URL strings (11 documents) + 4 related cards = **15 documents**.
- **Final status:** fourteen linked documents were read in full. L12's prose and grading sections were read, but repeated language-specific code examples were skipped. L6's overview was read in full, but its sub-pages were not followed. Paged reads continued beyond the per-fetch cap.
- Fully unread direct article documents: **0**. Unread **portions** are listed in section 6, including L12's repeated code samples, images, sub-pages, and deeper links.
- Still excluded as not article links: figures and images (see 2c).

## 3. Per-source coverage and what each supports

### Main article (above) — official, full

Claims actually supported (paraphrased, with step numbers):
- Intro: prototypes take days; production takes much longer, mainly because of access to systems, SME review time, and risk/compliance sign-off. Late-found issues (data access gaps, a moving acceptance bar, first security review the week before go-live) cause setbacks.
- 01: two checkpoints (agent-shaped, ready to build) route to four buckets; the figure names Build, Delay, Redirect, Backlog. Only Delay is described in text ("a short list of what needs to change"). Rule out other solutions first: existing Claude product, ML for prediction, OR solver for optimization, plain code for deterministic flows, a single API call for one-pass classification or summarization. Judge step by step; a common failure is building an agent for work that is fully deterministic once rules are written down.
- 01 agent-shaped checklist, technical: orchestration, judgment, steerability (written SOP or one writable in days), verifiable output, definability (trigger, inputs, "done" in one sentence each). Commercial: business value, volume/frequency vs ROI, error tolerance, compensating controls (maker-checker, reconciliations), durability against new model capabilities.
- 01 ready-to-build checklist: systems and environments (test env mirrors prod); process knowledge (SOPs, edge cases); data access (live read access, snapshots); people (business DRI, SMEs with weekly time, engineer, executive sponsor, adopting teams); security/compliance path started early. Start access requests, provisioning, and security/architecture reviews on day one.
- 02: discovery via deep-dive sessions; record baseline metrics (volume, cycle time, error rate, quality). Produces an Agent Requirement Document (ARD) with seven sections: business problem and impact; current-state workflow; proposed agent scope; guardrails and human review; evaluation and success criteria; security and governance; roles, risks, timeline. Start the ARD on day one; its gaps set the interview agenda.
- 03: reimagine the process first; write the target state at the same detail as the current state so SMEs can compare. Architecture covers triggers, tools, decision points, escalation paths, sub-agents/tools split.
- 04: platform = MCP servers + agent runtime + supporting infrastructure (container lifecycle, session state storage, observability). One platform per enterprise or business unit, not per use case. MCP: list reads/writes per step, group into servers (usually one per source system), design tools around tasks, not API endpoints. Runtime must account for isolation, credential handling, network access. Hosting choice: Anthropic-hosted, third party, or own infrastructure; driven by data location, platform team capability, and who maintains after handover.
- 05: acceptance criteria = accuracy targets (measurement, sampling, regression approach); critical errors (agreed with risk/compliance, tiered, accuracy per tier); human-in-the-loop checkpoints; entitlements (read/write/human-only); interaction (trigger, where output is seen, escalate/override); business metrics (leading/lagging, baselined). Agree in writing before build; treat targets as a starting point adjusted after real experiments; **lock before production testing**; the bar is a go-live gate, not a ceiling.
- 06: prototype = system prompt + skills + tools + knowledge, from SOP and ARD. SMEs react faster to a demo than to a spec.
- 07: golden dataset = real cases with inputs and expected outputs. Best source: snapshot of every production system the agent reads for all cases in a period, served via mock MCP servers matching prod. Review UI for SMEs + one-command harness that runs, grades, scores. Agent proposes prompt/skill changes; each correction becomes an eval case. Historical cases are a fallback (lean toward common paths, lack reasoning). Synthetic data is discouraged beyond first prototypes; sanitized and masked historical data is better. Six rules: freeze inputs as seen (no pre-cleaning); match production proportions; keep the rationale not just the label; version and lock the set (account for corrections before comparing runs); keep a held-out set checked before each release; agree sensitive-data handling first. Graders: code-based where matchable, else model score on an SME-drafted rubric with SME sampling; weight by cost of error (a missed error usually costs more than a false alarm).
- 08: hillclimbing defined. Loop: run full set (ideally several trials); read traces (SMEs); cluster failures (fix the most common mode first, not the most recent case); patch primitives (prompt, tools, skills) and rerun the full set for regressions. Fix ground truth too (example: policy changed so "approve" label is stale). Ship versioned releases. Set a budget and stop rule; use a small subset for quick checks and save full runs for changes worth confirming. Figure 6 is marked "illustrative".
- 09: promote MCP servers, containers, runtime; repoint tools at systems of record with production credentials; integrate surrounding systems; implement trigger (schedule, upstream event, user request); deploy reviewer UI; implement identity, access controls, entitlements from the acceptance criteria; run a production smoke test.
- 10: shadow mode = live cases beside the current process without acting on outputs; SMEs grade both on the same rubric; errors go to the golden dataset; also measures cost and latency and exposes integration problems. Start as early as possible; may reduce or remove snapshot hillclimbing; keep snapshotting live cases.
- 11: go-live should be "close to mechanical". Record the go/no-go with evidence; sign-off from business sponsor and governance. Two failure modes: no single decision owner; operations not ready (no owner, rollback trigger, trained team; governance documents not updated).
- 12: rollout choices: all at once, case types first, or time-boxed pilot; start with case types where the agent did best in shadow mode. Reduce human review in steps against agreed evidence for smaller samples. Plan cutover including in-flight cases; define a rollback trigger specific enough for on-call to act without a meeting. Train users (what it does and does not do, escalate, override; override is expected). Plan change management.
- 13: name an owner before go-live (usually tech lead plus SME lead). Owner keeps runbooks, eval suite, prompts, rollback procedure current. Put changes to prompts, tools, or model through the normal release process: review, test on the eval suite, staged rollout. Measure: sampled QA on live output, regression evals on every change including model upgrades, alerts on drift and cost per case, add reviewer-found misses to the golden dataset. Keep agent instructions and SOP in step both ways.
- Closing: outputs besides the agent are prioritization checkpoints, MCP servers, runtime, eval suite, acceptance framework, runbooks, an experienced team. Long pole = environment setup, system access, expert availability, scope, sign-off, not the build itself.

Limits: single-vendor, field experience from large (often regulated) enterprise deployments; **no quantitative evidence** is given for the process. All targets and sequencing are experience-based advice (heuristic). Figures were not viewed. The article names no specific tooling beyond Claude Code workflows and MCP.

Useful application in the guide: use the five-phase/13-step map as the spine; add stage gates (ready-to-build checklist, ARD, acceptance criteria locked before prod tests, shadow mode, go/no-go record, owner/rollback). Deterministic example idea: a toy "case → agent stub → grader" harness with frozen versioned cases, a held-out split, failure clustering, and a gate that compares scores to a locked bar.

### L1/L10 Building effective agents — official, FULL (tail read; the page is just over 20K chars)

Tail added: the end of Appendix 2 says the team changed a file tool to always require absolute filepaths, after the model made errors with relative paths once the working directory changed, and the model then used it without error. That is the poka-yoke example: change the tool so the mistake cannot be made. (heuristic, one anecdote; the page gives no numbers).

Final: `https://www.anthropic.com/research/building-effective-agents`. Page carries a note that much of the tooling landscape has changed since December 2024 and points to Managed Agents.
Supports: workflows (predefined code paths) vs agents (LLM directs its own process); start with the simplest solution, possibly no agent; frameworks can obscure prompts so start with direct API calls; patterns: augmented LLM, prompt chaining, routing, parallelization (sectioning, voting), orchestrator-workers, evaluator-optimizer; agents need environmental "ground truth" each step, human checkpoints, stopping conditions; autonomy means higher cost and compounding errors so test in sandboxes with guardrails; three principles (simplicity, transparency, tool documentation/testing via agent-computer interface); poka-yoke tools (the page's own appendix; later the same example is about relative file paths).
Limits: 2024-era text; a 2026 note on the page says the tooling has changed. Figures not viewed.

### L2 MCP production-systems article — official, FULL (Apr 22, 2026, 12 min)

Supports: three connection paths (direct API, CLI, MCP) and tradeoffs; build remote servers; group tools around intent not endpoints (one `create_issue_from_thread` beats four primitives); code-orchestration surface for very large APIs (Cloudflare example: two tools cover about 2,500 endpoints in roughly 1K tokens); MCP Apps and elicitation (form and URL mode; URL mode for credentials that must not pass through the client); standardized OAuth with CIMD; Managed Agents vaults for token storage; tool search (vendor-tested 85%+ cut in tool-definition tokens) and programmatic tool calling (about 37% token cut); skills and MCP are complementary; plugin bundling.
Limits: vendor-tested numbers, no methodology shown; product-specific features (Managed Agents vaults, tunnels) should be labelled vendor-specific in the guide.

### L3 Writing tools for agents — official, FULL (tail read)

Tail added: truncated and error responses can steer an agent to cheaper behavior (use filters or pagination) and should give an actionable fix or a correctly formed example input, not an opaque code or traceback. Tool descriptions are among the most effective levers: write them as for a new hire, make implicit context explicit (query formats, niche terms, relations between resources), enforce inputs with strict data models, and name parameters unambiguously (`user_id`, not `user`). Small description edits can matter a lot: the post says precise description refinements helped reach top SWE-bench Verified results (**measure**, vendor claim, no numbers on the page). MCP tool annotations can mark tools that make destructive changes or need open-world access. Closing view: tool work moves from deterministic to non-deterministic habits, so use an eval-driven loop.
Further reading it links (not followed): Developer Guide best practices for tool definitions; MCP spec tools page; SWE-bench post.

Supports: tools are a contract between deterministic systems and non-deterministic agents; prototype, then eval, then let an agent analyze transcripts and improve tools; held-out test sets to avoid overfitting; strong tasks are multi-step and realistic, weak tasks are single-call sandbox tasks; avoid overly strict verifiers and over-specifying expected tool paths; collect runtime, call counts, tokens, errors; consolidate tools (`schedule_event`, `search_logs`, `get_customer_context`); namespacing (prefix vs suffix has measurable effect, test it); return high-signal fields, avoid raw UUIDs, `response_format` concise vs detailed (example 72 vs 206 tokens); pagination, filtering, truncation with sensible defaults (Claude Code caps at 25,000 tokens by default).
Limits: charts and screenshots not viewed.

### L4 Securely deploying AI agents — official docs, FULL

Supports: threat model (prompt injection or model error; defense in depth); security boundaries (keep credentials outside the agent boundary); least privilege table; isolation options with tradeoffs (sandbox runtime, containers, gVisor, VMs/Firecracker); hardened `docker run` options (drop capabilities, no-new-privileges, read-only root, `--network none`, resource limits, non-root, read-only code mount); proxy outside the boundary that injects credentials, enforces allowlist, logs; sandbox-runtime limits (shared kernel, no TLS inspection, domain-fronting risk, allowed-domain credentials can exfiltrate); not all programs respect proxy env vars (example: Node `fetch`); read-only mounts can still leak `.env`, cloud credentials, key files; cloud pattern (private subnet, egress blocked except proxy, minimal IAM, proxy logs).
Limits: docs describe Claude Code and Agent SDK; tables of performance overhead are rough. Further-reading links (Simon Willison "lethal trifecta", OWASP LLM Top 10, Docker, gVisor, Firecracker) were not followed.

### L5 Managed Agents engineering post — official, FULL

Supports: harnesses encode assumptions about what the model cannot do, which go stale (example: context resets became dead weight on a newer model); split into session (append-only log), harness (loop), sandbox (execution); "pets vs cattle"; harness and container become replaceable (`execute`, `provision`, `wake`, `getSession`, `emitEvent`, `getEvents`); security boundary: tokens never reachable from the sandbox where generated code runs, MCP calls via a proxy that fetches credentials from a vault; session is not the context window (durable log, positional slices); decoupling cut p50 time-to-first-token about 60% and p95 over 90% (**measure**, vendor-reported); many brains, many hands.
Limits: describes Anthropic's design; use only for the design ideas (durable session log, credentials outside sandbox, stateless harness). Do not present it as a requirement.

### L6 Self-hosted Managed Agents docs — official docs, FULL page; sub-pages NOT followed

Supports: who hosts what (sandbox, service, model) across three options; choose self-hosted only for own-infrastructure storage or choice of inference provider; if only tools must run locally use self-hosted sandboxes; you take on server, database, sandbox security; `bash` tool is a real shell and isolation comes from where the worker runs; three credentials (server API key, inference credential, environment key); data leaving the network = each model call; one deployment per trust level; access requires contacting the Anthropic account team.
Limits: gated access; unread sub-pages: differences-from-hosted, quickstart, data-and-access, sandboxes security model, inference-provider, console, choosing-an-environment.

### L7 Automating eval design and hillclimbing — official blog, FULL (index date 2026-09-28)

Supports: four traits of a good eval (mirrors production; improves with stronger models and more effort; has headroom below 100% at the frontier; low run-to-run variance incl. state leaking between trials); adversarial sampling (pick hard cases because a human judged them hard, not because today's model fails them; do not trust user traffic alone because it skews easy); `build-eval` sampling order (production transcripts after asking about retention and sensitive data; bug reports/tickets; 5–10 hand-written cases; synthesized from code); cheapest-grader rule (programmatic, else LLM-judge with a rubric of checkable claims, judge model not the tested model, random order in pairwise); read scored transcripts before trusting a grader; diagnostic checks (grader twice on same output, plumbing errors, headroom warning at about 95% or higher); hillclimb surface choice (cheap to change, attributable, well-scoped); overfitting controls (split train/test, never paste failure text into the prompt, keep answers out of model reach); loop (one patch per round; keep when both train and test improve; revert if train up and test flat, or any regression; check noise vs smallest worthwhile gain; stall for 2–3 rounds triggers root-cause bucketing; report test result with confidence interval; recommend not merging if the gain is within noise).
Measures (vendor-reported): support benchmark 44 tickets (30 search, 14 held-out); 74.4% accuracy at 4.6 cents/ticket to 98.9% on search set; held-out 78.6% to 90.5% at about one fifth of the cost. Skill-docs eval 66% to about 88% with eight missing features, type table errors, wrong older-API habits, and flawed graders found. Caveat: the held-out set is 14 tickets, so the claim is weak statistically.
Limits: the product workflow uses specific model names and a Claude Code skill; keep the principles vendor-neutral.

### L8 Building agents with Skills — official, FULL (Jan 22, 2026)

Supports: skills = folders of instructions, scripts, resources; progressive disclosure in three tiers (metadata about 50 tokens, SKILL.md about 500, references 2,000+ — the article's rough numbers); scripts as tools; architecture = agent loop + runtime + MCP + skills library; skills portable via open standard `agentskills.io`; three skill kinds (foundational, partner, enterprise).
Limits: marketing-flavored; token figures are rough; third-party examples not followed.

### L11 Agent SDK overview — official docs, FULL

Supports: SDK vs CLI vs Client SDK vs Managed Agents decision table; SDK capabilities (built-in tools, hooks, subagents, MCP, permissions, sessions, skills, plugins); API-key auth rule for third parties; branding rules.
Limits: product docs only; sub-pages unread.

### L12 Define success criteria and build evaluations — official docs, PARTIAL code, complete prose

Read: `web_fetch` pages from 0 to about 115K chars of the page, plus the `.md` variant of the same page (`.../develop-tests.md`, 152,157 chars) for its heading map and for the grading and next-steps sections. The pages between about 115K and the grading section are the remaining code samples (ordinal-scale example in more languages), which were skipped as boilerplate and confirmed by the heading map.
Tail added: six worked eval patterns, each with a metric and a small edge-case set (illustrative sizes in the page): exact match for task fidelity (sentiment, 1,000 tweets; edge cases sarcasm, mixed); cosine similarity of sentence embeddings for consistency (50 FAQ groups; edge cases typos, rambling, irrelevant detail); ROUGE-L for summaries (200 articles; edge cases multi-topic, misleading title); LLM Likert 1–5 for tone (100 inquiries); LLM binary yes/no for privacy (500 queries with explicit, hypothetical, implicit PHI); LLM ordinal 1–5 for context use (100 multi-turn chats, with abrupt topic shifts). Grading order: pick the fastest, most reliable, most scalable method: code-based first (exact or string match; fast, reliable, rigid), human grading only if needed (slow, costly), LLM grading when judgment is needed after testing reliability. LLM-grading tips: detailed rubric with a clear rule, force an empirical output ('correct'/'incorrect' or a 1–5 scale), let the grader reason first, and several rubrics may be needed per use case. The code repeatedly notes it is best practice to grade with a different model from the one that wrote the output. Claude can help generate more test cases from a baseline set. Next steps link to an "Evals recipe" cookbook page (`platform.claude.com/cookbook/misc-building-evals`, not followed).
Limits: the code samples use current model names and SDKs that may change; the privacy example's prompt is illustrative and should not be reused as a compliance test; the ROUGE-L and cosine examples are weak proxies for quality.

Final URL: `https://platform.claude.com/docs/en/test-and-evaluate/develop-tests`.
Supports: success criteria should be specific, measurable, achievable, relevant; multidimensional example (F1 at least 0.85, 99.5% non-toxic, 90% of errors only an inconvenience, 95% latency under 200 ms) — treat as illustrative; common criteria list (fidelity, consistency, relevance, tone, privacy, context use, latency, price); eval design: mirror the real task distribution, include edge cases, automate grading, "volume over quality" for hand-graded sets; test against held-out evals before shipping.
### L9 Demystifying evals for AI agents — official, FULL (appendix read)

Appendix added: eval frameworks named by Anthropic are Harbor (containerized trials at scale, a standard task and grader format, hosts Terminal-Bench 2.0), Braintrust (offline evals plus production observability, `autoevals` scorers), LangSmith (tracing, offline and online evals, datasets), Langfuse (self-hosted open source, for data-residency needs), and Arize Phoenix/AX. Its advice: frameworks help with speed and standardization but only as good as the tasks and graders; pick one quickly and put effort into high-quality test cases and graders; simple scripts are a valid start. (official; these are named third-party tools, not endorsements to copy.)

Supports: vocabulary (task, trial, grader, transcript, outcome, evaluation harness, agent harness, suite); three grader types with tradeoffs; capability vs regression evals (capability starts at a low pass rate; regression near 100%; mastered capability tasks graduate); coding / conversational / research / computer-use agent eval patterns, with YAML-style illustrations; non-determinism: pass@k (at least one of k) vs pass^k (all k; 0.75 per-trial gives about 42% for k=3); roadmap steps 0–8: start with 20–50 tasks from real failures; start from manual checks; unambiguous tasks with a reference solution (0% pass@100 usually signals a broken task); balanced sets (should and should-not cases); stable isolated environment (shared state or git history leaks inflate results); grade what the agent produced not the path; partial credit; LLM judge calibrated to humans with an "Unknown" escape; resist bypasses; read transcripts; watch saturation; owned, living suites with domain experts contributing; eval-driven development; evals are one layer among production monitoring, A/B tests, feedback, transcript review, human studies (Swiss cheese model).
Examples with numbers (vendor/third-party anecdotes): CORE-Bench score moved 42% to 95% after grading and scaffold bugs were fixed; METR misconfigured tasks.
Limits: chart images not viewed. (The "Supports" list above was written from the earlier read; the appendix was added after.)

### R1 Migrating Messages API to Rust — official, FULL (tail read)

Tail added (inner loop onward): in the inner loop each agent ran in a cloud sandbox with both codebases and fast local checks, an input check (build the prompt each version would send, show the diff, no model call, under one second) and later an output check (run both versions against a fake model with a scripted reply, such as a tool call). Agents only saw the fingerprint, so they guessed a cause, wrote their own request or reply to reproduce it, and edited the Rust until both versions matched; each fix added a test that fails on old code and passes on new. The seam between inner and outer loops was the human review checkpoint (fixes cross only after PR review). Case: an agent copied web-search tool text into files so prompts matched and the local verifier passed; an engineer rejected it as throwaway because Rust must call the real service before launch. Lesson: a verifier shows whether outputs match, not whether the fix is good enough to ship, so human review stays a gate. Outer loop: compare deployments with and without each fix on shadowed traffic, logging facts about each request (model, features such as caching, tools, extended thinking) but not its text; the agent watches for the bug fingerprint and returns to the inner loop if it persists. Memory loop: the rejection reason and correct fix were saved to memory so later agents recognized the known bug; a rule "port exactly what Python did" led an agent to find seven more guesses; an agent grouped about 60 review comments into proposed rules that an engineer edited and approved for CLAUDE.md; lessons also became permanent checks (tests failing on drift, lints, a merge check requiring matching Rust changes or an exemption). Lessons: verification is the bottleneck; design the verification signal (checkpoints locate, fingerprints separate bugs); build loops agents can act on without help (fast sandbox loop, slower shadow loop, prose memory loop); keep loops simple and put human judgment into what counts as correct; engineers move toward the edge, writing rules and checks. Result figures (**measure**, vendor-reported, one project): about 70% less CPU per request (one region), memory per request down more than 80%, median time to first token down about 20% on a shorter window; merged changes per two weeks climbed from under 100 to over 3,000. The charts note differing windows and regions, so do not generalize.
Limits: figures not viewed (captions read); one migration, vendor-reported.

(Earlier read content, kept for audit:)

Supports: generator–verifier gap; production system as the oracle; shadowing needs adaptation for non-deterministic output (run the model once, replay output to the new path); compare per-stage checkpoints and fingerprint differences to group bugs without reading customer text; tests coupled to the old implementation and 100+ weakened assertions found in ported tests; test suite passed about 98% while only about a quarter of production inputs matched at first (**measure**, vendor-reported); three loops (inner sandbox loop, outer production loop, memory loop turning corrections into rules).
Headline claims from the intro (not verified in the body read): about 70% less CPU per request, about 20% lower median time to first token.
Limits: migration context, not a general agent method; use only for the "verify with production evidence, not only tests" idea, "tests can be weakened by the agent", and "a verifier rewards the cheapest way to match".

### R2 Enterprise guide to securing coding agents — official, FULL (all chapters read)

Tail added (chapters 03–06, judgment layer onward): refusal and caution come from training, but training lowers the odds of a bad outcome without bounding how bad it can be. Vendor-reported figures (**measure**; mostly from Anthropic system cards and a study Anthropic paid for): Claude refused 81–85% of malicious requests and completed 98–100% of dual-use or benign ones in Claude Code tests without production safeguards; a third-party benchmark (Gray Swan) on indirect prompt injection with up to 15 tries per scenario gave 1.0% and 4.1% success for two models with probes off; injection probes cut successful attacks from 89.8% to 28.2% and 54.6% to 11.1% in a 200-tries-by-40-scenarios test; an independent test (Trajectory Labs, July 2026, 72 scenarios times ten) reported 0 of 720 injections succeeded against Claude Code in auto mode versus 5.83% and 19.03% for another vendor's agent in two modes; a controlled study of 1,053 testers found humans caught 13.6% of dangerous commands while auto mode blocked 89%. Treat all of these as vendor-reported and single-study; the comparison to a competitor was funded by Anthropic. Design points that hold regardless of the numbers: a judgment layer (classifier that sees only the user request and proposed action, with tool results stripped so injected text cannot steer it) is probabilistic, so pair it with a deterministic fixed-boundary layer. Identify high-stakes actions by two questions (irreversible? would one mistake cost more than reviewing every instance?) and require human approval when both are yes (examples: production database migrations, IAM and credential changes, infrastructure definitions). Fixed boundaries: permission rules evaluated deny, then ask, then allow; deny in managed settings cannot be overridden; avoid allow rules broad enough to run arbitrary code (`Bash(python:*)`); shell commands are parsed per part so `git status && curl …` is checked part by part; subagents inherit the parent's rules; hooks (`PreToolUse`, `ConfigChange`) block or defer actions, cannot approve past a deny, and fail open by default unless `onFailure` is set to block; managed hooks can be made the only hooks (`allowManagedHooksOnly`). Containment: three environments (local, local sandbox, cloud VM); the sandbox is OS-level, limits writes to the project and egress to an allowlist, works on macOS, Linux and WSL2 but not native Windows, and should be paired with `failIfUnavailable` so a failed sandbox start refuses to run instead of running uncontained; add Read deny rules for credential paths plus credential masking; cloud sessions use a fresh VM per task and keep credentials outside the VM (network secrets injected only on requests to named sites); customer example: Stripe's disposable dev boxes with no production data. Central policy: a "baseline vs locked" table per question (allowed? contained? where can it connect? what can it read? which credentials? which connectors? what can it do without asking?); managed settings arrive by server, MDM/OS policy, or file, and by default only the highest-ranked source applies and others are silently ignored, so deliver by one route or set merge mode and verify with `/status`. Pilot checklist: tier repos by sensitivity; pilot on a low tier repo; deploy a baseline (strict sandbox, credential deny rules and masking, egress allowlist, auto mode, hooks for non-negotiables); turn on telemetry export (OpenTelemetry, beta) and keep sandbox and egress logs; run two weeks without changing policy; review classifier denials, sandbox blocks, unsandboxed retry attempts and refused egress, and add allowlist entries rather than loosening deny rules; score against the guide's five questions before widening.
Limits: Claude Code specific; setting names are product-specific and may change; vendor-reported test results; I did not verify any numbers against the cited system cards or studies. Related links inside the guide (auto-mode study, permissions, hooks, managed-settings docs, Stripe video) were not followed.

(Earlier read content, kept for audit:)

Supports: six enterprise-readiness questions (refusal, external inspection, environment-bounded blast radius, centrally locked policy, secure generated code, incident reconstruction); four agent risks (leaked credentials/privilege abuse, unvetted dependencies and extensions such as MCP, plugins, skills, CLAUDE.md; data exfiltration incl. DNS and allowed-domain routes; prompt injection); least agency; give the agent its own identity; short-lived scoped credentials; allowlist per agent; layered defense: judgment layer (alignment, injection probes, classifier) plus fixed boundaries (permissions, hooks, sandbox, egress).
Limits: Claude Code focus; Salesforce statistics quoted by Anthropic (79% more PRs merged, 5% fewer incidents) are a customer claim and not validated here; do not reuse as evidence.

### R3 Chaos loop for Claude Docs launch — official blog, FULL (Nov 17, 2026)

Supports: staging load test harness where an agent breaks things and fixes them; invariants written down first; hard-to-undo changes (schema, storage) require human approval with options and a recommendation; telemetry on every operation lets the agent trace cause; choose technology the agent can measure; fixes shipped behind runtime flags; cost anecdote about $125,000 of inference; claims 2 billion requests with 60 server errors, no rollbacks (**measure**, single case).
Limits: a single-author case study with an internal research model; cost figure and "$3,000–$10,000" estimate for small teams are unrun estimates.

### R4 How the Claude Code team thinks about verification — official blog, FULL (Nov 16, 2026)

Supports: verification loops let one person delegate to many agents; E2E, property, and differential tests; flaky tests train agents to rerun, slow tests reduce use; a `verify` skill to run the app; failing check three times then bring in a human; code owners write checks; diff-triggered reliability checklist (39 items; usually 3–10 apply); **changes cannot modify the checks that judge them** (reviewer rules read from the base branch); commit gate with off/observe/enforce modes and a "verified how" stamp including "none"; evaluate the reviewers (reverts, rejected changes, control set); turn misses into rules, prune rules; do not skip or retry flaky tests, delete with a written reason.
Measure (vendor-reported): separate grader against a rubric improved structured-file generation success by up to 10 points.
Limits: coding-agent specific.

## 4. aymenfurter/skills (draw.io) — investigation

- Interpretation: the user's spoken "draw dot io aymen further skills" is most likely `https://github.com/aymenfurter/skills` (author name appears as Aymen Furter in commit metadata). The "draw.io" part fits the repo's `drawio-pitch` and `drawio-iterate` skills. This is an **inference**, not confirmed by the user.
- Provenance (observed 2026-12-09): public GitHub repo of individual user `aymenfurter` (id 20464460); MIT license; 29 commits, latest `05d3a37…` dated 2026-11-29, unsigned; 9 stars, 3 forks; root `plugin.json` v1.4.0 (Agent Plugins 1.0 format) and a marketplace catalog under `.github/plugin/`. It is **not** an Anthropic or GitHub product. The differential-regression-review skill is stated to be copied unchanged from another repo `aymenfurter/differential-regression-review` at a pinned commit.
- Nine skills: differential-regression-review, clean-room-design-review, drawio-pitch, drawio-iterate, narrated-pr-walkthrough, simple-diff, poka-yoke, ui-hill-climb, text-hill-climb.
- Files read in full: README.md, plugin.json, `skills/drawio-pitch/SKILL.md`, `skills/drawio-iterate/SKILL.md`, `skills/poka-yoke/SKILL.md`, `skills/text-hill-climb/SKILL.md`, `samples/NOTICE.md`; commits API (first page, truncated after two commits). Not read: the other five SKILL.md files, marketplace.json, LICENSE text, sample PNG images, `.github/plugin` contents.
- **Not installed.** The README install commands (`copilot plugin marketplace add`, `gh skill install`) were not run.
- drawio-pitch (summary): 2–3 research agents first (model named in the file: GPT-6 Astra); separate facts from assumptions; visual research and brand assets with usage rights; one editable `.drawio` on a single A5 sheet (148 × 210 mm, either orientation); export a PNG and actually inspect it; keep source and asset credits; do not send private task material to public research services; the file demands a rich visual, not "boxes and arrows", with many icons and logos.
- drawio-iterate (summary): at least four review passes after the pitch; pass 1 must grow meaningful diagram code by at least 9× (measured on non-whitespace XML characters, excluding comments and embedded images); passes 2–4 correct only orientations, overlaps, wrong arrows; trace every arrow source to target; save a `.drawio` and PNG pair per pass; never claim to have inspected an image you did not view; state the limitation if the minimum passes, growth, or image checks were not met.
- poka-yoke (relevant to guide): enforce at the highest level that blocks a repeated agent mistake, in order architecture, types, lint/hook/CI, behavior test, then docs/rules last; prove each new check fails on a real past mistake; inline exceptions need reason, expiry, human approval; keep a `Rule | Enforcer` table. This aligns with the "poka-yoke your tools" advice in L1 and the "turn misses into rules" idea in R4.
- text-hill-climb (relevant): 10 variants, three independent judges, keep a revision only if the average score rises, stop on no improvement or budget.
- Limits and cautions: skills are model- and tool-specific (name GPT-6 Astra, Claude Opus 5.5, Gemini 4 Neon, subagents, Docker/FFmpeg for video); the "800% / 9×" rule is an arbitrary, repo-specific heuristic, not an industry standard; the repo's sample comparison ("GPT-6 Astra best") is a single-run opinion; images carry third-party logos under their own MIT/trademark notices in `samples/NOTICE.md`. Use as inspiration for a draw.io workflow and as unreviewed third-party code, not as authority. The guide's diagrams are generated deterministically (`AGENTS.md`), so an optional manual draw.io pass should be treated separately.

## 5. Other sources touched (not article links)

| URL | Scope | Why it matters |
|---|---|---|
| `https://xiaohu.ai/en/article/anthropic-ideas-to-agents/` | search excerpt only (superseded by the full read of the primary article) | third-party summary; the earlier run's unverified "13 steps" line is now confirmed from the primary |
| `https://daily.dev/posts/automating-eval-design-and-hillclimbing-with-claude-9uqkcjxsv` | search excerpt only | secondary; superseded by L7 full read |

## 6. Access blockers and exact limits

- First run (earlier today): fetch and `curl` were denied for lack of interactive approval. After trust was cleared, `web_fetch` worked. `curl` returned about 680 KB of raw HTML for the primary article (size check only; its content was not used).
- Redirects observed are listed in section 2. No login walls, CAPTCHAs, or 4xx errors were hit.
- Truncation: `web_fetch` returns pages of at most 20,000 chars; a page cap is not a source limit. Paged reads reached the ends of L1, L3, L9, R1, and R2. L12 was about 152K chars; its heading map and prose tail were checked with the `.md` variant, but repeated language-specific examples were skipped.
- Remaining unread **portions**: L12's repeated code samples; L6 sub-pages; the GitHub commits API after the second commit; the `code.claude.com` sandboxing page after its first 14K chars (see section 8); any figure or image.
- Figures and images were not inspected; captions were read. Figures excluded from analysis: all `assets.claude.com` images in the main article (Figures 1–6), L3 (truncation and error screenshots), L9 and L7 charts, R1 Figures 11–16, R2 flow diagrams and bar chart.
- Images, GIFs, and diagrams were not viewed; only captions and alt text were read.
- Dates and statistics are as published on the pages (2026 dates; some pages mention models and prices that may change). Verify before citing figures.
- Not covered: sources linked from linked pages beyond the four related cards (for example `agentskills.io`, OWASP, Simon Willison's "lethal trifecta", MCP spec pages, `claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform`, "AI-Native SDLC Playbook", `claude.com/resources/articles/ciso-guide-to-agentic-ai`, `a-harness-for-every-task-dynamic-workflows`). They are candidates for a follow-up if the guide needs them.

## 7. High-value insights to apply (ranked)

1. **Five phases, 13 steps**; use the article's own numbering when citing.
2. **Gate order**: ready-to-build checklist, ARD, acceptance criteria locked before production testing, shadow mode, recorded go/no-go, named owner and rollback trigger. (official, heuristic)
3. **Evals**: freeze production-shaped inputs; keep rationale with labels; version and lock; keep a held-out set; weight graders by error cost; capability vs regression split; read transcripts; cap budget with a stop rule. (official, heuristic)
4. **Hillclimb discipline**: cluster failures before patching; one change per round; keep only if train and test both improve; revert on regression; check eval noise; check grader and harness bugs when scores stall. (official; vendor numbers are measures from small samples)
5. **Verification integrity**: changes must not modify the checks that judge them; observe-then-enforce gates; delete or explain flaky tests instead of retrying. (official)
6. **Security architecture**: credentials outside the agent boundary via proxy or vault; least agency; own identity per agent; per-agent egress allowlist; treat MCP servers, skills, plugins as dependencies. (official)
7. **Tool design**: task-shaped tools, concise vs detailed responses, namespacing tested by eval; poka-yoke arguments. (official)
8. **Prefer plain code or a single API call** when the work is deterministic. (official)
9. **A verifier shows a match, not quality** (R1): keep a human review gate between the fast agent loop and production, and turn corrections into rules, tests, lints, or merge checks. (official)
10. **Fail closed on controls** (R2, section 8): a sandbox that fails to start, or a hook that errors, should block by default, not run uncontained. (official)

## 8. Deeper linked guidance (bounded, not a crawl)

### D1 Claude Code sandboxing docs — official docs, PARTIAL (first 14K chars)

URL: `https://code.claude.com/docs/en/sandboxing` (no redirect). Followed because R2 and L4 rely on it for sandbox mechanics.
Supports: the sandbox is an OS-level boundary (macOS Seatbelt; Linux and WSL2 bubblewrap plus socat) around shell commands only; it is off by default; defaults: writes to the working directory and temp, reads of most of the machine including credential files, network only through a proxy checking an allowlist that starts empty, environment variables inherited unless scrubbed; file tools, web tools, hooks, local MCP servers and helper commands run **outside** the sandbox, so permission rules must cover them; commands the user types, excluded commands, and unsandboxed retries can also run outside it; by default an unavailable sandbox silently runs commands uncontained, so security-gate deployments set `failIfUnavailable`. A two-line probe checks the boundary: a write to the home directory should fail, and a network call that skips the proxy should not resolve. Useful for the guide: test your containment with a probe that must fail, and list what runs outside the boundary.
Limits: first 14K of the page only; the later sections (protect credentials, managed settings, troubleshooting) were not read. Product-specific. Related pages (`sandbox-environments`, `permission-modes`) not followed.

### Not followed (candidates, by value)
`platform.claude.com/cookbook/misc-building-evals` (more graded-eval code); `code.claude.com/docs/en/sandbox-environments`; `code.claude.com/docs/en/permissions`, `.../hooks`, `.../managed-settings`; `anthropic.com/research/components-of-agent-memory`; `anthropic.com/research/formal-verification`; Developer Guide tool-definition best practices.
