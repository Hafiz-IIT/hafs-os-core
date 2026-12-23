# Syed Hafiz Ali — AI Systems & Research Portfolio

<p align="center">
  <strong>Reliable AI agents · evidence governance · AI safety · EXIM intelligence · logistics simulation</strong><br/>
  <sub>I build inspectable research prototypes around a simple question: <em>when should an AI system be allowed to act?</em></sub>
</p>

<p align="center">
  <a href="https://github.com/Hafiz-IIT">GitHub</a> ·
  <a href="https://github.com/Hafiz-IIT/agent-evidence-probes">Agent Evidence</a> ·
  <a href="https://github.com/Hafiz-IIT/memory-governor">Memory Governance</a> ·
  <a href="https://github.com/Hafiz-IIT/safe-rl-action-gate">Safe RL</a> ·
  <a href="https://github.com/Hafiz-IIT/exim-document-truth-bench">EXIM Truth</a>
</p>

---

## Research direction

Modern AI systems increasingly move from **answering** to **acting**.

My portfolio explores the control layer between an agent's internal reasoning and an external consequence:

    Observe → Remember → Gather Evidence → Evaluate Risk
                             ↓
                      ACT / ASK / VERIFY / ESCALATE

The same principle appears in autonomous agents, document intelligence, export-import operations, logistics, institutional workflows and safety-oriented control.

## Selected research systems

| Area | Project | What it investigates |
|---|---|---|
| Agent evaluation | [Agent Evidence Probes](https://github.com/Hafiz-IIT/agent-evidence-probes) | Whether evidence is fresh, independent and sufficient before action |
| Memory security | [Memory Governor](https://github.com/Hafiz-IIT/memory-governor) | Provenance, sensitivity, expiry and explicit forgetting |
| Safe control | [Safe RL Action Gate](https://github.com/Hafiz-IIT/safe-rl-action-gate) | ALLOW / SUBSTITUTE / BLOCK action authorization |
| Multilingual AI | [Multilingual Reliability Bench](https://github.com/Hafiz-IIT/multilingual-reliability-bench) | Reliability and unsupported-answer disparities |
| Document intelligence | [Secure Document RAG](https://github.com/Hafiz-IIT/secure-doc-rag-agent) | Evidence-grounded retrieval with provenance |
| EXIM | [EXIM Document Truth Bench](https://github.com/Hafiz-IIT/exim-document-truth-bench) | Conflicts, missing evidence and stale authorization |
| Agent governance | [~haf.s__ OS Core](https://github.com/Hafiz-IIT/hafs-os-core) | Tasks, permissions, evidence and audit |
| QA / agents | [Agency QA Orchestrator](https://github.com/Hafiz-IIT/agency-qa-orchestrator) | Requirement traceability and release evidence |
| Logistics | [Logistics Optimization Lab](https://github.com/Hafiz-IIT/logistics-optimization-lab) | Cost/time/risk trade-offs |
| Communications | [Underwater Li-Fi Simulator](https://github.com/Hafiz-IIT/underwater-lifi-simulator) | Quantitative underwater optical-link modeling |

## Domain systems

- [EXIM Copilot Core](https://github.com/Hafiz-IIT/exim-copilot-core) — governed export-import workflow core
- [Cargo Scan Consistency Lab](https://github.com/Hafiz-IIT/cargo-scan-consistency-lab) — declaration/observation discrepancy analysis
- [Port Operations Simulator](https://github.com/Hafiz-IIT/port-operations-simulator) — berth allocation and queueing
- [Multi-Agent Logistics Simulator](https://github.com/Hafiz-IIT/multi-agent-logistics-sim) — capacity-aware task allocation
- [Traffic Incident Routing Lab](https://github.com/Hafiz-IIT/traffic-incident-routing-lab) — time-varying route changes
- [Cold Chain Digital Twin](https://github.com/Hafiz-IIT/cold-chain-digital-twin) — thermal simulation and control
- [College Ops Copilot](https://github.com/Hafiz-IIT/college-ops-copilot-core) — administrative routing
- [Hospital Operations Helpdesk](https://github.com/Hafiz-IIT/hospital-ops-helpdesk) — administrative routing with escalation boundaries
- [Predictive Intelligence Platform](https://github.com/Hafiz-IIT/predictive-intelligence-platform) — transparent forecasting baselines
- [Privacy-Aware Recommender Lab](https://github.com/Hafiz-IIT/privacy-aware-recommender-lab) — explicit-consent recommendation
- [Institutional Evidence Tracker](https://github.com/Hafiz-IIT/institutional-evidence-tracker) — evidence and accountability tracking

## Engineering standard

The repositories are intentionally **evidence-gated**:

**designed ≠ implemented ≠ tested ≠ deployed**

Where something is simulated, synthetic, planned or not physically implemented, the repository says so.

Each research prototype aims to provide:

- executable code
- deterministic tests
- CI
- explicit assumptions
- reproducible examples
- architecture documentation
- limitations and non-claims
- a clear path from experiment to future research

## Research map

The broader research backlog includes directions such as residual RL, Koopman-inspired control, Bayesian safe RL, hybrid LQR + learned residual control, AI-agent memory security, multilingual reliability, EXIM multimodal evidence and logistics intelligence.

See **docs/RECOVERED_RESEARCH_MAP.md** for the recovered publication map, current evidence-aligned paper titles and implementation boundaries. See **PORTFOLIO_AMBITION_REGISTER.md** for the durable objective, current implementation boundary and next milestone for all 34 repositories.

## Background

I am an IIT Madras BS in Data Science & Applications student building across AI/ML, software systems, agent governance and operational intelligence, with long-running exposure to export-import and logistics workflows.

The commercial EXIM work and the AI-safety research are intentionally connected by a common engineering problem:

> **How do we make AI systems useful without giving them unjustified authority?**

## Important note

These repositories are research/engineering prototypes. They are not presented as production systems, certified safety mechanisms, deployed government infrastructure, physical scanner hardware, or published scientific results unless explicitly documented as such.


## Verification evidence

- [Portfolio Verification Matrix](PORTFOLIO_VERIFICATION_MATRIX.md) — current-head GitHub Actions evidence and precise verification vocabulary.
- [GitHub Metadata Updater](scripts/apply-github-metadata.ps1) — authenticated GitHub CLI script for repository descriptions/topics, because the connected GitHub API surface does not expose those mutations.
