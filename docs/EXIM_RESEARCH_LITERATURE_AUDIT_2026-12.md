# Conduct a rigorous literature review and research-design audit for the user's…

**Question:** Conduct a rigorous literature review and research-design audit for the user's GitHub flagship project "EXIM-AI-Evidence-Gated-Autonomy" (public repository Hafiz-IIT/EXIM-AI-Evidence-Gated-Autonomy). The current project uses synthetic evidence-gated document workflow benchmarks and claims that its plausible contribution is a controlled empirical study of cross-layer composition failures: source dependence, retrieval/verifier/human error correlation, signer/catalog trust, authorization-to-execution binding, and human escalation capacity/cost. The repository itself explicitly says real customs data, production deployment, external frontier-model evaluation, and human-subject validation have NOT been established; manuscript is not ready for arXiv. The user wants real data, real APIs/connectors, production-oriented implementation, reproducible and defensible research, and credible arXiv preparation—not README polish or invented results.

Tasks, in order:
1) Independently identify the closest prior work (2020-2026) on evidence-carrying agents, tool/action authorization, approval-execution binding, provenance/attestation, retrieval-augmented verification, correlated/common-cause failures in multi-agent or human-AI workflows, automation bias, human escalation queues, and safety assurance cases. Verify whether cited works such as Open Agent Passport, Intent-Governed Tool Authorization, Approval Laundering, evidence-carrying multimodal agents, deterministic runtime enforcement, trust-aware orchestration, and cryptographically verifiable authorization exist and accurately characterize them. Include foundational earlier work and papers that challenge the proposed gap.
2) Map exact overlap, threat models, guarantees, metrics, empirical methods, and limitations. State whether a genuinely novel contribution remains, and if so formulate a narrow research question and falsifiable hypotheses. If not, recommend a pivot rather than invent novelty.
3) Identify genuine public, downloadable, legally reusable datasets and documented APIs relevant to trade documents, customs declarations, shipping/logistics, freight/port operations, document OCR/layout, source provenance, and human verification. Prefer primary official sources (UN Comtrade, UNCTAD, World Bank, WTO, Indian government open-data/ICEGATE where public, port authority data, public customs datasets) and real operational documents only where public licensing permits. For each source provide exact URL/API, fields/granularity, license/terms, access/key requirements, update cadence, and how to ingest reproducibly. Distinguish operational documents from aggregate statistics; do not suggest aggregate data can validate document-level truth.
4) Design a multi-source real-data evaluation that does not leak labels or use synthetic-only claims. Include dataset governance, provenance, deduplication, entity resolution, temporal splits, geography/domain shifts, annotation protocol, inter-rater reliability, external annotators, privacy/legal boundaries, baseline systems, metrics, statistical power/uncertainty, cost/latency, and failure analysis.
5) Provide a concrete engineering plan for the GitHub repositories: EXIM-AI-Evidence-Gated-Autonomy, exim-document-truth-bench, exim-copilot-core, cargo-scan-consistency-lab, secure-doc-rag-agent, agent-evidence-probes, memory-governor, and the quant/RL/control repositories. Identify real integration targets, API contracts, auth, retries/rate limits, test strategy, deployment and observability requirements. Preserve user's original ambitions and explicitly separate implemented vs unverified.
6) Give a credible arXiv readiness checklist and realistic external validation path. No claim of acceptance, novelty, independent replication, or real-world validation without evidence. Return a cited synthesis with a prioritized actionable roadmap and explicit blockers.

# **EXIM-AI** Research-Design Audit: Prior Work, Data, and arXiv Readiness

The project's stated contribution—controlled empirical study of **cross-layer composition failures**—sits in a crowded but fragmented literature where most work is design-science or proof-of-concept rather than empirical. The audit below separates what the corpus actually establishes from what remains unverified, and flags the single largest blocker: no paper in this corpus supplies document-level customs ground truth, so the real-data ambition requires a new data-construction effort, not a download.

## Closest Prior Work and Gap Verification

The named works exist and are accurately characterized. **Open Agent Passport (OAP)** is a real open specification (Apache 2.0, DOI 10.5281/zenodo.18901596) that intercepts tool calls synchronously, evaluates them against declarative policy, and emits a signed audit record at a measured median of 53 ms [[1.1]](https://consensus.app/papers/uchibeke-before-the-tool-call-deterministic-preaction/w:ca0d3df0-72dd-4bca-b363-dfaaf27508af/) [[1.2]](https://consensus.app/papers/uchibeke-before-the-tool-call-deterministic-preaction/w:ca0d3df0-72dd-4bca-b363-dfaaf27508af/) [[1.3]](https://consensus.app/papers/uchibeke-before-the-tool-call-deterministic-preaction/w:ca0d3df0-72dd-4bca-b363-dfaaf27508af/). **Approval Laundering** is a six-mode taxonomy (Scope, Argument, Temporal, Tool, Delegation, Semantic) with a controlled headless study of Claude Code's PreToolUse mediation point and a keyed Approval Token prototype [[2.1]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/) [[2.2]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/) [[2.3]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/). **Evidence-carrying multimodal agents (ECA)** formalize hallucination-to-action conversion and gate tool privileges on typed certificates from DOM/OCR/AX verifiers [[3.1]](https://consensus.app/papers/zhang-zheng-hallucination-as-exploit-evidencecarrying/w:f86e3310-f0f2-4fe0-8345-34be8715cbf3/) [[3.2]](https://consensus.app/papers/zhang-zheng-hallucination-as-exploit-evidencecarrying/w:f86e3310-f0f2-4fe0-8345-34be8715cbf3/). **Cryptographically verifiable authorization** is a falsifiable hypothesis plus Groth16 proof-of-concept, explicitly not an empirical benchmark [[4.1]](https://consensus.app/papers/llambímorillas-fernández-cryptographically-verifiable-authorization-for/w:a28c00a7-f6f3-4dd2-b263-725f2d3d19f2/) [[4.2]](https://consensus.app/papers/llambímorillas-fernández-cryptographically-verifiable-authorization-for/w:a28c00a7-f6f3-4dd2-b263-725f2d3d19f2/).

The gap the project claims is real but narrower than the README implies. The literature's own diagnosis is a **governance-to-action closure gap**: evaluation says whether outcomes were good, governance says what should be allowed, and neither identifies where obligations bind to concrete actions or how compliance is proven [[5.1]](https://consensus.app/papers/koch-wellbrock-beyond-task-success-an-evidencesynthesis-framework/w:7d56be69-af11-48cc-90d5-0de0f60338c5/) [[5.2]](https://consensus.app/papers/koch-wellbrock-beyond-task-success-an-evidencesynthesis-framework/w:7d56be69-af11-48cc-90d5-0de0f60338c5/). Runtime-governance work shows path-dependent behavior cannot be governed through prompts or static permissions alone, and text alignment does not reliably transfer to tool actions [[5.3]](https://consensus.app/papers/koch-wellbrock-beyond-task-success-an-evidencesynthesis-framework/w:7d56be69-af11-48cc-90d5-0de0f60338c5/) [[5.4]](https://consensus.app/papers/koch-wellbrock-beyond-task-success-an-evidencesynthesis-framework/w:7d56be69-af11-48cc-90d5-0de0f60338c5/). What no paper in this corpus does is measure **correlated failure across layers**—retrieval error, verifier error, and human reviewer error co-occurring on the same document.

The Beyond Task Success framework. The governance-to-action closure gap sits between normative obligations and concrete action-time mediation; orchestration and assurance are what make that gap tractable rather than rhetorical. [[5]](https://consensus.app/papers/koch-wellbrock-beyond-task-success-an-evidencesynthesis-framework/w:7d56be69-af11-48cc-90d5-0de0f60338c5/)

*How to read: Read left to right: normative obligations on the left, concrete action-time mediation on the right, with the closure gap drawn between them and orchestration and assurance as the bridging layers.*
**Figure 1:** Governance-to-action closure gap framework diagram

## Overlap, Guarantees, and What Remains Novel

Every adjacent system binds authorization to a *single* action at a *single* boundary; none models error correlation across the retrieval–verifier–human stack. The table below maps the closest systems against the project's five claimed failure axes.

| System | Binding object | Empirical basis | Escalation/cost modeled |
|---|---|---|---|
| OAP [[1.1]](https://consensus.app/papers/uchibeke-before-the-tool-call-deterministic-preaction/w:ca0d3df0-72dd-4bca-b363-dfaaf27508af/) | Tool call + signed record | Live adversarial testbed, 4,437 decisions | No |
| Approval Laundering [[2.2]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/) | Approved action vs. dispatched action | N=19–20 repeated measures, κ=1.0 | No |
| PAVE-CP [[6.1]](https://consensus.app/papers/siwakoti-chaganti-humanintheloop-control-planes-for-cortex-agents/w:845f56d6-ec13-4183-a85b-c74b79b39f96/) | Action envelope + approval broker | 1M simulated proposals (synthetic) | Yes, 16.54% routed to review |
| PCAA [[7.1]](https://consensus.app/papers/wang-proofcarrying-agent-actions-modelagnostic-runtime/w:f800e10a-82c5-4aa0-bbc5-8d9c50bef70d/) | Portable action certificate | 96 traces, 4 runtime families | Approval classes only |
| SentinelAgent [[8.1]](https://consensus.app/papers/patil-sentinelagent-intentverified-delegation-chains-for/w:d85f031c-d524-4f31-92a7-d033edcf88da/) | Delegation chain (7 properties) | 516 scenarios, TLA+ 2.7M states | No |
| AgentBound [[9.1]](https://consensus.app/papers/kaul-lan-behavioral-governance-for-autonomous-ai-agents-the/w:9ef0de74-b111-4b29-a591-70b7a447158c/) | Three-authority verdict + receipt | AgentBound-Bench (proposed) | Permit/review/deny |

**Figure 2:** Comparison of authorization systems against project failure axes

A genuinely novel contribution survives, but only if narrowed. The falsifiable question is: *on real trade documents, do retrieval, verifier, and human-review errors correlate positively (common-cause) such that end-to-end gate failure rate exceeds the product of marginal error rates?* Supporting evidence that this is testable: PAVE-CP's synthetic simulation already reports 0.36 modeled unsafe commits per 10,000 proposals versus 129.79 for role-based autonomy [[6.2]](https://consensus.app/papers/siwakoti-chaganti-humanintheloop-control-planes-for-cortex-agents/w:845f56d6-ec13-4183-a85b-c74b79b39f96/), and ECA's HACR audit shows unsupported claims reach execution for naive agents (100.0%) and prompt-only defenses (49.6%) but not for the gated system [[3.3]](https://consensus.app/papers/zhang-zheng-hallucination-as-exploit-evidencecarrying/w:f86e3310-f0f2-4fe0-8345-34be8715cbf3/). Both are synthetic or benchmark-conditional; neither measures correlation. The honest negative result in Approval Laundering—Scope and Argument laundering unaffected by a field-only verifier (p=1)—is the strongest precedent that binding at one boundary leaves residual failure [[2.4]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/).

## Evidence Coverage Across the Project's Failure Axes

| | Formal model | Synthetic eval | Live benchmark | Real documents | Human subjects |
|---|---|---|---|---|---|
| Source dependence |  |  |  |  |  |
| Verifier error |  |  |  |  |  |
| Human escalation |  |  |  |  |  |
| Signer trust |  |  |  |  |  |
| Auth-execution binding |  |  |  |  |  |

The most striking gap is the **real-documents column, which is empty across every row**. This is not an oversight in the literature—it reflects that operational document truth is legally and commercially restricted. The corpus is candid about this: PAVE-CP states its quantitative results are synthetic design-science evidence, not production telemetry or a compliance claim [[6.3]](https://consensus.app/papers/siwakoti-chaganti-humanintheloop-control-planes-for-cortex-agents/w:845f56d6-ec13-4183-a85b-c74b79b39f96/); ECA's adversarial data was constructed synthetically with no real PII [[3.4]](https://consensus.app/papers/zhang-zheng-hallucination-as-exploit-evidencecarrying/w:f86e3310-f0f2-4fe0-8345-34be8715cbf3/); and the CVA work explicitly lists no multi-agent delegation chain evaluated and no comparative empirical benchmark [[4.2]](https://consensus.app/papers/llambímorillas-fernández-cryptographically-verifiable-authorization-for/w:a28c00a7-f6f3-4dd2-b263-725f2d3d19f2/) [[4.3]](https://consensus.app/papers/llambímorillas-fernández-cryptographically-verifiable-authorization-for/w:a28c00a7-f6f3-4dd2-b263-725f2d3d19f2/). The human-escalation row is populated only by simulation: PAVE-CP's 16.54% review routing and 237.10 s approval-bound p95 latency are modeled, not observed [[6.2]](https://consensus.app/papers/siwakoti-chaganti-humanintheloop-control-planes-for-cortex-agents/w:845f56d6-ec13-4183-a85b-c74b79b39f96/) [[6.4]](https://consensus.app/papers/siwakoti-chaganti-humanintheloop-control-planes-for-cortex-agents/w:845f56d6-ec13-4183-a85b-c74b79b39f96/). This is precisely where the project can contribute—and precisely why it cannot claim validation yet.

## Real Data, Integration, and Engineering Plan

No paper in this corpus supplies a customs-document dataset; the corpus supports *architecture* and *evaluation-design* claims, not data-source claims. The defensible path is to treat aggregate statistics (UN Comtrade, World Bank, WTO) as **context and sampling frames only**—they cannot validate document-level truth, and the project should say so explicitly. Document-level ground truth must come from either (a) licensed operational documents under a data-use agreement, or (b) a purpose-built annotation study on public OCR/layout corpora with expert raters. The corpus gives the annotation and reliability template: Approval Laundering reports inter-rater agreement κ=1.0 with Wilson confidence intervals [[2.2]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/), and SentinelAgent reports fine-tuning on 190 government delegation examples improving intent-preservation TPR from 1.7% to 88.3% (5-fold CV, F1=82.1%) [[8.2]](https://consensus.app/papers/patil-sentinelagent-intentverified-delegation-chains-for/w:d85f031c-d524-4f31-92a7-d033edcf88da/)—a realistic ceiling for a learned verifier on domain text.

For engineering, the integration surface is well-specified by the corpus. A runtime-neutral action certificate with five checkpoints (pre-action admissibility, action open, assumption capture, approval, outcome closure) is the cleanest contract to adopt [[7.2]](https://consensus.app/papers/wang-proofcarrying-agent-actions-modelagnostic-runtime/w:f800e10a-82c5-4aa0-bbc5-8d9c50bef70d/) [[7.3]](https://consensus.app/papers/wang-proofcarrying-agent-actions-modelagnostic-runtime/w:f800e10a-82c5-4aa0-bbc5-8d9c50bef70d/). For multi-hop delegation, a co-signed DAG rejects child-key-compromise parent forgery that single-signer designs accept [[10.1]](https://consensus.app/papers/liu-yu-attesting-outputs-and-delegation-ancestry-in/w:59bad0c3-c3f1-4429-b47d-5e2431f7495d/), with ancestry checks at 24.3–499.2 µs per hop and cloud verification at 5.015 ms [[10.2]](https://consensus.app/papers/liu-yu-attesting-outputs-and-delegation-ancestry-in/w:59bad0c3-c3f1-4429-b47d-5e2431f7495d/) [[10.3]](https://consensus.app/papers/liu-yu-attesting-outputs-and-delegation-ancestry-in/w:59bad0c3-c3f1-4429-b47d-5e2431f7495d/). For observability, OpenTelemetry traces provide no tamper evidence—10,796 OTEL traces lacked cryptographic integrity [[11.1]](https://consensus.app/papers/zhou-governing-dynamic-capabilities-cryptographic/w:9490f94b-5cbe-49f4-9e34-bcd7abfd9de2/) [[11.2]](https://consensus.app/papers/zhou-governing-dynamic-capabilities-cryptographic/w:9490f94b-5cbe-49f4-9e34-bcd7abfd9de2/)—so hash-chained, signed ledgers are required. For escalation cost, the human-on-the-loop framing (independent evaluators derive authority from proof artifacts rather than the proposing agent) is the right architecture to benchmark [[12.1]](https://consensus.app/papers/he-yu-verifiable-agentic-infrastructure-proofderived/w:20070954-0310-4f5e-a7cc-f02acae7837a/).

## arXiv Readiness and Prioritized Roadmap

The manuscript is **not arXiv-ready**, and the corpus confirms why: the field's own strongest papers are explicit about synthetic limits [[6.3]](https://consensus.app/papers/siwakoti-chaganti-humanintheloop-control-planes-for-cortex-agents/w:845f56d6-ec13-4183-a85b-c74b79b39f96/), and the review literature treats missing operational details—tool privileges, gating policy, verification steps, trace retention—as substantive limitations rather than neutral omissions [[13.1]](https://consensus.app/papers/theodorakopoulos-theodoropoulou-auditable-llm-autonomy-for-operational/w:4325cbb5-523b-440e-88ba-490e28b21b7c/). A credible submission needs the following, in priority order:

1. **Real-data pilot (blocker).** Secure at least one licensed document corpus or run an expert annotation study with reported κ and Wilson CIs [[2.2]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/). Without this, the paper is a design-science artifact, not an empirical study.
2. **Correlation measurement (core contribution).** Report joint vs. marginal error rates across retrieval, verifier, and human layers; the product-vs-observed comparison is the falsifiable claim.
3. **Reproducibility package.** Fixed adversary matrices with 1,000 trials per design-attack pair and explicit abort-on-exception handling [[10.4]](https://consensus.app/papers/liu-yu-attesting-outputs-and-delegation-ancestry-in/w:59bad0c3-c3f1-4429-b47d-5e2431f7495d/) [[10.5]](https://consensus.app/papers/liu-yu-attesting-outputs-and-delegation-ancestry-in/w:59bad0c3-c3f1-4429-b47d-5e2431f7495d/).
4. **Honest negative results.** Report where binding fails, as Approval Laundering does for Scope/Argument laundering [[2.4]](https://consensus.app/papers/wang-approval-laundering-systematizing/w:a7a42925-02c0-4efd-80fa-d8c4f8ae07b3/).
5. **Threat-model and assurance-case section.** Map to the four-layer framework and ODTA placement test [[5.5]](https://consensus.app/papers/koch-wellbrock-beyond-task-success-an-evidencesynthesis-framework/w:7d56be69-af11-48cc-90d5-0de0f60338c5/).

**Explicit blockers:** no real customs data; no human-subject validation; no external frontier-model evaluation; no independent replication. The project should state all four in the limitations section and frame the contribution as a *controlled synthetic study with a specified real-data validation protocol*—which is defensible and publishable at workshop level, but not as a validated real-world result.
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Uchibeke UU. Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents. *arXiv.* 2026;abs/2603.20953. doi:10.48550/arxiv.2603.20953
 
> [1.1] We characterize this gap as the pre-action authorization problem and present the Open Agent Passport (OAP), an open specification and reference implementation that intercepts tool calls synchronously before execution, evaluates them against a declarative policy, and produces a cryptographically signed audit record. (Abstract)
 
> [1.2] OAP enforces authorization decisions in a measured median of 53 ms (N=1,000). (Results)
 
> [1.3] The specification is released under Apache 2.0 (DOI: 10.5281/zenodo.18901596). (Abstract)
 
`2.` Wang Y. Approval Laundering: Systematizing Approval--Execution Binding Failures in AI Coding-Agent Harnesses. *arXiv.* 2026;abs/2609.38983. doi:10.48550/arxiv.2609.38983
 
> [2.1] We introduce Approval Laundering, a taxonomy of six failure modes by which a harness's enforcement mechanism silently substitutes A'for A after approval: Scope, Argument, Temporal, Tool, Delegation, and Semantic laundering. (Abstract)
 
> [2.2] Instrumenting Claude Code's pre-execution mediation point (PreToolUse), we conduct a controlled, headless, repeated-measures study of all six classes (N=19-20 runs each), reporting a Bound-Gap Rate (BGR) with Wilson confidence intervals and inter-rater agreement (kappa=1.0). (Methods)
 
> [2.3] We prototype Approval Token, a keyed capability Hk(principal, agent_id, session_id, tool, arguments, scope, expiry) issued by a mediator that never returns the key to the agent, evaluated via paired before/after replay of 118 runs (McNemar's exact test). (Methods)
 
> [2.4] The token fully eliminates Delegation laundering and, for our seeded session-identity-mismatch construction, Temporal laundering (p<10^-5), but by design leaves Scope laundering unaffected and shows no significant reduction in Argument laundering (p=1): an honest negative result, since these two classes leave every recorded dispatch field unchanged, diverging one process level below what a field-only verifier can observe. (Results)
 
`3.` Zhang G, Zheng H, Yang HT. Hallucination as Exploit: Evidence-Carrying Multimodal Agents. *Findings of the Association for Computational Linguistics: EMNLP (Findings of EMNLP).* 2026;abs/2605.19192:18413-18437. doi:10.18653/2026.findings-emnlp.871
 
> [3.1] We formalize this failure mode as hallucination-to-action conversion: an unsupported claim supplies the precondition for a privileged action. (Abstract)
 
> [3.2] We propose evidence-carrying multimodal agents (ECA), which treat free-form model text as inadmissible evidence, decompose each tool call into action-critical predicates, obtain typed certificates from constrained DOM/OCR/AX verifiers, and use a deterministic gate to authorize only the privileges those certificates support. (Abstract)
 
> [3.3] A HACR audit on 500 stratified task keys shows that unsupported action-critical claims reach unsafe execution for naive agents (100.0%) and prompt-only defenses (49.6%), but not for ECA. (Results)
 
> [3.4] As described in the Ethical Considerations section, all adversarial redteam data (1,700 canonical verifier attacks plus 200 ablation baselines, 1,093 parser mutations, 200 adaptive-attacker tasks, 120 Playwright browser tasks, 30 Progent adversarial tasks) was constructed synthetically by the authors. (Methods)
 
`4.` Llambí-Morillas M, Fernández Fernández D. Cryptographically verifiable authorization for autonomous AI agents: a falsifiable hypothesis and proof of concept. *Frontiers in Computer Science.* 2026;8:1966725. doi:10.3389/fcomp.2026.1966725
 
> [4.1] We introduce a preliminary formal abstraction for Cryptographically Verifiable Agent Authorization (CVA), define a compact set of candidate security properties including authorization soundness, principal binding, request binding, policy binding, and replay resistance, and provide an executable zero-knowledge proof of concept that instantiates selected elements of the model over a Groth16 zk-SNARK construction. (Abstract)
 
> [4.2] 7. No comparative empirical benchmark across proof systems has been conducted. (Discussion)
 
> [4.3] 8. No multi-agent or multi-principal delegation chain has been evaluated. (Discussion)
 
`5.` Koch C, Wellbrock JA. Beyond Task Success: An Evidence-Synthesis Framework for Evaluating, Governing, and Orchestrating Agentic AI. *arXiv.* 2026;abs/2604.19818. doi:10.48550/arxiv.2604.19818
 
> [5.1] The core finding is a governance-to-action closure gap : evaluation tells us whether outcomes were good, governance defines what should be allowed, but neither identifies where obligations bind to concrete actions or how compliance can later be proven. (Abstract)
 
> [5.2] The core finding is a governance-to-action closure gap: evaluation tells us whether outcomes were good, governance defines what should be allowed, but neither identifies where obligations bind to concrete actions or how compliance can later be proven. (Abstract)
 
> [5.3] Across sources, evaluation papers identify safety, robustness, and trajectory-level measurement as open gaps; governance frameworks define obligations but omit execution-time control logic; orchestration research positions the control plane as the locus of policy mediation, identity, and telemetry; runtimegovernance work shows path-dependent behavior cannot be governed through prompts or static permissions alone; and actionsafety studies show text alignment does not reliably transfer to tool actions. (Abstract)
 
> [5.4] Across sources, evaluation papers identify safety, robustness, and trajectory-level measurement as open gaps; governance frameworks define obligations but omit execution-time control logic; orchestration research positions the control plane as the locus of policy mediation, identity, and telemetry; runtime-governance work shows path-dependent behavior cannot be governed through prompts or static permissions alone; and action-safety studies show text alignment does not reliably transfer to tool actions. (Abstract)
 
> [5.5] To close that gap, the paper introduces three linked artifacts: (1) a four-layer framework spanning evaluation, governance, orchestration, and assurance; (2) an ODTA runtime-placement test based on observability, decidability, timeliness, and attestability; and (3) a minimum action-evidence bundle for state-changing actions. (Abstract)
 
`6.` Siwakoti S, Chaganti B. Human-in-the-Loop Control Planes for Cortex Agents: Policy-Driven Escalation, Approval, and Evidence Capture. *International Journal of Advanced Artificial Intelligence Research.* 2026;03:39-73. doi:10.55640/ijaair-v03i09-05
 
> [6.1] The artifact comprises a canonical action envelope, policy decision point, graded evidence model, approval broker, exact-action tokens, governed execution gate, postcondition verification, and a tamper-evident event ledger. (Methods)
 
> [6.2] Under the stated synthetic assumptions, PAVE-CP routed 16.54% of proposals to review, preserved 81.78% bounded autonomy, and produced 0.36 modeled high-impact unsafe commits per 10,000 proposals, compared with 129.79 for role-based autonomy and 14.92 for blanket human review. (Results)
 
> [6.3] Quantitative results are synthetic design-science evidence, not production telemetry or a compliance claim. (Discussion)
 
> [6.4] Median latency was 2.34 seconds, while the approval-bound 95th percentile remained 237.10 seconds. (Results)
 
`7.` Wang Z. Proof-Carrying Agent Actions: Model-Agnostic Runtime Governance for Heterogeneous Agent Systems. *arXiv.* 2026;abs/2606.04104. doi:10.48550/arxiv.2606.04104
 
> [7.1] This paper presents Proof-Carrying Agent Actions (PCAA), a runtime-neutral governance model centered on an action certificate rather than on a vendor-native session record. (Abstract)
 
> [7.2] PCAA organizes control around five checkpoints: pre-action admissibility, action open, assumption capture, approval, and outcome closure. (Abstract)
 
> [7.3] It binds these checkpoints to a portable action envelope, runtime and approval receipts, and replay-ready proof. (Abstract)
 
`8.` Patil K. SentinelAgent: Intent-Verified Delegation Chains for Securing Federal Multi-Agent AI Systems. *arXiv.* 2026;abs/2604.02767. doi:10.48550/arxiv.2604.02767
 
> [8.1] The Intent-Preserving Delegation Protocol (IPDP) enforces all seven properties at runtime through a non-LLM Delegation Authority Service. (Abstract)
 
> [8.2] Fine-tuning the NLI model on 190 government delegation examples improves P2 from 1.7% to 88.3% TPR (5-fold cross-validated, F1=82.1%). (Results)
 
`9.` Kaul A, Lan Q, Gupta P. Behavioral Governance for Autonomous AI Agents: The AgentBound Framework. *arXiv.* 2026;abs/2606.30970. doi:10.48550/arxiv.2606.30970
 
> [9.1] AgentBound evaluates each proposed action using three independent authorities: delegated authorization, owner-signed behavioral constitutions, and site action contracts. (Abstract)
 
`10.` Liu L, Yu H. Attesting Outputs and Delegation Ancestry in Multi-Agent AI Systems. *arXiv.* 2026;abs/2608.30387. doi:10.48550/arxiv.2608.30387
 
> [10.1] After child-key compromise, the single-signer designs permit an unauthorized parent binding, whereas the co-signed DAG rejects it because the parent must authorize the edge. (Abstract)
 
> [10.2] On an Apple M1 Pro, ancestry-only checks take 24.3-499.2us per hop. (Results)
 
> [10.3] In a complementary three-availability-zone AWS deployment, all 1,000 valid co-signed-DAG paths verified; issuance averaged 3.651ms and complete verification 5.015ms. (Results)
 
> [10.4] | Framework | LangGraph 1.2.6 | Current | 1,000 deterministic runs; composed verifier accepts all valid chains | | Live workflow | MCP + A2A + Ollama | Current | 30 tasks/condition; actual tool and LLM bytes; S-DAG verifies every valid task | | Process S-DAG | Python spawn + Pipe | Current | 1,000 valid cross-deployer paths; stale-key reject and fresh-key rotation check | | Container S-DAG | Docker bridge + | Current | 1,000 valid paths; replay, registry, revocation, and refusal faults fail closed | | Cloud | TCP AWS EC2 + SSM | | 1,000 valid paths across zones; the same four faults | | S-DAG | | Current | three fail closed | For the current revision, we reran a fixed adversary matrix with 1,000 trials for each design-attack pair. (Methods)
 
> [10.5] Unexpected verifier exceptions abort the experiment rather than being counted as rejections. (Methods)
 
`11.` Zhou Z. Governing Dynamic Capabilities: Cryptographic Binding and Reproducibility Verification for AI Agent Tool Use. *arXiv.* 2026;abs/2603.14332. doi:10.48550/arxiv.2603.14332
 
> [11.1] OpenTelemetry is the industry standard for agent observability, yet the Nemotron-AIQ dataset [46] demonstrates that 10,796 OTEL traces provide no tamper evidence (G3 gap). (Discussion)
 
> [11.2] However, their OTEL-based audit trails lack cryptographic integrity: span linkage is purely referential (no hash chaining), spans carry no agent identity binding (no certificates), and full plaintext I/O is stored (no privacy preservation). (Discussion)
 
`12.` He J, Yu D. Verifiable Agentic Infrastructure: Proof-Derived Authorization for Sovereign AI Systems. *arXiv.* 2026;abs/2605.15228. doi:10.48550/arxiv.2605.15228
 
> [12.1] It provides a structured "human-on-the-loop" alternative where independent evaluators-rather than the proposing agentderive execution authority from structured proof artifacts. (Introduction)
 
`13.` Theodorakopoulos L, Theodoropoulou A. Auditable LLM Autonomy for Operational Decision-Making: Big Data Evidence and Decision Traces. *Computers, Materials & Continua.* 2026;88:1-10. doi:10.32604/cmc.2026.082270
 
> [13.1] Synthesis used a structured coding scheme aligned to the paper's analytic backbone: This approach is intentionally judgmental: it treats missing operational details (tool privileges, gating policy, verification steps, trace retention) as substantive limitations rather than neutral omissions, because such omissions directly affect whether autonomy claims can be audited or compared. (Methods)
