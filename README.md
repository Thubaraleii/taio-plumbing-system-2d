# Seção 2D interativa — Taió

**Versão 1.0** · Projeto *Taió Plumbing System* (Mestrado em Geologia, UFSC)

🔗 **Acesso:** <https://thubaraleii.github.io/taio-plumbing-system-2d/secao_interativa.html>

Visualizador (Plotly, página única) de seções geológicas transversais sincronizadas com um mapa em planta, para a área do sistema
intrusivo de Taió. A seção é calculada ao longo de qualquer linha de corte sobre o relevo real.

## Funcionalidades

**Barra superior**
- **Linha de corte:** quatro direções livres (horizontal, diagonais e vertical) com **controle deslizante** de deslocamento (passos de 500 m) e clique no mapa para mover o corte; **traçados A–D** fixos (digitalizados em shapefile); e **“Todos os traçados”**, que empilha as quatro seções com rótulos A–D também no mapa.
- **Mapa:** satélite, hipsometria ou geologia atualizada.
- **Exagero vertical:** automático (preenche a área) ou 1×–10×.
- **Camadas:** OSM (rios, estradas e localidades projetados na seção), Campo, Estrutura e Geoquímica.
- **Vista 3D:** diagrama de cortina (fence diagram) com as seções A–D sobre o relevo, com as mesmas unidades e cores.
- **Tema** escuro/claro.

**Seção**
- Topografia real do MDE de drone; unidades sedimentares (Teresina, Serra Alta, Irati, Palermo, Rio Bonito), depósito quaternário, **soleira** e **dique** (amostrados com refinamento nas bordas para que corpos estreitos apareçam).
- **Estruturas:** falhas de campo (preto, com símbolo de falha), falhas CPRM (azul) e fraturas CPRM (rosa tracejado), calculadas no cruzamento da linha de corte com as feições.
- **Pins** de rios, estradas, localidades, pontos de campo e geoquímica, escalonados para evitar sobreposição.
- Zoom e pan nativos do Plotly (duplo clique restaura).

## Dados e métodos

- **Estratigrafia:** contatos como plano de mergulho regional ajustado a pontos de contato Teresina/Serra Alta, com espessuras fixas por unidade (0 / 350 / 430 / 485 / 585 / 854 m de profundidade cumulativa) e erosão pelo relevo real.
- **Quaternário:** onde o terreno está abaixo de 450 m, com 30 m de espessura.
- **Soleira:** do terreno até o topo da Serra Alta (espessura mínima de 27 m); **dique:** coluna vertical até a base do modelo.
- Corpos e unidades são definidos pelos polígonos da litologia atualizada; amostragem de 300 pontos por seção.

## Idioma e navegação

- **Idioma:** o botão **EN / PT**, ao lado do logotipo, alterna a interface entre português e inglês em tempo real (menus, legendas, dicas, popups, rótulos e textos 3D). O padrão é **sempre o português**; o inglês vale na página aberta com `?lang=en`, parâmetro que o botão e os links entre as páginas repassam.
- **Hub:** o botão **← Hub** volta à página inicial do projeto, mantendo o idioma.
- **Tradução:** feita no navegador por dicionário (`tps_i18n_dict.py`, embutido na página por `tps_i18n.py` ao gerar o HTML). Dados de origem em português (por exemplo, descrições de campo e nomes próprios de unidades) permanecem no idioma original.

## Uso

Abra `secao_interativa.html` no navegador ou acesse a versão publicada. Use a barra superior para escolher a linha de corte; arraste o controle deslizante ou clique no mapa para deslocá-la.

## Regenerar os produtos

O repositório contém o HTML publicado e o script gerador. Para regenerar é necessário o conjunto de dados do projeto
(modelo digital de elevação, litologia, pontos de campo, lineamentos, poços), que **não é distribuído** neste repositório.

```bash
python gerar_secao_interativa.py
```

Dependências Python: `geopandas`, `numpy`, `pandas`, `plotly`, `rasterio`, `scipy`, `shapely`, `contextily`.

## Estrutura

```
secao_interativa.html        produto gerado
gerar_secao_interativa.py    gerador
assets/                      logotipo e ícones
```

## Referências

1. Müller, C. (2018). *Caracterização petrográfica e geoquímica de rochas intrusivas do Grupo Serra Geral no município de Taió, Santa Catarina, Brasil*. Trabalho de Conclusão de Curso (Geologia), Universidade Federal de Santa Catarina, Florianópolis. Orientador: B. L. Waichel; coorientador: L. Del Mouro.
2. Milani, E. J.; Melo, J. H. G.; Souza, P. A.; Fernandes, L. A.; França, A. B. (2007). Bacia do Paraná. *Boletim de Geociências da Petrobras*, 15(2), 265–287.
3. Schneider, R. L.; Mühlmann, H.; Tommasi, E.; Medeiros, R. A.; Daemon, R. F.; Nogueira, A. A. (1974). Revisão estratigráfica da Bacia do Paraná. In: *Anais do 28º Congresso Brasileiro de Geologia*, Porto Alegre, SBG, 1, 41–65.
4. Frank, H. T.; Gomes, M. E. B.; Formoso, M. L. L. (2009). Review of the areal extent and the volume of the Serra Geral Formation, Paraná Basin, South America. *Pesquisas em Geociências*, 36(1), 49–57.
5. Peate, D. W. (1997). The Paraná–Etendeka Province. In: Mahoney, J. J.; Coffin, M. F. (eds.), *Large Igneous Provinces*. AGU Geophysical Monograph 100, 217–245.
6. Plotly Technologies Inc. (2015). **Collaborative data science** (Plotly.js). Montréal. <https://plot.ly>
7. OpenStreetMap contributors. **OpenStreetMap**. <https://www.openstreetmap.org/copyright>
8. CPRM/SGB — Serviço Geológico do Brasil. **Geologia e Recursos Minerais do Estado de Santa Catarina — Mapa Geológico 1:500.000 (SIG SC)**. <https://geosgb.sgb.gov.br>
9. Harris, C. R. et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362.
10. Virtanen, P. et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.
11. Jordahl, K. et al. **GeoPandas**. Zenodo. <https://geopandas.org>; Gillies, S. et al. **Shapely** e **Rasterio**. <https://github.com/shapely/shapely>, <https://github.com/rasterio/rasterio>.

## Licença e uso

- **Código** (scripts de geração e JavaScript das páginas): licença **MIT** — ver [`LICENSE`](LICENSE).
- **Produtos gerados** (HTML, figuras, tabelas derivadas): **CC BY 4.0** — uso, adaptação e redistribuição permitidos com atribuição ao autor.
- **Dados de terceiros** incorporados mantêm as licenças e os termos das fontes originais (tabela em *Créditos e fontes de dados*).
- Os modelos são **interpretativos** e dependem da qualidade e da densidade dos dados de entrada; **não substituem** estudo geológico, hidrogeológico ou geotécnico de detalhe, nem devem ser usados como base única para decisões de engenharia, perfuração ou licenciamento.
- Fornecido “como está”, sem garantias de qualquer tipo.

Bibliotecas e ferramentas de terceiros, com suas licenças: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Créditos e fontes de dados

| Fonte | Uso | Termos |
|---|---|---|
| Levantamento de campo do autor | Pontos, estruturas, lineamentos e MDE de drone | CC BY 4.0 (autor) |
| Geoquímica de rocha total — LABLAM/UFSC, com participação do autor e de Caroline Müller | Amostras e classificação Alto/Baixo-Ti; 17 amostras publicadas em Müller (2018), analisadas no Acme Analytical Laboratories (Vancouver) | Citar Müller (2018) junto com este projeto |
| CPRM/SGB — Mapa Geológico de Santa Catarina 1:500.000 (SIG SC) | Geologia, falhas, fraturas e diques | Dados abertos CPRM/SGB — citar a fonte |
| OpenStreetMap | Rios, estradas e localidades | ODbL 1.0 — © OpenStreetMap contributors |
| Esri World Imagery | Imagem de satélite | Termos da Esri. Tiles © Esri — Source: Esri, i-cubed, USDA, USGS, AEX, GeoEye, Getmapping, Aerogrid, IGN, IGP, UPR-EGP, and the GIS User Community |

## Agradecimentos

A **Caroline Müller**, pelos dados de laboratório do LABLAM/UFSC, produzidos com a participação dela e do autor. Segundo Müller (2018), as saídas de campo, as análises químicas e as lâminas daquele trabalho tiveram apoio financeiro da Repsol.

## Como citar

> JESUS, A. H. de. **Seção 2D interativa — Taió**, versão 1.0. 2026. Projeto *Taió Plumbing System* — Mestrado em Geologia, UFSC. Disponível em: <https://thubaraleii.github.io/taio-plumbing-system-2d/secao_interativa.html>.

## Autoria

**Afonso Henrique de Jesus** — Mestrado em Geologia, Universidade Federal de Santa Catarina (UFSC).
Projeto: *Architecture and Geochemical Evolution of the Taió Intrusive Plumbing System* (Taió, SC — Bacia do Paraná).
