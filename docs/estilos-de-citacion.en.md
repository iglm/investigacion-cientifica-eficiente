[Español](estilos-de-citacion.md) · **English**

# Citation styles: style is presentation, not evidence

No citation style is "the scientific one." APA was born in psychology, Vancouver in medicine, Chicago in history and publishing, MLA in literature, IEEE in engineering. Limiting a method to a single style biases the work toward one discipline and forces every bibliography to be redone by hand when the destination changes: a medical journal, an engineering conference, and a history book do not ask for the same thing.

The house rule is simple: **metadata is stored once, complete and verified; the style only presents it.** Switching from APA to Vancouver should mean swapping a template, not rewriting the research.

## Principle: canonical metadata, interchangeable presentation

1. **Store the complete record:** full authors (no "et al." in the internal record), title, source, year, volume, issue, pages, DOI or stable link, language, and consultation date. That record is the truth; the style decides what gets printed and in what order.
2. **One style per document, declared up front.** Mixing styles in one text is an error; changing styles between documents is normal.
3. **The destination rules:** first the journal, publisher, university, or conference requirement; if none is imposed, choose by discipline (table below) and declare the choice.
4. **Verification does not depend on style:** DOI against Crossref, retractions, and full-text reading happen the same in APA, Vancouver, or Chicago. A pretty style verifies nothing.
5. **Never trim the record to "fit" a style:** if Vancouver abbreviates the journal or IEEE numbers entries, the trimming happens at print time, not in the stored record.

## Which style for which discipline

| Style | System | Typical disciplines and destinations | Distinctive trait |
|---|---|---|---|
| **APA 7** | Author–date in text | Psychology, education, social sciences, agronomy and extension in many Latin American journals | `(Surname, year)`; alphabetical bibliography |
| **Vancouver / ICMJE** | Numeric, order of appearance | Medicine, public health, nursing, clinical nutrition | `[1]`, `[2]`…; journal names abbreviated per NLM |
| **Chicago 18** | Notes and bibliography, or author–date | History, humanities, book publishing, social sciences | Footnotes with full citation the first time |
| **MLA 9** | Author–page | Literature, languages, cultural studies | `(Surname 45)`; works-cited list |
| **IEEE** | Numeric in brackets | Electrical/electronic engineering, computing, telecommunications | `[1]`; conferences and standards with their own format |
| **Harvard** | Author–date (institutional variants) | Economics, management, natural sciences at British and Australian universities | APA-like, but each institution defines its variant |
| **CSE / CBE** | Name–year or citation-sequence | Biology and life sciences | Three official systems to choose from |
| **ACS** | Numeric or author–date | Chemistry | CAS journal abbreviations |
| **AMA** | Superscript numeric | Clinical medicine (JAMA family) | Vancouver-like, with its own title rules |
| **Bluebook / OSCOLA** | Legal notes | Law (US / UK) | Cites statutes and case law, not just articles |
| **ICONTEC / local standards** | Per current national standard | Academic work in Colombia and the region | Check the current edition before applying |

If the destination imposes no style and the discipline is not in the table, the house default is author–date (APA 7) for books and reports, and numeric (Vancouver/IEEE depending on the field) for short articles with many references: numbers save space and do not interrupt reading.

## The same reference in five styles

Example with a real, verified reference from our work (Andrieu et al., 2024, DOI 10.1016/j.agsy.2023.103783). The metadata is identical; only the presentation changes:

- **APA 7:** Andrieu, N., et al. (2024). [Article title]. *Agricultural Systems, 213*, 103783. https://doi.org/10.1016/j.agsy.2023.103783 — in text: (Andrieu et al., 2024).
- **Vancouver:** Andrieu N, et al. [Article title]. Agric Syst. 2024;213:103783. doi:10.1016/j.agsy.2023.103783 — in text: [1].
- **Chicago (notes):** Note: N. Andrieu et al., "[Article title]," *Agricultural Systems* 213 (2024): 103783, https://doi.org/10.1016/j.agsy.2023.103783.
- **MLA 9:** Andrieu, N., et al. "[Article title]." *Agricultural Systems*, vol. 213, 2024, p. 103783.
- **IEEE:** [1] N. Andrieu et al., "[Article title]," *Agric. Syst.*, vol. 213, p. 103783, 2024, doi: 10.1016/j.agsy.2023.103783.

Honest note: in the internal record, authors are complete and the title is literal; "et al." and journal abbreviations are presentation decisions of each style, not of the record.

## Machine formats: BibTeX, BibLaTeX, and CSL

The styles above are for humans. To avoid rewriting bibliographies by hand, metadata is stored in a machine format and the style is generated at the end:

- **BibTeX / BibLaTeX (`.bib`):** the standard for LaTeX and much of engineering, physics, mathematics, and computing. One entry per source with fields (`author`, `title`, `journal`, `year`, `doi`). BibLaTeX extends BibTeX with more source types and languages.
- **CSL (Citation Style Language):** the open style language used by Zotero, Mendeley, and Pandoc. Thousands of ready `.csl` styles exist (APA, Vancouver, Chicago, IEEE, and each journal's own); changing style means changing the `.csl` file, not the data.
- **CSL JSON / RIS:** metadata exchange formats between reference managers (Zotero, EndNote, Mendeley), for moving a library without losing fields.

Recommended house flow:

```text
Verified record (complete metadata)
        │
        ├── .bib  → LaTeX / BibLaTeX → PDF in the destination style
        ├── CSL JSON + .csl style → Pandoc --citeproc → Word/PDF/HTML
        └── Zotero (single library) → exports .bib, CSL JSON, or RIS
```

Minimal BibTeX example:

```bibtex
@article{andrieu2024,
  author  = {Andrieu, N. and others},
  title   = {[Literal article title]},
  journal = {Agricultural Systems},
  volume  = {213},
  pages   = {103783},
  year    = {2024},
  doi     = {10.1016/j.agsy.2023.103783}
}
```

In the real record, `others` is replaced by the full author list verified against Crossref; the example abbreviates only for brevity on this page.

## Choosing in 4 questions

1. **Does the destination impose a style?** Journal, publisher, university, or conference: use that one, no debate. Note the edition (APA 7 is not APA 6; Chicago 18 is not Chicago 17).
2. **Which discipline reads this?** Pick from the table: health → Vancouver/AMA; engineering → IEEE; humanities → Chicago/MLA; social sciences and agronomy → APA/Harvard; law → Bluebook/OSCOLA or local standard.
3. **How many references, how long is the text?** Many references in a short text → numeric. Book or long report where readers follow authors and years → author–date or notes.
4. **What format does the document live in?** LaTeX → BibLaTeX; Word/Markdown/Pandoc → CSL with Zotero; PDF-only delivery → any, generated from the metadata.

The choice and its reason are written in the document record. If the destination changes tomorrow, the bibliography is regenerated from the same verified metadata: minutes, not days.

## Errors this method avoids

- Rewriting the bibliography by hand when changing journals, introducing new errors on every pass.
- Losing authors, DOIs, or pages because "that style does not ask for them": the internal record always keeps everything.
- Presenting APA (or any style) as a synonym for rigor: rigor lives in verification, not punctuation.
- Citing style rules from memory: the current edition of each style is checked in its source (official manual or the `.csl` style from the CSL repository) before applying.
