# Portfolio Verification Matrix — Historical Snapshot

The table below is a historical verification snapshot generated on 2026-10-30. It is **not a current-head verification report** and must not be used to infer that the listed SHA values still match main.

## Status vocabulary

- **CI-VERIFIED** — a completed GitHub Actions run succeeded and its run SHA matches the current `main` HEAD.
- **INSPECTED** — repository structure/docs inspected without an execution claim.
- **MANUSCRIPT-INTEGRITY-VERIFIED** — manuscript companion integrity workflow succeeded at current HEAD; this is not an empirical experiment result.
- **SMOKE-VERIFIED** — application smoke test succeeded at current HEAD.
- **SYNTAX-VERIFIED** — syntax validation succeeded at current HEAD.

## Current evidence

| Repository | Current HEAD / verified SHA | Verification | Evidence |
|---|---|---|---|
| EXIM-AI-Evidence-Gated-Autonomy | `622c1ace9b78a0f98cb9e77808c32c47b6074372` | **CI-VERIFIED** | Manuscript Build run 41042970862; benchmark generation, integrity verification, table reproduction, LaTeX compilation all succeeded |
| agent-evidence-probes | `53f1711341743e028a4a654c1c2dfc1ffdb66137` | **CI-VERIFIED** | Run 37742319401; unit-tests succeeded |
| memory-governor | `5a2956d42426a9109d11cb78938229933c51fb26` | **CI-VERIFIED** | Run 37742328005; unit-tests succeeded |
| safe-rl-action-gate | `38c38d58b8b9d67872e9919060d7ee0391da6b9b` | **CI-VERIFIED** | Run 37742336670; unit-tests succeeded |
| multilingual-reliability-bench | `9fc99da3a2c16ad779d0eccfaac1b0b706b9f09f` | **CI-VERIFIED** | Run 37742346598; unit-tests succeeded |
| exim-document-truth-bench | `d4239ee61d29865e95b75d7897ee47433474e364` | **CI-VERIFIED** | Run 37742354909; deterministic tests succeeded |
| exim-copilot-core | `4aa03724efd0a30f1a100e7da3386ba20aec5d3b` | **CI-VERIFIED** | Run 37742370097; deterministic tests succeeded |
| secure-doc-rag-agent | `e6472c80a2fc4ea93772b15a957f8ae54026fc2f` | **CI-VERIFIED** | Run 37742380829; deterministic tests succeeded |
| cargo-scan-consistency-lab | `04173b697ddf3c88fcc96e29470431a1e5dcb5c8` | **CI-VERIFIED** | Run 37742390858; unit-tests succeeded |
| agency-qa-orchestrator | `d7d736ca048dc8af2b42b30a7802a4a3331960a6` | **CI-VERIFIED** | Run 37742399262; deterministic tests succeeded |
| logistics-optimization-lab | `2dea366c41d86a81c1c97281ccb8c1308eb0baca` | **CI-VERIFIED** | Run 37742406381; deterministic tests succeeded |
| cold-chain-digital-twin | `baa431211fa693de92f4acac1bc14e258cad8c30` | **CI-VERIFIED** | Run 37742422107; unit-tests succeeded |
| port-operations-simulator | `415fc2aabab1f265d5c991ee715256594dc2ddd6` | **CI-VERIFIED** | Run 37742431271; deterministic tests succeeded |
| multi-agent-logistics-sim | `d9f52f63346b7d2f05e6fb4d2ad92cbb6b225c45` | **CI-VERIFIED** | Run 37742438873; deterministic tests succeeded |
| traffic-incident-routing-lab | `7a837ddae1dd2e5fd99b3e360ed9c002e76680a8` | **CI-VERIFIED** | Run 37742447350; deterministic tests succeeded |
| college-ops-copilot-core | `37af4473068608509a36ac726c0d40179a904532` | **CI-VERIFIED** | Run 37742459297; deterministic tests succeeded |
| hospital-ops-helpdesk | `bff9d37d5c2b085be185b514d3c26784bba7388b` | **CI-VERIFIED** | Run 37742473939; deterministic tests succeeded |
| predictive-intelligence-platform | `6d94bd1191b4a95b54d6fc0c28e66add93e3b49c` | **CI-VERIFIED** | Run 37742484309; unit-tests succeeded |
| privacy-aware-recommender-lab | `023fc06b7b81729743e08dd352c49e456058bc45` | **CI-VERIFIED** | Run 37742492537; unit-tests succeeded |
| underwater-lifi-simulator | `56283fdb1136c97cb66f27a5f338b13503f89eed` | **CI-VERIFIED** | Run 37742501613; deterministic tests succeeded |
| institutional-evidence-tracker | `9356fe140f27cd29d1a303b7b037d17360664bb4` | **CI-VERIFIED** | Run 37742510159; deterministic tests succeeded |
| residual-rl-linear-priors | `14b5c22b2dfc9b7a3bbad429cb8094edaca28dfb` | **CI-VERIFIED** | Run 41042292844; deterministic tests succeeded |
| koopman-control-lab | `06391224f53b9974161999a0e942cc01666e4e18` | **CI-VERIFIED** | Run 41042305313; deterministic tests succeeded |
| bayesian-safe-rl-lab | `81f7b5ed7b5bc68b2ca2de46ad57d21cdb91e8f4` | **CI-VERIFIED** | Run 41042320255; deterministic tests succeeded |
| hybrid-lqr-rl-control | `31c9a75db3eaf8c6c8b9292a56b20e51f32e5b27` | **CI-VERIFIED** | Run 41042330805; deterministic tests succeeded |
| residual-rl-linear-priors-paper | `abe0487e9610e62843faecb6d13b30d090ae74b2` | **MANUSCRIPT-INTEGRITY-VERIFIED** | Run 37742789504; integrity job succeeded |
| koopman-control-paper | `ef20d85510b0e72d44d2f9131b3f07692dd3d64` | **MANUSCRIPT-INTEGRITY-VERIFIED** | Run 41042185365; integrity job succeeded |
| bayesian-safe-rl-paper | `4573fab1ac8f473212867662e3056a1d5be7ea40` | **MANUSCRIPT-INTEGRITY-VERIFIED** | Run 41042213446; declared manuscript-file verification succeeded |
| hybrid-lqr-rl-paper | `80214800288b3a7748f1c7ac44546be1114ac6b2` | **MANUSCRIPT-INTEGRITY-VERIFIED** | Run 41042236939; declared manuscript-file verification succeeded |
| exim-multimodal-cargo-framework-paper | `4265f4af9dd6fec2f5333b28bcecdb25008ecf35` | **MANUSCRIPT-INTEGRITY-VERIFIED** | Run 41042248738; declared manuscript-file verification succeeded |
| resturant-order-management | `756f8ef1acfa0c03d12177984fbe3e11621f000a` | **SYNTAX-VERIFIED** | Run 37742681750; JavaScript syntax check succeeded |
| Smart-City-Management-Management | `e3513072df247858627d7f81f5256313717ce824` | **SMOKE-VERIFIED** | Run 37742699007; dependency install and demo smoke tests succeeded |

## Documentation-only portfolio layers

- **hafs-os-core** — portfolio architecture/index; documentation and orchestration layer, not a single executable research experiment.
- **Hafiz-IIT** — GitHub profile README repository; presentation layer.

## Maintenance performed on 2026-12-24

The following changes were merged after the 2026-10-30 snapshot. CI is reported against the exact pull-request head SHA that was tested before squash merge; the merge commit SHA is recorded separately. Documentation-only profile changes are marked as such.

| Repository | Squash-merge commit | Change | PR-head verification |
|---|---|---|---|
| agent-evidence-probes | 617da51b91239265e91cd90f8644369b0feae8d8 | Proposition-scoped conflict detection, evidence validation and future-time rejection | [tests](https://github.com/Hafiz-IIT/agent-evidence-probes/actions/runs/51438775990) — success |
| memory-governor | 08b4fc40a51b57b59224bad733be088408ae6fae | Unicode format-control normalization and explicit trust-boundary documentation | [CI](https://github.com/Hafiz-IIT/memory-governor/actions/runs/51439060832) — success |
| Hafiz-IIT | 5f42d42d88ab4c3370ba0ee8c99ad2168cd8a13a | Profile README and education wording refresh | Documentation-only |
| residual-rl-linear-priors-paper | 02e130f41307c590ec6c784f034c9477621c80d6 | Rename manuscript title and abstract to match fixed residual-control prototype | [integrity](https://github.com/Hafiz-IIT/residual-rl-linear-priors-paper/actions/runs/51439336185) — success |
| bayesian-safe-rl-paper | b566b9881ca2136391acadf1312ee8ce6721a96b | Rename manuscript to Gaussian uncertainty-based action gating | [integrity](https://github.com/Hafiz-IIT/bayesian-safe-rl-paper/actions/runs/51439344275) — success |
| hybrid-lqr-rl-paper | 50b3d31e782e255c2513aade05aaaf599f5bac65 | Rename manuscript to linear feedback with bounded residual control | [integrity](https://github.com/Hafiz-IIT/hybrid-lqr-rl-paper/actions/runs/51439349610) — success |
| residual-rl-linear-priors | d887363059ed13f3372f45a3de6edf8183c34f05 | Align code project title with fixed residual implementation | [CI](https://github.com/Hafiz-IIT/residual-rl-linear-priors/actions/runs/51439611546) — success |
| bayesian-safe-rl-lab | ffa1f40727e69703065ac6d73edfda5b97737772 | Rename to Gaussian uncertainty action gate | [CI](https://github.com/Hafiz-IIT/bayesian-safe-rl-lab/actions/runs/51439620868) — success |
| hybrid-lqr-rl-control | 2873fd7e85d004b424ce86277e5c769708da7a4e | Align title with proportional feedback plus fixed residual | [CI](https://github.com/Hafiz-IIT/hybrid-lqr-rl-control/actions/runs/51439627933) — success |
| cargo-scan-consistency-lab | 5bd6f70d38f5e4e057ee66de96e3cfd5a555d3aa | Preserve within-group sensor disagreements and validate inputs | [CI](https://github.com/Hafiz-IIT/cargo-scan-consistency-lab/actions/runs/51439731856) — success |
| EXIM-AI-Evidence-Gated-Autonomy | 3791361c5757f80d3b3c5d33c7f88a5eb66e2d95 | Document v1/v2 action-authority boundary and legacy risk-downgrade behavior | [Manuscript Build](https://github.com/Hafiz-IIT/EXIM-AI-Evidence-Gated-Autonomy/actions/runs/51438932368) — success |
| secure-doc-rag-agent | 1491d5c2843901bb7f25829493c29dc38d3a077d | Clarify lexical retrieval, caller-supplied authorization and storage limitations | [CI](https://github.com/Hafiz-IIT/secure-doc-rag-agent/actions/runs/51439820387) — success |
| hafs-os-core | 54e13a5484f58dc48d34a85590608276f070ac50 | Align research map and mark old verification table historical | [CI](https://github.com/Hafiz-IIT/hafs-os-core/actions/runs/51439982501) — success |
| safe-rl-action-gate | 1ba2aba7da94c6cfa675846a1bc7a727b4d5d8a8 | Rename as constrained action authorization; clarify no RL policy training | [CI](https://github.com/Hafiz-IIT/safe-rl-action-gate/actions/runs/51440131610) — success |
| institutional-evidence-tracker | 006dc129a977858c77dc9668b10b4b5f0a838110 | Clarify that verifier IDs are caller-supplied and packet hashes are not signatures | [CI](https://github.com/Hafiz-IIT/institutional-evidence-tracker/actions/runs/51440344170) — success |
| exim-document-truth-bench | 888b2b4781e559640fb7830e71236c4318123c99 | Position the synthetic document-truth benchmark as a companion to the EXIM flagship | [CI](https://github.com/Hafiz-IIT/exim-document-truth-bench/actions/runs/51440419443) — success |

These are pull-request-head checks, not proof of scientific validity or external replication. A fresh current-main verification pass is still required before labeling every repository CI-VERIFIED at its latest HEAD.

## Maintenance performed on 2026-12-24 — second batch

The following 18 previously untouched repositories received code, test, security, or roadmap maintenance. The listed workflow links refer to the exact PR-head commits that passed before squash merge. For repositories with separate code and roadmap PRs, both merges are listed.

| Repository | Squash-merge commit | Change | PR-head verification |
|---|---|---|---|
| logistics-optimization-lab | 8d52b690d27a67d143d3113500113269dfb34df8 | Validate Pareto route metrics and hop bounds | [CI/tests](https://github.com/Hafiz-IIT/logistics-optimization-lab/actions/runs/51446745115) — success |
| cold-chain-digital-twin | ab0a6ad89864d89c174d79fdb9f431d379312e6a | Validate finite thermal inputs, cooling and positive time steps | [CI/tests](https://github.com/Hafiz-IIT/cold-chain-digital-twin/actions/runs/51446776582) — success |
| port-operations-simulator | b556de9282c8ec718a7128994deaf722f47a0544 | Validate vessel timing and unique identifiers | [CI/tests](https://github.com/Hafiz-IIT/port-operations-simulator/actions/runs/51446803636) — success |
| multi-agent-logistics-sim | 9c629330196d9fdc93b35d2754e16ed801e69e2e | Validate auction inputs, finite values and unique task/agent IDs | [CI/tests](https://github.com/Hafiz-IIT/multi-agent-logistics-sim/actions/runs/51446837553) — success |
| traffic-incident-routing-lab | 6cebe823185f71a33dc64bb260547f952a4c55b0 | Validate incident intervals, road costs and query times | [CI/tests](https://github.com/Hafiz-IIT/traffic-incident-routing-lab/actions/runs/51446867275) — success |
| predictive-intelligence-platform | e94627873b42ff3d95db83d87a3356adef13651d | Validate finite time-series values and backtest window definitions | [CI/tests](https://github.com/Hafiz-IIT/predictive-intelligence-platform/actions/runs/51446895961) — success |
| hospital-ops-helpdesk | b08c37cce6f18373f8aa4251d92efe665f27bce8 | Normalize emergency-language detection and administrative categories | [CI/tests](https://github.com/Hafiz-IIT/hospital-ops-helpdesk/actions/runs/51447416853) — success |
| privacy-aware-recommender-lab | 15a1f84134f5ccabe98d02f218142896fecf1438 | Validate consent events, recommendation inputs and unique item IDs | [CI/tests](https://github.com/Hafiz-IIT/privacy-aware-recommender-lab/actions/runs/51447227949) — success |
| underwater-lifi-simulator | 664e63aa526495c484245ac7c438e5d5ffb7bc95 | Validate finite optical-link parameters and non-empty sweeps | [CI/tests](https://github.com/Hafiz-IIT/underwater-lifi-simulator/actions/runs/51447257685) — success |
| multilingual-reliability-bench | 2f6653ab1e24e0214dc149bf6e5eb67d0e1fc89d | Require consistent language coverage across paired cases | [CI/tests](https://github.com/Hafiz-IIT/multilingual-reliability-bench/actions/runs/51447282234) — success |
| koopman-control-lab | c001de736d2564ddb2d4fc734f83128287c286d9 | Enforce the preregistered ten-seed set before reporting df=9 intervals | [CI/tests](https://github.com/Hafiz-IIT/koopman-control-lab/actions/runs/51447312193) — success |
| Smart-City-Management-Management | 7821fd46278e1ada995ea716da9eef3b431bc6a7 | Move environment setup instructions into docs and ignore local virtual environments | [CI](https://github.com/Hafiz-IIT/Smart-City-Management-Management/actions/runs/51447359035) — success |
| college-ops-copilot-core | d23c76fe682e292213eb7727e7f692cb9b43b4de | Validate ticket inputs and whitespace-only required fields | [CI/tests](https://github.com/Hafiz-IIT/college-ops-copilot-core/actions/runs/51447683363) — success |
| resturant-order-management | 424bfebac90103d5c14e06c37e9598a5a6690892 | Add JWT-protected management routes, bcrypt passwords, bootstrap token, backend package manifest and Node CI | [Node CI](https://github.com/Hafiz-IIT/resturant-order-management/actions/runs/51448106814) — success |
| exim-copilot-core | e0517c13717e6d1837a9868b64c1c801f8785cf1 | Block reviewer verification while required documents or discrepancies remain | [CI/tests](https://github.com/Hafiz-IIT/exim-copilot-core/actions/runs/51448529821) — success |
| exim-copilot-core | 3901dfdcb87f5a7f30759bd20f0ae4aa6a2ea7d3 | Preserve end-to-end EXIM co-pilot ambition in roadmap | [CI](https://github.com/Hafiz-IIT/exim-copilot-core/actions/runs/51448456230) — success |
| agency-qa-orchestrator | 97a89327ee4e431e62a0b642a39ff9c6efb014a5 | Prevent empty requirements from passing the delivery-ready gate | [CI/tests](https://github.com/Hafiz-IIT/agency-qa-orchestrator/actions/runs/51448367014) — success |
| agency-qa-orchestrator | 69c8937fa698ef2c7c8ec0c6ec4f6cf31944f3de | Preserve full evidence-gated delivery-orchestrator ambition in roadmap | [CI](https://github.com/Hafiz-IIT/agency-qa-orchestrator/actions/runs/51448486177) — success |
| exim-multimodal-cargo-framework-paper | c7512d77e381943df333fe5d57eac343e83ecfc4 | Preserve the multimodal document, cargo, sensor and human-review target architecture | [Manuscript integrity](https://github.com/Hafiz-IIT/exim-multimodal-cargo-framework-paper/actions/runs/51448469952) — success |
| koopman-control-paper | a5bf5b2ba735dafcb747d010f58edcbe2d51fc46 | Preserve the broader data-driven Koopman modeling and control research trajectory | [Manuscript integrity](https://github.com/Hafiz-IIT/koopman-control-paper/actions/runs/51448504123) — success |

These checks establish that the configured tests or integrity workflows passed on the recorded PR heads. They do not establish production readiness, scientific validity, or external replication. The project roadmaps deliberately preserve future ambition separately from current implementation.

## Engineering strengthening pass — 2026-12-24

| Repository | Squash-merge commit | Change | PR-head verification |
|---|---|---|---|
| agent-evidence-probes | cc547c3e4bdf4cbd543a1a05bebec3173bc9f867 | Prevent one source from inflating independent support through multiple group labels; validate independence threshold type | [unit tests](https://github.com/Hafiz-IIT/agent-evidence-probes/actions/runs/51450151356) and [dataset validation](https://github.com/Hafiz-IIT/agent-evidence-probes/actions/runs/51450150994) — success |
| secure-doc-rag-agent | 4d5dca6a9abdddb0e2658e4af3c8e2a33bfb218e | Require signed, expiring retrieval-scope capabilities; reject forged, tampered, expired and untrusted scopes | [unit tests](https://github.com/Hafiz-IIT/secure-doc-rag-agent/actions/runs/51450160286) and [unit tests](https://github.com/Hafiz-IIT/secure-doc-rag-agent/actions/runs/51450160137) — success |
| exim-copilot-core | 36de9ff857b3733c224bd2f3b2a792d15038c8ab | Invalidate prior verification when new document evidence or a discrepancy is recorded | [unit tests](https://github.com/Hafiz-IIT/exim-copilot-core/actions/runs/51450307244) and [unit tests](https://github.com/Hafiz-IIT/exim-copilot-core/actions/runs/51450297084) — success |
| EXIM-AI-Evidence-Gated-Autonomy | e6bf9ca115ef4885e65695a53ad35ea4117ba468 | Close low-risk provenance-integrity bypasses; enforce duplicate/corrupt evidence precedence and regression coverage; generate benchmark artifacts before verification | [Full manuscript/benchmark workflow](https://github.com/Hafiz-IIT/EXIM-AI-Evidence-Gated-Autonomy/actions/runs/51450015875) — success |

The capability signature in secure-doc-rag-agent protects the integrity of authorization scope claims; it does not authenticate the principal. The trusted issuer must authenticate identity before issuing a capability. Source independence labels in agent-evidence-probes remain caller-supplied metadata, and the support score remains heuristic. EXIM Copilot remains an in-memory workflow prototype. These changes do not establish production readiness or external validation.

| residual-rl-linear-priors | 46a93c6184131903d3a754b956c9ffe90e14ecf0 | Add tabular Q-learning residual policy, bounded action set, seeded training, matched held-out disturbance evaluator and tests; clarify evidence limits in README/status/protocol | [CI run 51452167362](https://github.com/Hafiz-IIT/residual-rl-linear-priors/actions/runs/51452167362) — success |

## Important interpretation boundary

CI verification means the repository's configured checks passed at the recorded current HEAD. It does **not** mean the research claims are externally validated, production deployed, scientifically peer reviewed, or safe for consequential real-world use.

The portfolio therefore keeps the evidence ladder explicit:

**concept → architecture → implementation → tested → reproducible → experimentally validated → externally validated → deployed**


## Real-data and API integration batch — 2026-12-24

The following integrations are now merged. Their deterministic connector tests passed on the exact PR-head commits. **These checks validate client behaviour against controlled fixtures; they do not mean the scheduled live API smoke workflows have already executed successfully.** Live endpoint status remains pending until those workflows produce artifacts.

| Repository | Squash-merge commit | Real source / integration | PR-head verification | Boundary |
|---|---|---|---|---|
| exim-document-truth-bench | 7eb76d20808b67f1c763d1cff3be1e902b495858 | UN Comtrade public preview API + World Bank Indicators API (customs LPI); bounded retry/backoff, schema validation, hash-addressed snapshots | [PR #7 checks](https://github.com/Hafiz-IIT/exim-document-truth-bench/pull/7) — success | Aggregate context only; not individual shipment-document truth |
| traffic-incident-routing-lab | ec11e0a60ef3e4d68f72704ae491e685d3a05911 | OpenStreetMap OSRM Route API; coordinate/response validation, timeout/retry, GeoJSON route result | [PR #6 checks](https://github.com/Hafiz-IIT/traffic-incident-routing-lab/pull/6) — success | Road-network baseline, not live traffic, port queues or production dispatch |
| cold-chain-digital-twin | 21e2e709882059742feee1072024d8a9d7461ec0 | Open-Meteo Historical Weather API; hourly ambient temperature ingestion, source URL/timestamp/hash, weather-driven simulation | [PR #5 checks](https://github.com/Hafiz-IIT/cold-chain-digital-twin/pull/5) — success | Reanalysis ambient temperature, not measured cargo/container telemetry; thermal model remains uncalibrated |
| hafs-os-core | 5ac539b0b0b020b796c4fe60366496130c5ee87 | Added cited literature/research-design audit and arXiv readiness review | [PR #9 checks](https://github.com/Hafiz-IIT/hafs-os-core/pull/9) — success | Research review does not establish novelty, independent replication or publication acceptance |

The research audit is available at [docs/EXIM_RESEARCH_LITERATURE_AUDIT_2026-12.md](docs/EXIM_RESEARCH_LITERATURE_AUDIT_2026-12.md). The source-specific connector contracts and limitations are documented in each integration repository. No profile README or education wording was changed.


| secure-doc-rag-agent | cd84f27d616575beb7b8e0c01192552038c2ee63 | Local PDF text/OCR ingestion, page-level provenance, SHA-256 document identity, HMAC pseudonymization of selected identifiers, and tenant/sensitivity-aware RAG ingestion | [PR #7 checks](https://github.com/Hafiz-IIT/secure-doc-rag-agent/pull/7) — success | Pipeline tested on generated PDF fixtures only; no private operational PDFs have been ingested yet; OCR output is not ground truth and redaction is incomplete |
| secure-doc-rag-agent | b7518bbbb5f7b3b198846f94a3818ec297469ae7 | Add end-to-end image-only PDF OCR test using the real Tesseract binary in CI | [PR #8 checks](https://github.com/Hafiz-IIT/secure-doc-rag-agent/pull/8) — success | Generated scanned fixture only; no real operational PDFs ingested; OCR output remains unverified ground truth |

| exim-document-truth-bench | 2117dd2584ecd061c19c40a7f2f16cfb4ad014f9 | Public document dataset/license register: DocILE, FUNSD, SROIE, CORD, DocVQA and model-baseline boundaries | CI success | DocILE requires research access approval; no dataset has been downloaded into this repo |
| exim-document-truth-bench | 5ff6132e9dda561951234eec143ddd3e1dd76c51 | Real EXIM document annotation, ground-truth hierarchy, shipment-level splits and correlated-failure evaluation protocol | CI success | Protocol only; no permissioned shipment corpus or independent labels yet |

| exim-document-truth-bench | 72dae3166621ac4282de64250e37f2c565c25a67 | FUNSD Tesseract OCR baseline harness with CER/WER, token precision/recall and conditional box-IoU; official terms-gated download; DocILE official-token downloader and OCR field-text coverage diagnostic | [PR #8 CI](https://github.com/Hafiz-IIT/exim-document-truth-bench/pull/8) — all checks success | No dataset files included and no real-dataset scores claimed; FUNSD terms must be accepted before download; DocILE requires approved research token |
