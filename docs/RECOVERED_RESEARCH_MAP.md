# Recovered Research Publication Map

This file preserves the research-paper directions recovered from the older ChatGPT exports. It is a planning/evidence index, **not** a claim that any title below is published, peer reviewed, or already experimentally validated.

## A. Startup-safe AI / intelligent systems
1. Sustainable AI-driven Ecosystems: A Multilayered Approach to Scalable Innovation
2. Human-Centered AI Design for Inclusive Digital Platforms
3. Adaptive Recommendation Frameworks Using Hybrid Reinforcement Learning
4. Privacy-Preserving Architectures for Intelligent Consumer Applications
5. Multilayer Innovation Systems: A Conceptual Framework for Next-Generation Startups
6. The Future of Digital Trust: Secure Data Interactions in User-Centric Platforms
7. Interdisciplinary Convergence: Blending Social Sciences and AI for Market Transformation
8. Framework for Ethical AI Deployment in Consumer-Oriented Systems
9. User Behavior Modeling with Adaptive Feedback Loops
10. Bridging Research and Entrepreneurship: A Model for Innovation in Emerging Economies
11. Scalable Architectures for Distributed Intelligent Agents
12. Human–AI Symbiosis: Toward Next-Generation Consumer Applications
13. Modular AI Frameworks for Multi-Vertical Startup Innovation
14. Gamified AI Interfaces for Sustainable User Engagement
15. Resilient Startup Ecosystems: A Data-Driven Perspective on Innovation in Resource-Constrained Settings

## B. Diversified applied research
16. Smart Urban Infrastructures: AI-Enabled City Optimization
17. Digital Twins for Healthcare and Wellness Applications
18. Blockchain-Enhanced Education Ecosystems
19. AI for Climate Change: Modeling Micro-Level Energy Efficiency
20. Neuro-Symbolic Systems for Explainable AI
21. The Future of Human–Machine Collaboration in Knowledge Work
22. AI-Powered Early Warning Systems for Public Health
23. Adaptive Learning Platforms with Multimodal Interfaces
24. Fairness and Bias in Large-Scale AI Models: A Comparative Analysis
25. Ethical and Legal Dimensions of Autonomous Systems

## C. Linear models + robotics + reinforcement learning
26. Residual Reinforcement Learning with Linear Statistical Priors for Robotic Automation
27. Koopman-Based Linear Embeddings for Control of Automated Agents
28. Bayesian Linear Models as Priors for Safe Reinforcement Learning in Robotics
29. Hybrid Control Architectures: Merging LQR and Deep RL for Robust Robot Autonomy
30. Sample Efficiency in Robot Control via Linear State-Space Models with Adaptive RL
31. Uncertainty-Aware Reinforcement Learning with Linear Statistical Dynamics
32. Towards Interpretable RL for Robotics through Linear Statistical Modeling
33. Control Barrier Functions with Linear Model Residuals for Safe Robot Automation
34. Multi-Agent Coordination via Linear Statistical Models and Reinforcement Learning
35. Bridging Classical Control and Modern AI: A Unified Framework for Automated Agents

## Earlier technical variants also recovered
- Residual Reinforcement Learning on Linear Control Priors for Sample-Efficient Robotic Automation
- Koopman-Guided Linear Controllers with Neural Lifts for Robust Manipulation
- Bayesian Linear Dynamics Priors for Safe and Sample-Efficient Model-Based RL in Robotics
- Bridging Classical Control and Deep RL: A Practical Framework for Autonomous Agents

## Publication rule
A title moves toward an arXiv/Zenodo preprint only after:
1. a concrete research question is frozen;
2. an implementation or dataset exists;
3. baselines are defined;
4. experiments are run;
5. results and negative findings are recorded;
6. the manuscript clearly distinguishes proposals from measured evidence.

This prevents a project idea from being misrepresented as completed research.

## Current portfolio titles and implementation-aligned descriptions

The historical titles above are preserved as recovered research ideas. The current public portfolio uses the following narrower titles so the name of a manuscript does not imply methods that the companion code does not yet implement.

| Recovered research direction | Current evidence-aligned title | Current implementation boundary |
|---|---|---|
| Residual reinforcement learning with linear priors | **Bounded Nonlinear Residual Control Around a Linear Baseline** | Fixed deterministic residual in a scalar simulator; no trained RL policy yet. |
| Koopman-based linear embeddings for control | **Koopman-Lifted Prediction of Scalar Nonlinear Dynamics** | Polynomial EDMD-style prediction on synthetic scalar maps; no physical controller or MPC validation. |
| Bayesian safe reinforcement learning | **Gaussian Uncertainty-Based Action Gating for Scalar Control** | Scalar Normal-Normal posterior and interval heuristic; no sequential RL or formal safety certificate. |
| Hybrid LQR and deep RL control | **Linear Feedback with Bounded Nonlinear Residual Control** | Proportional-feedback baseline plus fixed cubic residual; no Riccati solution or trained deep-RL policy. |

A broader research direction may remain aspirational. Public titles, abstracts and claims should describe the current artifact first, then label proposed extensions as future work.
