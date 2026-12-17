<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Pesquisa científica eficiente

Um método aberto e reprodutível para responder perguntas com evidências reais: sem citações inventadas, sem busca sem rumo, e sem opinião vestida como dados.

Autor: **Lucas Mateo Tabares Franco**

## A ideia em uma frase

> Cada alegação importante deve ser rastreável para uma fonte que foi aberta e lida na sessão, com sua força de evidência rotulada e sua data de consulta registrada.

Pense em um saco rotulado: não basta que o conteúdo pareça bom; o rótulo diz de que lote veio, quanto pesa, quem o verificou, e quão confiável é. Uma figura sem fonte é um saco não marcado: pode ser bom, mas ninguém deve vendê-lo como verificado.

## O que resolve

- Perguntas que precisam de uma resposta defensável, não apenas uma resposta rápida.
- Figuras, doses, efeitos e recomendações que alguém vai usar para decidir.
- Literatura espalhada por línguas, países e instituições.
- Trabalhe com agentes de IA, onde o risco típico está citando de memória, sintetizando um resumo, ou inventando uma referência plausível.
- Entregas que devem mostrar o que foi encontrado, o que não foi encontrado, e o que resta a ser verificado.

## Princípios inegociáveis

1. **A pergunta é que é.** Antes de pesquisar, escreva a pergunta exata e o que mudaria na recomendação dependendo da resposta.
2. **Nada é citado de memória.** Apenas cite o que foi aberto e lido na sessão.
3. **Os motores de busca descobrem; eles não provam.** Pesquise trechos e agregadores fornecem candidatos; a evidência é a própria fonte.
4. **A mesa vence o título.** Cada figura é lida na tabela exata ou passagem que a suporta.
5. **Provas etiquetadas.** Cada reclamação aplicada carrega `[direct]`, `[extrapolation]` ou `[to verify]` (em espanhol: `[directa]`, `[extrapolación]`, `[por verificar]`).
6. **Os resultados negativos são repo rted também.** Resultados nulos, contraditórios e vazios recebem o mesmo detalhe que os positivos.
7. **Uma lacuna honesta supera uma invenção.** "Não pode ser verificado", com a razão, vale mais do que uma resposta inventada.
8. **O produtor não aprova o seu próprio trabalho.** Um verificador diferente verifica as citações que suportam a conclusão.
9. **Os números são computados com um programa.** Somas, conversões e verificações cruzadas não são feitas em sua cabeça.
10. **Orçamento fechado.** Cada frente de pesquisa tem uma tampa; quando for alcançada, entregue o resultado parcial e marque o que está faltando.

## O fluxo em 7 passos

| Passo | O que está feito | Produto verificável |
|---|---|---|
| 1. Pergunta | Escreva a pergunta exata, a decisão que depende dela, e o critério de fechamento | Questão e objetivo parando regra por escrito |
| 2. Plano | Dividido em 3-5 frentes não-sobrepostas, cada uma com sua pergunta, escopo e um orçamento de 8-12 pesquisas | Plano de frente |
| 3. Pesquisa de pistas | Mude de local para global: nacional → regional → mundial → institucional → regulamentar | Log com o texto exato usado em cada banco de dados |
| 4. Leitura | Abra a fonte em si; texto completo para qualquer coisa que suporte reivindicações pesadas | Cartões-fonte com data de consulta |
| 5. Julgamento | Rank por força, triangular figuras-chave, etiqueta evidência, conflitos de registro | Matriz de evidência |
| 6. Verificação | DOI s contra Crossref, retrações, amostragem de citações, reconciliação de números | Verificação repo rt |
| 7. Entrega | Resposta com fontes ligadas, conflitos, lacunas e o que permaneceu não verificado | repo rt final com registo de pesquisa |

Detalhes completos: [docs/metodo-completo.md](docs/metodo-completo.md).

## Busca por vias

A eficiência vem da busca na ordem certa, não da busca mais:

1. **Local/national faixa:** Os elementos de prova medidos no contexto da decisão. Na agricultura colombiana, por exemplo, o Biblioteca Agropecuaria de Colombia e os centros de pesquisa do setor; em outro país ou domínio, seu equivalente institucional.
2. **Via regional:** índices regionais e iorias repos (na América Latina: SciELO, Redalyc, Dialnet, LA Referencia). Nunca saltei sem uma razão escrita.
3. **Trilha mundial:** índices globais de acordo com o domínio (PubMed, OpenAlex, Crossref, AGRIS, Semantic Scholar, CORE).
4. **Faixa institucional:** bibliotecas e assinaturas disponíveis para o texto completo por trás paywalls.
5. **Via de regulação:** normas, resoluções e jurisprudência na fonte oficial quando a questão é legal ou regulatória.

Consultas são projetadas com o vocabulário controlado do domínio (thesauri, como AGROVOC na agricultura) e o nome científico ao lado do nome comum, quando aplicável. Para cada fonte chave, as citações são caçadas em ambas as direções: suas referências e quem as cita.

Detalhe: [docs/carriles-de-busqueda.md](docs/carriles-de-busqueda.md).

## Rótulos de evidência

| Legenda | Significado |
|---|---|
| `[direct]` | Medida no mesmo contexto de decisão (mesmo país, cultura, população ou sistema) |
| `[extrapolation]` | Medida em outro contexto e aplicada com cautela declarada |
| `[to verify]` | Reclamar sem uma fonte verificada ainda; ela não suporta nenhuma recomendação |

Detalhe: [docs/etiquetas-de-evidencia.md](docs/etiquetas-de-evidencia.md).

## Verificação de citações

Antes da entrega, cada lista de referência passa por verificação mecânica:

- Cada DOI é validado contra Crossref: existe, e título, autores e ano de jogo.
- O campo de atualizações é verificado: retrações e correções registradas.
- Uma referência cuja autoria não pode ser verificada por qualquer rota não entra na bibliografia.
- 100% das citações que suportam as recomendações são lidas em texto integral; das demais, uma amostra de pelo menos 20%.

[herramientas/verificar_dois.py](herramientas/verificar_dois.py) é uma ferramenta gratuita, biblioteca padrão apenas, que faz o primeiro passe contra Crossref.

```bash
python3 herramientas/verificar_dois.py 10.1016/j.agsy.2023.103783
python3 herramientas/verificar_dois.py --archivo dois.txt
```

Detalhe: [docs/verificacion-de-citas.md](docs/verificacion-de-citas.md).

## Estilos de citação

Nenhum estilo é "o científico": APA vem da psicologia, Vancouver da medicina, Chicago da história, MLA da literatura, IEEE da engenharia. Os metadados são armazenados uma vez, completos e verificados; o estilo apenas os apresenta, escolhidos por destino e disciplina. Com BibTeX/BibLaTeX e CSL (Zotero, Pandoc) a bibliografia é gerada, não reescrita à mão.

Detalhe: [docs/estilos-de-citacion.md](docs/estilos-de-citacion.md).

## Modelos

- [plantillas/bitacora-busqueda.md](plantillas/bitacora-busqueda.md) — percurso percorrido, sequências exactas e lacunas documentadas.
- [plantillas/ficha-fuente.md](plantillas/ficha-fuente.md) — uma carta por fonte lida.
- [plantillas/informe-investigacion.md](plantillas/informe-investigacion.md) — estrutura de entrega com conflitos e lacunas.

## Exemplo

[ejemplos/ejemplo-pregunta.md](ejemplos/ejemplo-pregunta.md) mostra o método aplicado a uma questão genérica, com dados fictícios marcados como fictícios.

## Uso com agentes de IA

O método também é projetado para agentes: o padrão é copiado para a atribuição, cada frente tem um orçamento, o produtor não aprova seu próprio trabalho, e qualquer entrega sem uma lista de conflitos e lacunas é devolvida não lida além desse ponto. O julgamento final contra a fonte não é delegado.

## Estado e privacidade

- Status: um método em uso e sob melhoria contínua; este repos itory é sua versão pública, generalizável.
- Privacidade: não contém dados pessoais, credenciais, caminhos privados ou material de terceiros sob direitos restritos. As células Exa são genéricas ou fictícias e são marcadas como tal.
- Licença: [MIT](LICENSE). Use-o, adapte-o ao seu domínio e compartilhe suas melhorias.

## Como citar

Tabares Franco, L. M. (2026). *Investigación científica eficiente: método abierto de búsqueda, verificação y etiquetado de evidência* [Investigação científica eficiente: um método aberto de pesquisa, verificação e rotulagem de provas]. GitHub. https://github.com/iglm/investigacion-cientifica-eficiente

## Melhorias 2026-12-15

- [benchmark-citas](docs/benchmark-citas.md)
- [bibliografia-csl](docs/bibliografia-csl.md)
- [ejemplos-disciplinas](docs/ejemplos-disciplinas.md)
- [Egresso local vermelho](docs/red-local-egress.md)
- [grafo-enlaces](docs/grafo-enlaces.md)
- [flujo-diario](docs/flujo-diario.md)
- [metodologia-auditorias](docs/metodologia-auditorias.md)

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é livre e de código aberto sob sua licença, e continuará assim. Se você achar útil e quiser apoiar o trabalho do Lucas Mateo Tabares Franco, você pode fazer uma doação voluntária. Doar não é necessário para usá-lo, não compra recursos ou suporte, e não altera a licença.

- **ID Binance Pay (UID Binance):** `73300140`

<details>
<summary>Doação de criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede mostrada para cada ativo; o envio em outra rede pode causar perda de fundos.
</details>
