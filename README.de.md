<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Effiziente wissenschaftliche Forschung

Eine offene, reproduzierbare Methode, um Fragen mit echten Beweisen zu beantworten: keine erfundenen Zitate, keine ziellose Suche und keine Meinung, die als Daten verkleidet ist.

Autor: **Lucas Mateo Tabares Franco**

## Die Idee in einem Satz

> Jede wichtige Behauptung muss auf eine Quelle zurückführbar sein, die in der Sitzung geöffnet und gelesen wurde, wobei ihre Beweiskraft gekennzeichnet und ihr Konsultationsdatum aufgezeichnet wurde.

Denken Sie an einen gekennzeichneten Sack: Es reicht nicht aus, dass der Inhalt gut aussieht; auf dem Etikett ist angegeben, von welchem Los er stammt, wie viel er wiegt, wer ihn kontrolliert hat und wie zuverlässig er ist. Eine Figur ohne Quelle ist ein unbeschrifteter Sack: Es mag in Ordnung sein, aber niemand sollte es wie verifiziert verkaufen.

## Was es löst

- Fragen, die eine vertretbare Antwort brauchen, nicht nur eine schnelle.
- Zahlen, Dosen, Effekte und Empfehlungen, die jemand verwenden wird, um zu entscheiden.
- Literatur verstreut über Sprachen, Länder und Institutionen.
- Arbeiten Sie mit KI-Agenten, bei denen das typische Risiko darin besteht, aus dem Speicher zu zitieren, eine Zusammenfassung zusammenzufassen oder eine plausible Referenz zu erfinden.
- Lieferungen, die zeigen müssen, was gefunden wurde, was nicht gefunden wurde und was noch überprüft werden muss.

## Nicht verhandelbare Prinzipien

1. **Die Frage regelt.** Schreiben Sie vor der Suche die genaue Frage und was sich in der Empfehlung je nach Antwort ändern würde.
2. **Nichts wird aus dem Gedächtnis zitiert.** Zitieren Sie nur, was in der Sitzung geöffnet und gelesen wurde.
3. **Suchmaschinen entdecken; sie beweisen nicht.** Such-Snippets und Aggregatoren bieten Kandidaten; der Beweis ist die Quelle selbst.
4. **Der Tisch schlägt die Schlagzeile.** Jede Figur wird in der genauen Tabelle oder Passage gelesen, die sie unterstützt.
5. **Beschriftete Beweise.** Jeder Patentanspruch trägt `[direct]`, `[extrapolation]` oder `[to verify]` (auf Spanisch): `[directa]`, `[extrapolación]`, `[por verificar]`).
6. **Negative Ergebnisse sind auch repo rted.** Null, widersprüchliche und leere Ergebnisse erhalten die gleichen Details wie positive.
7. **Eine ehrliche Lücke schlägt eine Erfindung.** "Könnte nicht verifiziert werden", mit dem Grund, ist mehr wert als eine erfundene Antwort.
8. **Der Produzent genehmigt seine eigene Arbeit nicht.** Ein anderer Verifier überprüft die Zitate, die die Schlussfolgerung unterstützen.
9. **Zahlen werden mit einem Programm berechnet.** Summen, Conversions und Cross-Checks werden nicht in Ihrem Kopf durchgeführt.
10. **Geschlossener Haushalt.** Jede Suchfront hat eine Kappe; Wenn sie erreicht ist, liefern Sie das Teilergebnis und markieren Sie, was fehlt.

## Der Ablauf in 7 Schritten

| Schritt | Was getan wird | Nachprüfbares Produkt |
|---|---|---|
| 1. Fragestellung | Schreiben Sie die genaue Frage, die Entscheidung, die davon abhängt, und das Abschlusskriterium | Frage und objektive Stoppregel schriftlich |
| 2. Plan | Aufgeteilt in 3-5 nicht überlappende Fronten, jede mit ihrer Frage, ihrem Umfang und einem Budget von 8-12 Suchanfragen | Vorderer Plan |
| 3. Spursuche | Wechsel von lokal zu global: national → regional → weltweit → institutionell → regulativ | Loggen Sie sich mit dem genauen String, der in jeder Datenbank verwendet wird |
| 4. Lesung | Öffnen Sie die Quelle selbst; Volltext für alles, was gewichtige Ansprüche unterstützt | Quellkarten mit Konsultationstermin |
| 5. Urteil | Rang nach Stärke, triangulierte Kennzahlen, Etikettennachweise, Rekordkonflikte | Evidenzmatrix |
| 6. Überprüfung | DOI s gegen Crossref, Retraktionen, Zitat-Probenahme, Zahlenabgleich | Verifizierung repo rt |
| 7. Lieferung | Antwort mit verknüpften Quellen, Konflikten, Lücken und was blieb nicht verifiziert | Final repo rt mit Suchprotokoll |

Ausführliche Angaben: [docs/metodo-completo.md](docs/metodo-completo.md).

## Suche in Bahnen

Effizienz kommt von der Suche in der richtigen Reihenfolge, nicht von der Suche nach mehr:

1. **Fahrspur Local/national:** Evidenz im Entscheidungskontext gemessen. In der kolumbianischen Landwirtschaft zum Beispiel das Biblioteca Agropecuaria de Colombia und die Forschungszentren des Sektors; in einem anderen Land oder einer anderen Domäne sein institutionelles Äquivalent.
2. **Regionalspur:** regionale Indizes und repos Itories (in Lateinamerika: SciELO, Redalyc, Dialnet, LA Referencia). Niemals ohne schriftlichen Grund übersprungen.
3. **Weltweite Spur:** globale Indizes nach Domäne (PubMed, OpenAlex, Crossref, AGRIS, Semantic Scholar, CORE).
4. **Institutionelle Fahrspur:** Bibliotheken und Abonnements für den Volltext hinter Paywalls verfügbar.
5. **Regelspur:** Normen, Resolutionen und Rechtsprechung in der offiziellen Quelle, wenn die Frage rechtlich oder regulativ ist.

Abfragen werden mit dem kontrollierten Vokabular der Domäne (Thesauri wie AGROVOC in der Landwirtschaft) und dem wissenschaftlichen Namen zusammen mit dem gemeinsamen Namen (falls zutreffend) erstellt. Für jede Schlüsselquelle werden Zitate in beide Richtungen gejagt: ihre Referenzen und wer sie zitiert.

Einzelheit: [docs/carriles-de-busqueda.md](docs/carriles-de-busqueda.md).

## Evidenzkennzeichnungen

| Etikettierung | Bedeutung |
|---|---|
| `[direct]` | Gemessen im gleichen Entscheidungskontext (gleiches Land, dieselbe Ernte, dieselbe Bevölkerung oder dasselbe System) |
| `[extrapolation]` | Gemessen in einem anderen Kontext und mit erklärter Vorsicht angewendet |
| `[to verify]` | Anspruch ohne verifizierte Quelle noch; es unterstützt keine Empfehlung |

Einzelheit: [docs/etiquetas-de-evidencia.md](docs/etiquetas-de-evidencia.md).

## Zitatprüfung

Vor der Lieferung durchläuft jede Referenzliste eine mechanische Überprüfung:

- Jedes DOI wird gegen Crossref validiert: es existiert, und Titel, Autoren und Jahr Match.
- Das Update-Feld ist aktiviert: registrierte Retraktionen und Korrekturen.
- Eine Referenz, deren Urheberschaft durch keine Route verifiziert werden kann, tritt nicht in die Bibliographie ein.
- 100% der Zitate, die Empfehlungen unterstützen, werden im Volltext gelesen; der Rest ist eine Stichprobe von mindestens 20%.

[herramientas/verificar_dois.py](herramientas/verificar_dois.py) ist ein kostenloses Tool, nur Standardbibliothek, das den ersten Pass gegen Crossref durchführt.

```bash
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783
python3 herramientas/verificar_dois.py --archivo dois.txt
```

Einzelheit: [docs/verificacion-de-citas.md](docs/verificacion-de-citas.md).

## Zitierstile

Kein Stil ist "der wissenschaftliche": APA kommt aus der Psychologie, Vancouver aus der Medizin, Chicago aus der Geschichte, MLA aus der Literatur, IEEE aus der Technik. Metadaten werden einmal gespeichert, vollständig und verifiziert; der Stil präsentiert sie nur, ausgewählt nach Ziel und Disziplin. Mit BibTeX/BibLaTeX und CSL (Zotero, Pandoc) wird die Bibliographie generiert, nicht von Hand neu geschrieben.

Einzelheit: [docs/estilos-de-citacion.md](docs/estilos-de-citacion.md).

## Vorlagen

- [plantillas/bitacora-busqueda.md](plantillas/bitacora-busqueda.md) — zurückgelegte Strecke, genaue Strings und dokumentierte Lücken.
- [plantillas/ficha-fuente.md](plantillas/ficha-fuente.md) - eine Karte pro Quelle gelesen.
- [plantillas/informe-investigacion.md](plantillas/informe-investigacion.md) — Lieferstruktur mit Konflikten und Lücken.

## Beispiel

[ejemplos/ejemplo-pregunta.md](ejemplos/ejemplo-pregunta.md) zeigt die Methode, die auf eine generische Frage angewendet wird, mit fiktiven Daten, die als fiktiv gekennzeichnet sind.

## Verwendung mit KI-Agenten

Die Methode ist auch für Agenten konzipiert: Der Standard wird in den Auftrag kopiert, jede Front hat ein Budget, der Produzent genehmigt keine eigene Arbeit und jede Lieferung ohne eine Liste von Konflikten und Lücken wird über diesen Punkt hinaus ungelesen zurückgegeben. Das endgültige Urteil gegen die Quelle wird nicht delegiert.

## Status und Datenschutz

- Status: eine Methode im Einsatz und unter kontinuierlicher Verbesserung; dieses repos-Itory ist seine öffentliche, verallgemeinerbare Version.
- Datenschutz: Es enthält keine personenbezogenen Daten, Anmeldeinformationen, private Pfade oder Material von Dritten unter eingeschränkten Rechten. Exa mples sind generisch oder fiktiv und werden als solche gekennzeichnet.
- Lizenz: [MIT](LICENSE). Verwenden Sie es, passen Sie es an Ihre Domain an und teilen Sie Ihre Verbesserungen.

## Zitierweise

Tabares Franco, L. M. (2026). *Investigación científica eficiente: método abierto de búsqueda, verificación y etiquetado de evidencia* [Effiziente wissenschaftliche Forschung: eine offene Methode für die Suche, Verifizierung und Evidenzkennzeichnung]. GitHub. https://github.com/iglm/investigacion-cientifica-eficiente

## Verbesserungen 2026-12-15

- [Benchmark-Citas](docs/benchmark-citas.md)
- [Bibliografia-csl](docs/bibliografia-csl.md)
- [Ejemplos-disciplinas](docs/ejemplos-disciplinas.md)
- [Rot-lokal-Ausgang](docs/red-local-egress.md)
- [grafo-enlaces](docs/grafo-enlaces.md)
- [Flujo-Diario](docs/flujo-diario.md)
- [Metodologia-auditorias](docs/metodologia-auditorias.md)

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist frei und Open Source unter seiner Lizenz, und es wird so bleiben. Wenn Sie es nützlich finden und die Arbeit von Lucas Mateo Tabares Franco unterstützen möchten, können Sie eine freiwillige Spende tätigen. Spenden ist nicht erforderlich, um es zu verwenden, kauft keine Funktionen oder Unterstützung und ändert nicht die Lizenz.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Kryptowährungsspende</summary>

- **USDT (BEP20 / BNB Smart Chain Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 Netzwerk; Mindesteinzahlung > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwenden Sie nur das Netzwerk, das für jedes Asset angezeigt wird; das Senden in ein anderes Netzwerk kann zu Geldverlusten führen.
</details>
