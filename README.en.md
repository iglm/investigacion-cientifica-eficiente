# Efficient Scientific Research

**Español:** [README.md](README.md)

An open, reproducible method for answering questions with real evidence: no invented citations, no aimless searching, and no opinion dressed up as data.

Author: **Lucas Mateo Tabares Franco**

## The idea in one sentence

> Every important claim must be traceable to a source that was opened and read in the session, with its evidence strength labeled and its access date recorded.

## Non-negotiable principles

1. **The question leads.** Write the exact question and what decision depends on it before searching.
2. **Nothing is cited from memory.** Only what was opened and read in the session gets cited.
3. **Search engines discover; they do not prove.** Snippets and aggregators supply candidates; the source itself is the evidence.
4. **The table beats the headline.** Every figure is read in the exact table or passage behind it.
5. **Labeled evidence.** Every applied claim carries `[direct]`, `[extrapolation]`, or `[to verify]`.
6. **Negative results count.** Null, contradictory, and empty findings are reported with the same detail as positive ones.
7. **An honest gap beats an invention.** "Could not be verified," with the reason, is worth more than a made-up answer.
8. **Producers do not approve themselves.** A different verifier checks the citations behind the conclusion.
9. **Numbers are computed by program.** Sums, conversions, and cross-checks are not done in your head.
10. **Closed budget.** Each search front has a cap; when it is reached, deliver the partial result and mark what is missing.

## The 7-step flow

1. **Question** — exact question, dependent decision, stopping criterion.
2. **Plan** — 3–5 non-overlapping fronts, each with its own question, scope, and budget of 8–12 searches.
3. **Lane-based search** — local/national → regional → global → institutional → regulatory.
4. **Reading** — open the source itself; full text for anything carrying weight.
5. **Judgment** — rank by strength, triangulate key figures, label evidence, record conflicts.
6. **Verification** — DOIs against Crossref, retractions, citation sampling, number reconciliation.
7. **Delivery** — answer with linked sources, conflicts, gaps, and what remains unverified.

Full detail (Spanish): [docs/metodo-completo.md](docs/metodo-completo.md).

## Citation verification tool

[herramientas/verificar_dois.py](herramientas/verificar_dois.py) is a free, standard-library-only Python tool that checks DOIs against Crossref: existence, title, authors, year, and registered updates (retractions and corrections).

```bash
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783
python3 herramientas/verificar_dois.py --archivo dois.txt
```

## Status and privacy

- Status: a method in active use and continuous improvement; this repository is its public, generalizable version.
- Privacy: no personal data, credentials, private paths, or restricted third-party material. Examples are generic or fictional and marked as such.
- License: [MIT](LICENSE).
