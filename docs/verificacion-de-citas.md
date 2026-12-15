**Español** · [English](verificacion-de-citas.en.md)

# Verificación de citas

Una bibliografía bonita no es una bibliografía verificada. Antes de entregar, toda lista de referencias pasa por esta compuerta.

## Verificación mecánica

1. **DOI contra Crossref:** cada DOI existe y su título, autores y año coinciden con la ficha citada.
2. **Retractaciones y correcciones:** se revisa el campo de actualizaciones del registro (`update-to` en Crossref) y, en las citas de peso, la página de la editorial.
3. **Metadatos completos:** revista, volumen y páginas se comparan contra el registro completo; un delegado puede leer la fuente y aun así copiar mal sus metadatos.
4. **Autores completos en el registro interno:** ningún estilo manda sobre la ficha guardada; el «et al.» o la abreviatura son presentación de cada estilo (APA, Vancouver, Chicago, MLA, IEEE…), no del registro. Una ficha incompleta se completa en la fuente primaria o se retira. Ver [estilos-de-citacion.md](estilos-de-citacion.md).
5. **Duplicados:** la misma obra citada dos veces con fichas ligeramente distintas se fusiona en una sola entrada.

La herramienta [../herramientas/verificar_dois.py](../herramientas/verificar_dois.py) hace la primera pasada (existencia, título, autores, año y actualizaciones) usando solo la biblioteca estándar de Python y la API pública de Crossref. El programa enfoca la lectura; no la sustituye: lo que marque en rojo lo resuelve una persona leyendo la página editorial.

```bash
# DOI sueltos
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783 10.1051/fruits/2012029

# Un DOI por línea en un archivo
python3 herramientas/verificar_dois.py --archivo dois.txt
```

Pase los DOI en crudo, con su prefijo y sin codificar (`10.xxxx/...`): la herramienta codifica por su cuenta y un DOI ya codificado puede dar un 404 falso.

## Muestreo de lectura

- El 100 % de las citas que sostienen recomendaciones, dosis o la conclusión se lee en texto completo.
- Del resto, una muestra de al menos el 20 % escogida al azar.
- La muestra y su resultado quedan anotados en el informe.

## Qué pasa con lo que no verifica

- Referencia no localizada o no abierta: marca † y motivo en una línea.
- Fuente leída con autoría no verificable por ninguna vía: fuera de la bibliografía; la afirmación se sostiene con otra fuente verificada o queda `[por verificar]` sin sostener recomendación. La exclusión se anota en la bitácora.
- DOI roto con cita de revista completa y verificable por otra vía: se retira el DOI y queda la cita honesta.
- Retractación encontrada: se marca en el texto y la afirmación se retira o se re-sostiene con otra fuente.
