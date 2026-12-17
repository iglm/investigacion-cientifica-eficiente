<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Investigación científica eficiente

Método abierto y reproducible para responder preguntas con evidencia real, sin inventar citas, sin perder tiempo en búsquedas sin rumbo y sin presentar una opinión como si fuera un dato.

Autor: **Lucas Mateo Tabares Franco**

## La idea en una frase

> Cada afirmación importante debe poder rastrearse hasta una fuente abierta, leída en la sesión, con su fuerza de evidencia etiquetada y su fecha de consulta registrada.

Piénselo como un costal rotulado: no basta con que el contenido parezca bueno; el rótulo dice de qué lote salió, cuánto pesa, quién lo verificó y qué tan confiable es. Una cifra sin fuente es un costal sin rótulo: puede estar bien, pero nadie debería venderlo como verificado.

## Qué resuelve

- Preguntas que necesitan una respuesta defendible, no solo rápida.
- Cifras, dosis, efectos y recomendaciones que alguien va a usar para decidir.
- Literatura dispersa en varios idiomas, países e instituciones.
- Trabajo con agentes de IA, donde el riesgo típico es citar de memoria, resumir un resumen o inventar una referencia plausible.
- Entregas que deben mostrar qué se encontró, qué no se encontró y qué quedó por verificar.

## Principios no negociables

1. **La pregunta manda.** Antes de buscar se escribe la pregunta exacta y qué cambiaría en la recomendación según la respuesta.
2. **Nada se cita de memoria.** Solo se cita lo abierto y leído en la sesión.
3. **El buscador descubre, no prueba.** Los resúmenes de buscador y los agregadores aportan candidatas; la evidencia es la fuente misma.
4. **La tabla manda sobre el titular.** Cada cifra se lee en la tabla o el pasaje exacto que la sostiene.
5. **Evidencia etiquetada.** Toda afirmación aplicada lleva `[directa]`, `[extrapolación]` o `[por verificar]`.
6. **Lo negativo también se reporta.** Resultados nulos, contradictorios y vacíos van con el mismo detalle que los positivos.
7. **Vacío honesto antes que invención.** «No se pudo verificar», con el motivo, vale más que una respuesta inventada.
8. **Quien produce no se aprueba.** Un verificador distinto revisa las citas que sostienen la conclusión.
9. **Los números se calculan con programa.** Sumas, conversiones y cruces no se hacen de cabeza.
10. **Presupuesto cerrado.** Cada frente de búsqueda tiene tope; al llegar, se entrega lo parcial y se marca lo que falta.

## El flujo en 7 pasos

| Paso | Qué se hace | Producto verificable |
|---|---|---|
| 1. Pregunta | Escribir la pregunta exacta, la decisión que depende de ella y el criterio de cierre | Pregunta y parada objetiva por escrito |
| 2. Plan | Partir en 3–5 frentes que no se solapen, cada uno con pregunta, alcance y presupuesto de 8–12 búsquedas | Plan de frentes |
| 3. Búsqueda por carriles | Recorrer de lo local a lo global: nacional → regional → mundial → institucional → normativo | Bitácora con cadena exacta por base |
| 4. Lectura | Abrir la fuente misma; texto completo en lo que sostiene afirmaciones de peso | Fichas de fuente con fecha de consulta |
| 5. Juicio | Ordenar por fuerza, triangular cifras clave, etiquetar evidencia, registrar conflictos | Matriz de evidencia |
| 6. Verificación | DOI contra Crossref, retractaciones, muestreo de citas, reconciliación de números | Informe de verificación |
| 7. Entrega | Respuesta con fuentes enlazadas, conflictos, huecos y qué quedó sin verificar | Informe final con bitácora |

El detalle completo está en [docs/metodo-completo.md](docs/metodo-completo.md).

## Búsqueda por carriles

La eficiencia viene de buscar en el orden correcto, no de buscar más:

1. **Carril local/nacional:** la evidencia medida en el contexto de la decisión. En agricultura colombiana, por ejemplo, la Biblioteca Agropecuaria de Colombia y los centros de investigación del sector; en otro país o dominio, su equivalente institucional.
2. **Carril regional:** índices y repositorios de la región (en América Latina: SciELO, Redalyc, Dialnet, LA Referencia). No se salta sin motivo escrito.
3. **Carril mundial:** índices globales según el dominio (PubMed, OpenAlex, Crossref, AGRIS, Semantic Scholar, CORE).
4. **Carril institucional:** bibliotecas y suscripciones disponibles para texto completo tras muro de pago.
5. **Carril normativo:** normas, resoluciones y jurisprudencia en la fuente oficial cuando la pregunta es jurídica o regulatoria.

Las consultas se diseñan con vocabulario controlado del dominio (tesauros como AGROVOC en agricultura) y nombre científico junto al nombre común cuando aplique. De cada fuente clave se hace caza de citas en dos direcciones: sus referencias y quién la cita.

Detalle: [docs/carriles-de-busqueda.md](docs/carriles-de-busqueda.md).

## Etiquetas de evidencia

| Etiqueta | Significado |
|---|---|
| `[directa]` | Medido en el mismo contexto de la decisión (mismo país, cultivo, población o sistema) |
| `[extrapolación]` | Medido en otro contexto y aplicado con cautela declarada |
| `[por verificar]` | Afirmación sin fuente verificada todavía; no sostiene ninguna recomendación |

Detalle: [docs/etiquetas-de-evidencia.md](docs/etiquetas-de-evidencia.md).

## Verificación de citas

Antes de entregar, toda lista de referencias pasa por verificación mecánica:

- Cada DOI se valida contra Crossref: existe, y título, autores y año coinciden.
- Se revisa el campo de actualizaciones: retractaciones y correcciones registradas.
- Una referencia con autoría no verificable por ninguna vía no entra a la bibliografía.
- El 100 % de las citas que sostienen recomendaciones se lee en texto completo; del resto, una muestra de al menos el 20 %.

En [herramientas/verificar_dois.py](herramientas/verificar_dois.py) hay una herramienta libre, solo con la biblioteca estándar de Python, que hace la primera pasada contra Crossref.

```bash
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783
python3 herramientas/verificar_dois.py --archivo dois.txt
```

Detalle: [docs/verificacion-de-citas.md](docs/verificacion-de-citas.md).

## Estilos de citación

Ningún estilo es «el científico»: APA es de psicología, Vancouver de medicina, Chicago de historia, MLA de literatura, IEEE de ingeniería. Los metadatos se guardan una sola vez, completos y verificados; el estilo solo los presenta, y se elige por destino y disciplina. Con BibTeX/BibLaTeX y CSL (Zotero, Pandoc) la bibliografía se genera, no se reescribe a mano.

Detalle: [docs/estilos-de-citacion.md](docs/estilos-de-citacion.md).

## Plantillas

- [plantillas/bitacora-busqueda.md](plantillas/bitacora-busqueda.md) — ruta recorrida, cadenas exactas y vacíos documentados.
- [plantillas/ficha-fuente.md](plantillas/ficha-fuente.md) — una ficha por fuente leída.
- [plantillas/informe-investigacion.md](plantillas/informe-investigacion.md) — estructura de entrega con conflictos y huecos.

## Ejemplo

[ejemplos/ejemplo-pregunta.md](ejemplos/ejemplo-pregunta.md) muestra el método aplicado a una pregunta genérica, con datos ficticios marcados como ficticios.

## Uso con agentes de IA

El método está pensado también para agentes: el estándar se copia dentro del encargo, cada frente tiene presupuesto, quien produce no se aprueba, y toda entrega sin lista de conflictos y huecos se devuelve sin leer el resto. El juicio final contra la fuente no se delega.

## Estado y privacidad

- Estado: método en uso y en mejora continua; este repositorio es su versión pública y generalizable.
- Privacidad: no contiene datos personales, credenciales, rutas privadas ni material de terceros con derechos restringidos. Los ejemplos son genéricos o ficticios y están marcados.
- Licencia: [MIT](LICENSE). Úselo, adáptelo a su dominio y comparta las mejoras.

## Cómo citar

Tabares Franco, L. M. (2026). *Investigación científica eficiente: método abierto de búsqueda, verificación y etiquetado de evidencia*. GitHub. https://github.com/iglm/investigacion-cientifica-eficiente

## Mejoras 2026-12-15

- [benchmark-citas](docs/benchmark-citas.md)
- [bibliografia-csl](docs/bibliografia-csl.md)
- [ejemplos-disciplinas](docs/ejemplos-disciplinas.md)
- [red-local-egress](docs/red-local-egress.md)
- [grafo-enlaces](docs/grafo-enlaces.md)
- [flujo-diario](docs/flujo-diario.md)
- [metodologia-auditorias](docs/metodologia-auditorias.md)

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>
