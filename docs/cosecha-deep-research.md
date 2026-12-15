**Español** · [English](cosecha-deep-research.en.md)

# Cosecha de ideas de deep-research (2026-12-15)

Autor: **Lucas Mateo Tabares Franco**

Revisión de 10 proyectos `deep-research` de GitHub. Veredicto: no adoptar ninguno entero; cosechar ideas con código y texto propios, con crédito, y mantener 3 forks en observación. Ninguno verifica retractaciones, citas contra fuente primaria ni bibliografías en el estilo del destino como exige este método; varios dependen de APIs pagas.

## Forks en observación

| Fork | Upstream | Licencia | Uso |
|---|---|---|---|
| https://github.com/iglm/gpt-researcher | assafelovic/gpt-researcher | Apache-2.0 | Árbol de subpreguntas, MCP, documentos locales |
| https://github.com/iglm/local-deep-research | LearningCircuit/local-deep-research | MIT | Privacidad local, control de salida de red, arXiv/PubMed |
| https://github.com/iglm/storm | stanford-oval/storm | MIT | Preguntas por perspectivas e índice primero |

Notificaciones silenciadas (`ignored: true`). Sin instalar ni ejecutar código ajeno; sin sincronizar automáticamente.

## 5 ideas cosechadas

1. **Perspectivas antes de buscar (STORM, MIT).** Generar preguntas desde varias perspectivas —dominio, economía, sanidad/riesgo, normativa y contraejemplos— y armar el índice antes de buscar. Entra como paso formal del plan por frentes.
2. **Árbol de subpreguntas con presupuesto por rama (GPT Researcher, Apache-2.0).** Plan → buscar en paralelo → agregar con citas; entrada MCP compatible con flujos de agentes sin adoptar el framework.
3. **Control de salida de red (local-deep-research, MIT).** Para temas sensibles: búsqueda académica local/privada (arXiv, PubMed, buscador propio) y registro de qué sale a la nube.
4. **Benchmark propio (idea de evaluación de open_deep_research, MIT, archivado).** Preguntas doradas de trabajos reales; medir si las citas resuelven, si hay retractaciones y si cada cifra quedó bien etiquetada.
5. **Verificación cruzada y trazabilidad (SkyworkAI/DeepResearchAgent, MIT; iflytek/DeepResearch, Apache-2.0).** Modelo grande/modelo pequeño y cada afirmación rastreable hasta su fuente, con verificador distinto del productor.

## Descartados y por qué

- bytedance/deer-flow (MIT): harness multiagente enorme, duplica infraestructura propia.
- Alibaba-NLP/DeepResearch (Apache-2.0): atado a su modelo, poco reutilizable tal cual.
- langchain-ai/open_deep_research (MIT): archivado; solo idea de benchmark.
- zilliztech/deep-searcher (Apache-2.0): RAG privado con Milvus; ya hay índice vectorial propio.
- spring-ai-alibaba/deepresearch (Apache-2.0): stack Java/Spring ajeno.
- iflytek/DeepResearch (Apache-2.0): proyecto pequeño; solo idea de verificación cruzada.

Crédito: ideas de los proyectos citados, bajo sus licencias MIT/Apache-2.0; texto y código de esta cosecha son propios.
