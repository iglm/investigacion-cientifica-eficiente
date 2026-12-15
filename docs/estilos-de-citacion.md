**Español** · [English](estilos-de-citacion.en.md)

# Estilos de citación: el estilo es presentación, no evidencia

Ningún estilo de citación es «el científico». APA nació en psicología, Vancouver en medicina, Chicago en historia y edición, MLA en literatura, IEEE en ingeniería. Limitar un método a un solo estilo sesga el trabajo hacia una disciplina y obliga a rehacer a mano cada bibliografía cuando el destino cambia: una revista médica, un congreso de ingeniería y un libro de historia no piden lo mismo.

La regla de esta casa es simple: **los metadatos se guardan una sola vez, completos y verificados; el estilo solo los presenta.** Cambiar de APA a Vancouver debe ser cambiar una plantilla, no reescribir la investigación.

## Principio: metadato canónico, presentación intercambiable

1. **Guardar la ficha completa:** autores completos (sin «et al.» en el registro interno), título, fuente, año, volumen, número, páginas, DOI o enlace estable, idioma y fecha de consulta. Esa ficha es la verdad; el estilo decide qué se imprime y en qué orden.
2. **Un estilo por documento, declarado al inicio.** Mezclar estilos en un mismo texto es error; cambiar de estilo entre documentos es normal.
3. **El destino manda:** primero la norma de la revista, editorial, universidad o congreso; si no hay norma impuesta, se elige por disciplina (tabla siguiente) y se declara la elección.
4. **La verificación no depende del estilo:** DOI contra Crossref, retractaciones y lectura en texto completo se hacen igual en APA, Vancouver o Chicago. Un estilo bonito no verifica nada.
5. **Nunca recortar el registro para que «quepa» en un estilo:** si Vancouver abrevia la revista o IEEE numera, el recorte ocurre al imprimir, no en la ficha guardada.

## Qué estilo para qué disciplina

| Estilo | Sistema | Disciplinas y destinos típicos | Rasgo distintivo |
|---|---|---|---|
| **APA 7** | Autor–fecha en el texto | Psicología, educación, ciencias sociales, agronomía y extensión en muchas revistas latinoamericanas | `(Apellido, año)`; bibliografía alfabética |
| **Vancouver / ICMJE** | Numérico por orden de aparición | Medicina, salud pública, enfermería, nutrición clínica | `[1]`, `[2]`…; revistas abreviadas según NLM |
| **Chicago 18** | Notas y bibliografía, o autor–fecha | Historia, humanidades, edición de libros, ciencias sociales | Notas al pie con cita completa la primera vez |
| **MLA 9** | Autor–página | Literatura, lenguas, estudios culturales | `(Apellido 45)`; lista de obras citadas |
| **IEEE** | Numérico entre corchetes | Ingeniería eléctrica, electrónica, computación, telecomunicaciones | `[1]`; conferencias y normas con formato propio |
| **Harvard** | Autor–fecha (variantes por institución) | Economía, administración, ciencias naturales en universidades británicas y australianas | Parecido a APA, pero cada institución define su variante |
| **CSE / CBE** | Nombre–año o secuencia-cita | Biología y ciencias de la vida | Tres sistemas oficiales a elegir |
| **ACS** | Numérico o autor–fecha | Química | Abreviaturas de revista CAS |
| **AMA** | Numérico sobrescrito | Medicina clínica (JAMA y familia) | Como Vancouver, con reglas propias de títulos |
| **Bluebook / OSCOLA** | Notas jurídicas | Derecho (EE. UU. / Reino Unido) | Cita de normas y jurisprudencia, no solo artículos |
| **ICONTEC / normas locales** | Según norma nacional vigente | Trabajos académicos en Colombia y la región | Verificar edición vigente antes de aplicar |

Si el destino no impone estilo y la disciplina no está en la tabla, la elección por defecto de esta casa es autor–fecha (APA 7) para libros e informes, y numérico (Vancouver/IEEE según el campo) para artículos cortos con muchas referencias: el número ahorra espacio y no interrumpe la lectura.

## La misma referencia en cinco estilos

Ejemplo con una referencia real y verificada de nuestro trabajo (Andrieu et al., 2024, DOI 10.1016/j.agsy.2023.103783). Los metadatos son idénticos; solo cambia la presentación:

- **APA 7:** Andrieu, N., et al. (2024). [Título del artículo]. *Agricultural Systems, 213*, 103783. https://doi.org/10.1016/j.agsy.2023.103783 — en el texto: (Andrieu et al., 2024).
- **Vancouver:** Andrieu N, et al. [Título del artículo]. Agric Syst. 2024;213:103783. doi:10.1016/j.agsy.2023.103783 — en el texto: [1].
- **Chicago (notas):** Nota: N. Andrieu et al., «[Título del artículo]», *Agricultural Systems* 213 (2024): 103783, https://doi.org/10.1016/j.agsy.2023.103783.
- **MLA 9:** Andrieu, N., et al. «[Título del artículo]». *Agricultural Systems*, vol. 213, 2024, p. 103783.
- **IEEE:** [1] N. Andrieu et al., «[Título del artículo]», *Agric. Syst.*, vol. 213, p. 103783, 2024, doi: 10.1016/j.agsy.2023.103783.

Nota honesta: en la ficha interna los autores van completos y el título va literal; el «et al.» y las abreviaturas de revista son decisiones de presentación de cada estilo, no del registro.

## Formatos de máquina: BibTeX, BibLaTeX y CSL

Los estilos anteriores son para humanos. Para no reescribir bibliografías a mano se guardan los metadatos en un formato de máquina y se genera el estilo al final:

- **BibTeX / BibLaTeX (`.bib`):** el estándar de LaTeX y de gran parte de ingeniería, física, matemáticas y computación. Una entrada por fuente con campos (`author`, `title`, `journal`, `year`, `doi`). BibLaTeX amplía BibTeX con más tipos de fuente e idiomas.
- **CSL (Citation Style Language):** el lenguaje abierto de estilos que usan Zotero, Mendeley y Pandoc. Hay miles de estilos `.csl` listos (APA, Vancouver, Chicago, IEEE y los de cada revista); cambiar de estilo es cambiar el archivo `.csl`, sin tocar los datos.
- **CSL JSON / RIS:** formatos de intercambio de metadatos entre gestores (Zotero, EndNote, Mendeley). Sirven para mover la biblioteca sin perder campos.

Flujo recomendado en esta casa:

```text
Ficha verificada (metadatos completos)
        │
        ├── .bib  → LaTeX / BibLaTeX → PDF con el estilo del destino
        ├── CSL JSON + estilo .csl → Pandoc --citeproc → Word/PDF/HTML
        └── Zotero (biblioteca única) → exporta .bib, CSL JSON o RIS
```

Ejemplo mínimo en BibTeX:

```bibtex
@article{andrieu2024,
  author  = {Andrieu, N. and others},
  title   = {[Título literal del artículo]},
  journal = {Agricultural Systems},
  volume  = {213},
  pages   = {103783},
  year    = {2024},
  doi     = {10.1016/j.agsy.2023.103783}
}
```

En el registro real, `others` se reemplaza por la lista completa de autores verificada contra Crossref; el ejemplo abrevia solo por brevedad de esta página.

## Método de elección en 4 preguntas

1. **¿El destino impone estilo?** Revista, editorial, universidad o congreso: se usa ese, sin discutir. Se anota la edición (APA 7 no es APA 6; Chicago 18 no es Chicago 17).
2. **¿Qué disciplina lee esto?** Se elige de la tabla: salud → Vancouver/AMA; ingeniería → IEEE; humanidades → Chicago/MLA; sociales y agronomía → APA/Harvard; derecho → Bluebook/OSCOLA o norma local.
3. **¿Cuántas referencias y qué tan largo es el texto?** Muchas referencias en texto corto → numérico. Libro o informe largo donde el lector sigue autores y años → autor–fecha o notas.
4. **¿En qué formato vive el documento?** LaTeX → BibLaTeX; Word/Markdown/Pandoc → CSL con Zotero; entrega solo PDF → cualquiera, generado desde los metadatos.

La elección y su motivo quedan escritos en la ficha del documento. Si mañana el destino cambia, se regenera la bibliografía desde los mismos metadatos verificados: minutos, no días.

## Errores que este método evita

- Reescribir la bibliografía a mano al cambiar de revista, introduciendo errores nuevos en cada pasada.
- Perder autores, DOI o páginas porque «ese estilo no los pide»: el registro interno siempre guarda todo.
- Presentar APA (o cualquier estilo) como sinónimo de rigor: el rigor está en la verificación, no en la puntuación.
- Citar normas de memoria: la edición vigente de cada estilo se consulta en su fuente (manual oficial o estilo `.csl` del repositorio CSL) antes de aplicar.
