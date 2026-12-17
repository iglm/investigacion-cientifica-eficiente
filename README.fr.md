<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Recherche scientifique efficace

Une méthode ouverte et reproductible pour répondre aux questions avec des preuves réelles: pas de citations inventées, pas de recherche sans but, et pas d'opinion habillée en données.

Auteur: **Lucas Mateo Tabares Franco**

## L'idée en une phrase

> Chaque revendication importante doit être traçable à une source qui a été ouverte et lue au cours de la session, avec sa force de preuve étiquetée et sa date de consultation enregistrée.

Pensez à un sac étiqueté: il ne suffit pas que le contenu semble bon; l'étiquette dit de quel lot il vient, combien il pèse, qui l'a vérifié, et à quel point il est fiable. Un chiffre sans source est un sac non étiqueté: il peut être bon, mais personne ne devrait le vendre comme vérifié.

## Ce que cela résout

- Les questions qui ont besoin d'une réponse défendable, pas seulement rapide.
- Figures, doses, effets et recommandations que quelqu'un utilisera pour décider.
- Littérature dispersée entre langues, pays et institutions.
- Travailler avec des agents d'IA, où le risque typique est de citer de la mémoire, de résumer un résumé ou d'inventer une référence plausible.
- Produits livrables qui doivent montrer ce qui a été trouvé, ce qui n'a pas été trouvé et ce qui reste à vérifier.

## Principes non négociables

1. **Les règles de la question.** Avant de chercher, écrivez la question exacte et ce qui changerait dans la recommandation en fonction de la réponse.
2. **Rien n'est cité de mémoire.** Citez seulement ce qui a été ouvert et lu au cours de la session.
3. **Les moteurs de recherche découvrent; ils ne prouvent pas.** Les extraits de recherche et les agrégateurs fournissent des candidats; la preuve est la source elle-même.
4. **La table bat le titre.** Chaque figure est lue dans le tableau ou le passage exact qui la soutient.
5. **Des preuves étiquetées.** Chaque demande d ' indemnisation porte sur: `[direct]`, `[extrapolation]` ou `[to verify]` (en espagnol: `[directa]`, `[extrapolación]`, `[por verificar]`).
6. **Les résultats négatifs sont repo rted aussi.** Les résultats null, contradictoires et vides obtiennent le même détail que les résultats positifs.
7. **Un écart honnête bat une invention.** "Ne pouvait pas être vérifié", avec la raison, vaut plus qu'une réponse inventée.
8. **Le producteur n'approuve pas son propre travail.** Un vérificateur différent vérifie les citations à l'appui de la conclusion.
9. **Les nombres sont calculés avec un programme.** Les sommes, conversions et contre-vérifications ne sont pas faites dans votre tête.
10. **Budget fermé.** Chaque front de recherche a un capuchon; quand il est atteint, livrez le résultat partiel et marquez ce qui manque.

## Le flux en 7 étapes

| Étape | Ce qui est fait | Produit vérifiable |
|---|---|---|
| 1. Question | Écrivez la question exacte, la décision qui en dépend, et le critère de clôture | Question et arrêt objectif de la règle par écrit |
| 2. Plan | Séparé en 3–5 fronts non chevauchants, chacun avec sa question, sa portée et un budget de 8–12 recherches | Avant plan |
| 3. Le Comité des droits de l'homme Recherche de voies | Passer du local au mondial: national → régional → mondial → institutionnel → réglementaire | Loger avec la chaîne exacte utilisée dans chaque base de données |
| 4. L'Agence européenne pour l'environnement Lecture | Ouvrir la source elle-même; texte complet pour tout ce qui soutient les allégations pondéreuses | Cartes sources avec date de consultation |
| 5. Jugement | Classement par force, chiffres clés triangulés, preuves d'étiquettes, conflits de records | Matrice de données probantes |
| 6. Vérification | DOI s contre Crossref, rétractations, échantillonnage de citation, rapprochement des nombres | Vérification repo rt |
| 7. Livraison | Réponse aux sources, aux conflits, aux lacunes et à ce qui n'a pas encore été vérifié | Final repo rt avec journal de recherche |

Détail complet: [docs/metodo-completo.md](docs/metodo-completo.md).

## Recherche par voies

L'efficacité vient de la recherche dans le bon ordre, pas de la recherche plus:

1. **Voie Local/national:** les preuves mesurées dans le contexte de la décision. Dans l'agriculture colombienne, par exemple, le Biblioteca Agropecuaria de Colombia et les centres de recherche du secteur; dans un autre pays ou domaine, son équivalent institutionnel.
2. **Voie régionale:** indices régionaux et itories repos (en Amérique latine: SciELO, Redalyc, Dialnet, LA Referencia). Je n'ai jamais sauté sans raison écrite.
3. **Voie mondiale:** indices globaux selon le domaine (PubMed, OpenAlex, Crossref, AGRIS, Semantic Scholar, CORE).
4. **Voie institutionnelle:** bibliothèques et abonnements disponibles pour le texte complet derrière paywalls.
5. **Voie réglementaire:** les normes, les résolutions et la jurisprudence de la source officielle lorsque la question est légale ou réglementaire.

Les requêtes sont conçues avec le vocabulaire contrôlé du domaine (thesauri tel que AGROVOC dans l'agriculture) et le nom scientifique à côté du nom commun le cas échéant. Pour chaque source clé, les citations sont chassées dans les deux sens: ses références et qui les cite.

Détail: [docs/carriles-de-busqueda.md](docs/carriles-de-busqueda.md).

## Étiquettes de preuve

| Étiquette | Signification |
|---|---|
| `[direct]` | Mesure dans le même contexte de décision (même pays, même culture, même population ou même système) |
| `[extrapolation]` | Mesuré dans un autre contexte et appliqué avec prudence déclarée |
| `[to verify]` | Réclamation sans source vérifiée; elle n'appuie aucune recommandation |

Détail: [docs/etiquetas-de-evidencia.md](docs/etiquetas-de-evidencia.md).

## Vérification des citations

Avant la livraison, chaque liste de références fait l'objet d'une vérification mécanique:

- Chaque DOI est validé par Crossref: il existe, et le titre, les auteurs et la correspondance de l'année.
- Le champ mises à jour est coché: rétractations enregistrées et corrections.
- Une référence dont la paternité ne peut être vérifiée par aucune voie n'entre pas dans la bibliographie.
- 100% des citations à l'appui des recommandations sont lues dans le texte intégral; parmi les autres, un échantillon d'au moins 20%.

[herramientas/verificar_dois.py](herramientas/verificar_dois.py) est un outil gratuit, bibliothèque standard seulement, qui effectue la première passe contre Crossref.

```bash
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783
python3 herramientas/verificar_dois.py --archivo dois.txt
```

Détail: [docs/verificacion-de-citas.md](docs/verificacion-de-citas.md).

## Styles de citation

Aucun style n'est "le scientifique": APA vient de la psychologie, Vancouver de la médecine, Chicago de l'histoire, MLA de la littérature, IEEE de l'ingénierie. Les métadonnées sont stockées une fois, complètes et vérifiées; le style ne les présente que par destination et discipline. Avec BibTeX/BibLaTeX et CSL (Zotero, Pandoc) la bibliographie est générée, non réécrite à la main.

Détail: [docs/estilos-de-citacion.md](docs/estilos-de-citacion.md).

## Modèles

- [plantillas/bitacora-busqueda.md](plantillas/bitacora-busqueda.md) — parcours parcouru, chaînes exactes et lacunes documentées.
- [plantillas/ficha-fuente.md](plantillas/ficha-fuente.md) — une carte par source lue.
- [plantillas/informe-investigacion.md](plantillas/informe-investigacion.md) — structure d'exécution avec conflits et lacunes.

## Exemple

[ejemplos/ejemplo-pregunta.md](ejemplos/ejemplo-pregunta.md) montre la méthode appliquée à une question générique, avec des données fictives marquées comme fictives.

## Utilisation avec des agents IA

La méthode est aussi conçue pour les agents: la norme est copiée dans l'affectation, chaque front a un budget, le producteur n'approuve pas son propre travail, et toute livraison sans liste de conflits et de lacunes est retournée sans lecture au-delà de ce point. Le jugement final à l'encontre de la source n'est pas délégué.

## État et confidentialité

- Statut: une méthode en cours d'utilisation et en cours d'amélioration; cette itorie repos est sa version publique, généralisable.
- Vie privée: elle ne contient pas de données personnelles, d'identifications, de chemins privés ou de matériel de tiers sous des droits restreints. Exa mples sont génériques ou fictifs et sont marqués comme tels.
- Licence: [MIT](LICENSE)C'est vrai. Utilisez-le, adaptez-le à votre domaine et partagez vos améliorations.

## Comment citer

Tabares Franco, L. M. (2026). *Enquête sur l'aptitude à l'emploi: método abierto de búsqueda, verificación y etiquetado de evidencia* [Recherche scientifique efficace: méthode ouverte de recherche, de vérification et d'étiquetage des preuves]. GitHub. https://github.com/iglm/investigacion-cientifica-eficiente

## Améliorations 2026-12-15

- [citas de référence](docs/benchmark-citas.md)
- [Bibliografia-csl](docs/bibliografia-csl.md)
- [ejemplos-disciplines](docs/ejemplos-disciplinas.md)
- [rouge-local-aller-retour](docs/red-local-egress.md)
- [grafo-enlacés](docs/grafo-enlaces.md)
- [flujo-diario](docs/flujo-diario.md)
- [metodologia-auditorias](docs/metodologia-auditorias.md)

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est libre et open source sous sa licence, et il restera ainsi. Si vous le trouvez utile et que vous souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas nécessaire pour l'utiliser, n'achète pas de fonctionnalités ou de support, et ne modifie pas la licence.

- **ID Binance Pay (UID Binance):** `73300140`

<details>
<summary>Don de cryptomonnaie</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20; dépôt minimum > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

N'utilisez que le réseau indiqué pour chaque actif; l'envoi sur un autre réseau peut entraîner une perte de fonds.
</details>
