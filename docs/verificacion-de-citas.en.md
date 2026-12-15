[Español](verificacion-de-citas.md) · **English**

# Citation verification

> Evidence label in this translation: `[to verify]` = `[por verificar]` in the Spanish original.

A pretty bibliography is not a verified bibliography. Before delivery, every reference list passes through this gate.

## Mechanical verification

1. **DOI against Crossref:** each DOI exists and its title, authors, and year match the cited record.
2. **Retractions and corrections:** check the update field of the record (`update-to` in Crossref) and, for weighty citations, the publisher's page.
3. **Complete metadata:** journal, volume, and pages are compared against the full record; a delegate may read the source and still copy its metadata wrong.
4. **Complete authors in the internal record:** no style rules over the stored record; "et al." and abbreviations are presentation choices of each style (APA, Vancouver, Chicago, MLA, IEEE…), not of the record. An incomplete record is completed from the primary source or withdrawn. See [estilos-de-citacion.en.md](estilos-de-citacion.en.md).
5. **Duplicates:** the same work cited twice with slightly different records is merged into a single entry.

The tool [../herramientas/verificar_dois.py](../herramientas/verificar_dois.py) does the first pass (existence, title, authors, year, and updates) using only the Python standard library and Crossref's public API. The program focuses the reading; it does not replace it: whatever it flags in red is resolved by a person reading the publisher's page.

```bash
# Loose DOIs
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783 10.1051/fruits/2012029

# One DOI per line in a file
python3 herramientas/verificar_dois.py --archivo dois.txt
```

Pass DOIs raw, with their prefix and unencoded (`10.xxxx/...`): the tool encodes on its own, and an already-encoded DOI can produce a false 404.

## Reading sample

- 100% of the citations that support recommendations, doses, or the conclusion are read in full text.
- Of the rest, a sample of at least 20% chosen at random.
- The sample and its result are noted in the report.

## What happens to what does not verify

- Reference not located or not opened: † mark and reason in one line.
- Source read with authorship unverifiable by any route: out of the bibliography; the claim is supported by another verified source or remains `[to verify]` without supporting any recommendation. The exclusion is noted in the log.
- Broken DOI with a complete journal citation verifiable by another route: the DOI is removed and the honest citation remains.
- Retraction found: it is marked in the text and the claim is withdrawn or re-supported with another source.
