[Español](cosecha-deep-research.md) · **English**

# Deep-research idea harvest (2026-12-15)

Author: **Lucas Mateo Tabares Franco**

Review of 10 GitHub `deep-research` projects. Verdict: adopt none wholesale; harvest ideas with original code and text, with credit, and keep 3 observation forks. None verifies retractions, citations against primary sources, or bibliographies in the destination style as this method requires; several depend on paid APIs.

## Observation forks

| Fork | Upstream | License | Use |
|---|---|---|---|
| https://github.com/iglm/gpt-researcher | assafelovic/gpt-researcher | Apache-2.0 | Sub-question tree, MCP, local documents |
| https://github.com/iglm/local-deep-research | LearningCircuit/local-deep-research | MIT | Local privacy, network egress control, arXiv/PubMed |
| https://github.com/iglm/storm | stanford-oval/storm | MIT | Perspective questions and outline first |

Notifications muted (`ignored: true`). No third-party code installed or run; no automatic syncing.

## 5 harvested ideas

1. **Perspectives before searching (STORM, MIT).** Generate questions from several perspectives —domain, economics, health/risk, regulation, and counterexamples— and build the outline before searching. This becomes a formal step in front planning.
2. **Sub-question tree with a budget per branch (GPT Researcher, Apache-2.0).** Plan → search in parallel → aggregate with citations; MCP entry compatible with agent workflows without adopting the framework.
3. **Network egress control (local-deep-research, MIT).** For sensitive topics: local/private academic search (arXiv, PubMed, self-hosted search) and a record of what leaves to the cloud.
4. **Own benchmark (evaluation idea from open_deep_research, MIT, archived).** Golden questions from real work; measure whether citations resolve, whether retractions exist, and whether each figure is correctly labeled.
5. **Cross-verification and traceability (SkyworkAI/DeepResearchAgent, MIT; iflytek/DeepResearch, Apache-2.0).** Large/small model checks and every claim traceable to its source, with a verifier distinct from the producer.

## Discarded and why

- bytedance/deer-flow (MIT): huge multi-agent harness, duplicates own infrastructure.
- Alibaba-NLP/DeepResearch (Apache-2.0): tied to its model, little reusable as-is.
- langchain-ai/open_deep_research (MIT): archived; benchmark idea only.
- zilliztech/deep-searcher (Apache-2.0): private RAG with Milvus; own vector index already exists.
- spring-ai-alibaba/deepresearch (Apache-2.0): foreign Java/Spring stack.
- iflytek/DeepResearch (Apache-2.0): small project; cross-verification idea only.

Credit: ideas from the cited projects under their MIT/Apache-2.0 licenses; text and code in this harvest are original.
