**Español** · [English](metodologia-auditorias.en.md)

# Metodología de auditorías

Autor: **Lucas Mateo Tabares Franco**

## Respuesta honesta de origen

La metodología existía y era sólida, pero vivía dispersa en
procedimientos por dominio: auditoría de fallas de agentes, pertinencia
de repositorios, portadas de libros, verificación de referencias,
entregas delegadas, despliegues y alcance de afirmaciones técnicas.
Este documento la unifica en un solo método reusable, sin sesgo de
dominio: sirve para libros, repositorios, agentes, servidores, datos,
procesos y documentos.

Piénselo como revisar una finca lote por lote: primero el inventario
completo, luego cada lote con su evidencia, y al final el veredicto
con lo que falta. Nadie declara la finca sana mirando solo la entrada.

## Principios no negociables

1. **Solo lectura primero.** La auditoría diagnostica; reparar,
   publicar, borrar o redesplegar es otro encargo con su autorización.
2. **Inventario completo antes que opinión.** Total y desglose
   declarados; cada foto vale por su fecha y hora de lectura.
3. **Nada se audita de memoria.** Se abre la fuente real: archivo,
   registro, API, servicio vivo o PDF vigente, con hash cuando aplique.
4. **Probado contra no probado.** Cada celda del informe distingue lo
   verificado de lo supuesto; «conectado», «servido» o «listo» no
   prueban entrega ni verificación.
5. **Un veredicto por ítem, con su dato.** Cada fila lleva etiqueta y
   una línea de porqué sostenida en evidencia (fecha, tamaño, hash,
   conteo, PR abierto, prueba corrida).
6. **Reconciliación de conteos.** La suma de veredictos debe dar el
   total del inventario. Si no cuadra, se corrige el informe, no se
   promedia ni se redondea la diferencia.
7. **Negativo verificado dos veces.** «No existe» de una búsqueda
   truncada o escapada no es evidencia de ausencia: se re-verifica
   normalizado o pidiendo la fuente completa. Un árbol truncado no
   prueba vacío.
8. **Quien produce no se aprueba.** El verificador es distinto del
   productor; una entrega delegada se abre y se lee (inicio, medio y
   cierre) antes de aceptar su puntaje o su sello verde.
9. **Evidencia de cierre por hallazgo.** Cada punto del plan dice qué
   prueba lo cierra. Sin esa prueba, está prometido, no hecho.
10. **Prueba de fuego.** Toda auditoría de sistema cierra con una
    prueba real de extremo a extremo, no con lecturas parciales:
    servicio activo no es despliegue probado; sonda pequeña no es
    automatismo persistente.
11. **Lo sensible no se abre.** Ítems excluidos por regla se cuentan
    en el total, se marcan intocables y no se lista ni resume su
    contenido. Cero secretos en el informe.
12. **Decisión del dueño.** El informe propone veredictos priorizados;
    ejecutar archivado, borrado, publicación o redespliegue exige la
    palabra del dueño por ítem.

## Flujo en 8 pasos

| Paso | Qué se hace | Producto verificable |
|---|---|---|
| 1. Alcance | Pregunta, universo a auditar, exclusiones y frenos escritos | Alcance y parada objetiva |
| 2. Inventario | Listado completo con metadatos y fecha/hora de lectura | Total y desglose que cuadran |
| 3. Evidencia | Abrir cada ítem en su fuente; hash/md5 cuando aplique | Fila por ítem con evidencia |
| 4. Veredictos | Una etiqueta por ítem con su porqué en una línea | Tabla cumple/no cumple o veredictos |
| 5. Causa raíz | Capas: proceso, herramienta, incentivo, documentación | Causas, no solo síntomas |
| 6. Plan priorizado | P0 antes de seguir, P1 completar la cadena, P2 endurecer | Plan con evidencia de cierre por punto |
| 7. Prueba de fuego | Prueba real de extremo a extremo del arreglo o del sistema | Resultado observado, no declarado |
| 8. Entrega | Primero lo que el dueño debe decidir, después la evidencia | Informe con conteos reconciliados |

## Etiquetas de veredicto reutilizables

Adaptar el vocabulario al dominio, conservando una sola etiqueta por
ítem: `fortalecer`, `conservar`, `intocable`, `conservar por proceso
abierto`, `revisar/archivar`, `revisar/fusionar`, `ya archivado`;
o en formato binario `cumple` / `no cumple` con evidencia por fila,
como en auditorías de portadas libro por libro.

## Auditorías por dominio ya probadas

- **Agentes y automatización:** tabla probado/no probado por agente
  (conexión, despertar/reclamo, entrega completa), capas de causa raíz
  (lease/heartbeat, verificación invisible, orden FIFO, respaldo
  apagado antes de probar reemplazo, prompt como sistema operativo,
  seguridad por alcance) y prueba de fuego de misión sonda abandonada
  que se re-anuncia sola.
- **Repositorios:** inventario por API, árbol por repo excluyendo
  sensibles, duplicados exactos y tipográficos, núcleo del sistema
  destacado, veredicto por repo y reconciliación públicos/privados/
  forks. Solo lectura de principio a fin.
- **Libros y portadas:** PDF vigente descargado y md5 verificado
  contra el registro vivo antes de mirarlo; página 1 y última vistas;
  tabla cumple/no cumple por libro; reparación como versión nueva del
  mismo DOI conservando autoría y licencia originales.
- **Referencias y citas:** título y autores desde la portada de la
  versión publicada archivada, DOI leído de la fuente nunca de
  memoria, valores citados contra tabla/pasaje exacto, retractaciones
  revisadas y vacíos declarados. Ver
  [verificacion-de-citas.md](verificacion-de-citas.md).
- **Entregas delegadas:** existencia, coincidencia de tema y rechazo
  de relleno antes de puntuar; al menos una cifra o cita de peso
  verificada contra su fuente.
- **Despliegues:** respaldo previo, sintaxis revisada, estado del
  servicio leído tras reiniciar y prueba viva con el llamante real
  antes de decir «desplegado».
- **Afirmaciones técnicas:** alcance nombrado (producto, función,
  modelo/versión y fuente) y lo no revisado marcado
  `[por verificar]`, sin extender la afirmación a todo el producto.

## Cierre y registro

- El informe se registra con fecha, conteos, hashes y rutas; la
  misión se cierra releyendo el registro y citando su identificador.
- Lo reparado a mano se declara como manual; nunca se vende
  intervención humana como automatismo.
- Si la auditoría encuentra deriva documental (conteos que no
  coinciden, normas viejas conviviendo con vigentes), entra al plan
  como hallazgo, no como nota al pie.
