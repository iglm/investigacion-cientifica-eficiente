[Español](README.md) · **English**

# Efficient Scientific Research

An open, reproducible method for answering questions with real evidence: no invented citations, no aimless searching, and no opinion dressed up as data.

Author: **Lucas Mateo Tabares Franco**

## The idea in one sentence

> Every important claim must be traceable to a source that was opened and read in the session, with its strength of evidence labelled and its consultation date recorded.

Think of a labelled sack: it is not enough that the contents look good; the label says which lot it came from, how much it weighs, who checked it, and how reliable it is. A figure without a source is an unlabelled sack: it may be fine, but nobody should sell it as verified.

## What it solves

- Questions that need a defensible answer, not just a fast one.
- Figures, doses, effects and recommendations that someone will use to decide.
- Literature scattered across languages, countries and institutions.
- Work with AI agents, where the typical risk is citing from memory, summarizing a summary, or inventing a plausible reference.
- Deliverables that must show what was found, what was not found, and what remains to be verified.

## Non-negotiable principles

1. **The question rules.** Before searching, write the exact question and what would change in the recommendation depending on the answer.
2. **Nothing is cited from memory.** Only cite what was opened and read in the session.
3. **Search engines discover; they do not prove.** Search snippets and aggregators provide candidates; the evidence is the source itself.
4. **The table beats the headline.** Every figure is read in the exact table or passage that supports it.
5. **Labelled evidence.** Every applied claim carries `[direct]`, `[extrapolation]` or `[to verify]` (in Spanish: `[directa]`, `[extrapolación]`, `[por verificar]`).
6. **Negative results are reported too.** Null, contradictory and empty results get the same detail as positive ones.
7. **An honest gap beats an invention.** "Could not be verified", with the reason, is worth more than an invented answer.
8. **The producer does not approve their own work.** A different verifier checks the citations that support the conclusion.
9. **Numbers are computed with a program.** Sums, conversions and cross-checks are not done in your head.
10. **Closed budget.** Each search front has a cap; when it is reached, deliver the partial result and mark what is missing.

## The flow in 7 steps

| Step | What is done | Verifiable product |
|---|---|---|
| 1. Question | Write the exact question, the decision that depends on it, and the closing criterion | Question and objective stopping rule in writing |
| 2. Plan | Split into 3–5 non-overlapping fronts, each with its question, scope and a budget of 8–12 searches | Front plan |
| 3. Lane searching | Move from local to global: national → regional → worldwide → institutional → regulatory | Log with the exact string used in each database |
| 4. Reading | Open the source itself; full text for anything supporting weighty claims | Source cards with consultation date |
| 5. Judgement | Rank by strength, triangulate key figures, label evidence, record conflicts | Evidence matrix |
| 6. Verification | DOIs against Crossref, retractions, citation sampling, number reconciliation | Verification report |
| 7. Delivery | Answer with linked sources, conflicts, gaps and what remained unverified | Final report with search log |

Full detail: [docs/metodo-completo.en.md](docs/metodo-completo.en.md).

## Lane searching

Efficiency comes from searching in the right order, not from searching more:

1. **Local/national lane:** evidence measured in the decision context. In Colombian agriculture, for example, the Biblioteca Agropecuaria de Colombia and the sector's research centres; in another country or domain, its institutional equivalent.
2. **Regional lane:** regional indexes and repositories (in Latin America: SciELO, Redalyc, Dialnet, LA Referencia). Never skipped without a written reason.
3. **Worldwide lane:** global indexes according to the domain (PubMed, OpenAlex, Crossref, AGRIS, Semantic Scholar, CORE).
4. **Institutional lane:** libraries and subscriptions available for full text behind paywalls.
5. **Regulatory lane:** norms, resolutions and case law in the official source when the question is legal or regulatory.

Queries are designed with the domain's controlled vocabulary (thesauri such as AGROVOC in agriculture) and the scientific name alongside the common name when applicable. For each key source, citations are hunted in both directions: its references and who cites it.

Detail: [docs/carriles-de-busqueda.en.md](docs/carriles-de-busqueda.en.md).

## Evidence labels

| Label | Meaning |
|---|---|
| `[direct]` | Measured in the same decision context (same country, crop, population or system) |
| `[extrapolation]` | Measured in another context and applied with declared caution |
| `[to verify]` | Claim without a verified source yet; it supports no recommendation |

Detail: [docs/etiquetas-de-evidencia.en.md](docs/etiquetas-de-evidencia.en.md).

## Citation verification

Before delivery, every reference list goes through mechanical verification:

- Each DOI is validated against Crossref: it exists, and title, authors and year match.
- The updates field is checked: registered retractions and corrections.
- A reference whose authorship cannot be verified by any route does not enter the bibliography.
- 100% of the citations supporting recommendations are read in full text; of the rest, a sample of at least 20%.

[herramientas/verificar_dois.py](herramientas/verificar_dois.py) is a free tool, standard library only, that does the first pass against Crossref.

```bash
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783
python3 herramientas/verificar_dois.py --archivo dois.txt
```

Detail: [docs/verificacion-de-citas.en.md](docs/verificacion-de-citas.en.md).

## Citation styles

No style is "the scientific one": APA comes from psychology, Vancouver from medicine, Chicago from history, MLA from literature, IEEE from engineering. Metadata is stored once, complete and verified; the style only presents it, chosen by destination and discipline. With BibTeX/BibLaTeX and CSL (Zotero, Pandoc) the bibliography is generated, not rewritten by hand.

Detail: [docs/estilos-de-citacion.en.md](docs/estilos-de-citacion.en.md).

## Templates

- [plantillas/bitacora-busqueda.en.md](plantillas/bitacora-busqueda.en.md) — route travelled, exact strings and documented gaps.
- [plantillas/ficha-fuente.en.md](plantillas/ficha-fuente.en.md) — one card per source read.
- [plantillas/informe-investigacion.en.md](plantillas/informe-investigacion.en.md) — delivery structure with conflicts and gaps.

## Example

[ejemplos/ejemplo-pregunta.en.md](ejemplos/ejemplo-pregunta.en.md) shows the method applied to a generic question, with fictitious data marked as fictitious.

## Use with AI agents

The method is also designed for agents: the standard is copied into the assignment, each front has a budget, the producer does not approve their own work, and any delivery without a list of conflicts and gaps is returned unread beyond that point. Final judgement against the source is not delegated.

## Status and privacy

- Status: a method in use and under continuous improvement; this repository is its public, generalizable version.
- Privacy: it contains no personal data, credentials, private paths or third-party material under restricted rights. Examples are generic or fictitious and are marked as such.
- Licence: [MIT](LICENSE). Use it, adapt it to your domain, and share your improvements.

## How to cite

Tabares Franco, L. M. (2026). *Investigación científica eficiente: método abierto de búsqueda, verificación y etiquetado de evidencia* [Efficient scientific research: an open method for searching, verification and evidence labelling]. GitHub. https://github.com/iglm/investigacion-cientifica-eficiente

## Improvements 2026-12-15

- [benchmark-citas](docs/benchmark-citas.en.md)
- [bibliografia-csl](docs/bibliografia-csl.en.md)
- [ejemplos-disciplinas](docs/ejemplos-disciplinas.en.md)
- [red-local-egress](docs/red-local-egress.en.md)
- [grafo-enlaces](docs/grafo-enlaces.en.md)
- [flujo-diario](docs/flujo-diario.en.md)
- [metodologia-auditorias](docs/metodologia-auditorias.en.md)

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>
