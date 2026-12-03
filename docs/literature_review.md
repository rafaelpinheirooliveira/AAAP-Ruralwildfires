# Revisão de literatura e contextualização

Esta revisão sintetiza seis trabalhos que cobrem previsão de ocorrência,
suscetibilidade espacial, validação com dados estruturados, métricas para
classes raras e meteorologia de perigo de incêndio. A comparação distingue
previsão temporal de ocorrência, mapeamento de suscetibilidade e previsão da
área ardida: são problemas relacionados, mas não equivalentes. A pesquisa é
uma revisão narrativa focada, não uma revisão sistemática exaustiva; por isso,
as lacunas identificadas abaixo são apresentadas como motivação do projeto e
não como prova de que não existam estudos anteriores.

## 1. Contexto e âmbito

A aprendizagem automática em ciência do fogo cobre problemas diversos:
caracterização de combustíveis, deteção e cartografia, meteorologia, ocorrência
e suscetibilidade, comportamento e efeitos do fogo, e apoio à gestão. Jain et
al. (2020) identificam 300 publicações relevantes até ao final de 2019 e
classificam 127 na área abrangente de ocorrência, suscetibilidade e risco. A
revisão salienta que uma parte considerável da literatura descreve ou mapeia
padrões históricos; são menos comuns os estudos que fazem previsão genuína ou
apoiam decisões operacionais. Esta distinção é central aqui: estimar onde o
fogo ocorreu no passado não equivale a prever incêndios em datas ou locais não
observados.

## 2. Estudos selecionados

| Referência | Problema e desenho | Relevância e cautela |
|---|---|---|
| Caiado e Marques (2025) | Classificação diária de ocorrências em quatro distritos portugueses, usando registos do ICNF, meteorologia do IPMA e três classes de uso/área | Referência próxima da Tarefa 1; a avaliação aleatória não demonstra generalização a anos ou regiões não vistos |
| Laghmich et al. (2026) | Mapeamento nacional de suscetibilidade com amostras MODIS equilibradas, preditores ambientais e validação espacial reportada em 78 blocos | Mostra uma aplicação espacial portuguesa, mas não previsão diária; o desenho e a prevalência amostrada limitam a comparação direta |
| Roberts et al. (2017) | Revisão, simulações e casos ecológicos sobre validação cruzada com dependência espacial, temporal, hierárquica ou filogenética | Fundamenta protocolos alinhados com o destino da previsão e a análise dos riscos de extrapolação |
| Saito e Rehmsmeier (2015) | Comparação de ROC, PR, ROC concentrada e curvas de custo, com simulações, revisão de estudos e reanálise | Fundamenta a leitura de métricas PR sob desbalanceamento; não é um estudo de incêndios |
| Vitolo et al. (2020) | Descrição do produto GEFF-ERA5, com índices do sistema canadiano calculados a partir da reanálise ERA5 | Explica o significado e as limitações dos índices de perigo usados como contexto meteorológico |
| Jain et al. (2020) | Revisão de âmbito (*scoping review*) de aplicações de aprendizagem automática em ciência e gestão do fogo | Contextualiza a diversidade dos problemas e inclui trabalhos portugueses anteriores sobre área ardida |

## 3. Síntese crítica

### Ocorrência diária em Portugal

Caiado e Marques (2025) estudam registos do ICNF de 2001–2023 em Lisboa,
Porto, Setúbal e Viseu, agregados por dia e por classe de área/uso, e juntam
variáveis meteorológicas do IPMA. Comparam regressão logística, Random Forest
e XGBoost e reportam precisão, *recall*, F1 e ROC-AUC, mas não Average
Precision. A metodologia menciona validação cruzada para afinação, mas a
avaliação final descrita é uma divisão aleatória estratificada,
não um teste em anos futuros ou em distritos inteiramente excluídos. O SMOTE
é aplicado ao treino, pelo que os resultados devem ser lidos como comparação
dentro daquele desenho, não como evidência de desempenho operacional fora da
amostra.

O artigo apresenta F1 acima de 0,93 para matos e destaca XGBoost nas
conclusões, embora os quadros mostrem que o melhor modelo depende da classe,
da métrica e da divisão. É uma referência direta para a Tarefa 1, mas não prova
generalização a anos futuros ou a outros concelhos.

Há uma cautela terminológica importante. O artigo designa uma classe como
*settlements*, mas a variável ICNF `AreaPov_ha` refere-se à área ardida em
povoamentos florestais, não a povoações habitadas. A correspondência exata
entre a classe traduzida no artigo e a variável original não fica
suficientemente clara para sustentar uma interpretação urbana ou de ignições
na interface urbano-florestal. Por isso, a classe não deve ser descrita como
incêndio em povoações sem confirmação da definição usada pelos autores.

### Suscetibilidade espacial em Portugal

Laghmich et al. (2026) estimam suscetibilidade espacial, não a probabilidade
de ocorrer um incêndio num dia futuro. O estudo usa 1 000 pontos positivos de
deteção ativa MODIS de 2015–2024 e 1 000 pontos negativos amostrados onde não
foi detetado fogo no período. Os preditores incluem NDVI, uso/cobertura do
solo, declive, temperatura da superfície, vento e distância a povoações; são
variáveis estáticas ou agregadas, e não uma série de condições diárias. Os
autores comparam Random Forest, CART, Gradient Boosting e XGBoost e reportam
validação cruzada espacial em 78 blocos. Para XGBoost, reportam exatidão de
90,03%, precisão de 86,17%, *recall* de 87,10%, F1 de 85,12% e AUC de 0,951.

Esses valores pertencem a uma amostra construída com prevalência de 50%, não
à prevalência natural de concelhos-dias. Não devem ser interpretados como
precisão operacional ou probabilidades calibradas para o território. Embora o
artigo descreva os 78 blocos como validação espacial, não apresenta informação
suficiente sobre a geometria e separação dos blocos para reproduzir a partição
ou avaliar independentemente a distância entre treino e teste. O artigo também
interpola previsões pontuais por *simple kriging* para produzir mapas; essa
etapa cartográfica não transforma a tarefa numa previsão temporal.

O próprio artigo reconhece limitações de amostragem/sub-registo e o uso de
preditores estáticos ou agregados. Contém ainda valores incompatíveis para a
área ardida em 2025: 25 429,5 ha numa passagem e 254 295 ha noutra, com
descrições de períodos diferentes. Esse número não deve ser reutilizado sem
consulta a uma fonte independente, como o ICNF.

### Validação com dependência espacial e temporal

Roberts et al. (2017) mostram que a validação aleatória pode subestimar o erro
de previsão quando observações de treino e teste permanecem dependentes. Dados
estruturados também permitem que o modelo explore preditores correlacionados
com espaço ou tempo que não representam relações causais; esta forma de
otimismo pode ocorrer mesmo quando os resíduos aparentam pouca autocorrelação
ou o modelo inclui uma estrutura de correlação. A validação por blocos separa
observações de forma deliberada e é mais adequada quando o objetivo é prever
novas regiões, períodos, grupos ou condições.

O artigo não recomenda um esquema universal. A dimensão e a disposição
dos blocos devem corresponder à pergunta de previsão e à escala da dependência.
Bloquear pode restringir a gama de preditores no treino e forçar extrapolação,
estimando um erro maior do que o relevante para uma tarefa de interpolação;
também pode produzir *folds* sem casos positivos em dados raros. A escala e a
organização dos blocos devem ser justificadas pelo objetivo da avaliação e
pela estrutura observada nos dados.

Assim, os resultados dos protocolos aleatório, temporal, espacial e
espaciotemporal respondem a cenários diferentes e devem ser apresentados
separadamente. A divisão por distrito, por si só, também não garante
independência entre distritos vizinhos.

### Desbalanceamento e métricas

Saito e Rehmsmeier (2015) comparam curvas ROC,
precisão-recall (PR), ROC concentrada e curvas de custo através de simulações
com diferentes prevalências, de uma análise de artigos de bioinformática e de
uma reanálise de classificadores de miRNA. Nas simulações, uma taxa de falsos
positivos semelhante pode representar números muito diferentes de falsos
alarmes quando a classe negativa é dominante. A curva ROC não torna essa
diferença explícita, enquanto a precisão mostra diretamente a fração de
previsões positivas que está correta. Os autores mostram também que a linha
de base da curva PR é a prevalência da classe positiva; por isso, a área sob a
curva PR de um classificador aleatório também depende da prevalência.

Isto apoia usar *Average Precision* (AP), a métrica PR adotada neste projeto,
como métrica principal para classes raras, e justifica reportá-la junto da
prevalência de cada teste. Não significa que AP seja independente da
população, que os valores de testes com prevalências diferentes sejam
diretamente comparáveis, ou que ROC-AUC deixe de ter utilidade como métrica
complementar. O estudo não usa dados de incêndios; a sua evidência metodológica
apoia a escolha da métrica, mas não permite antecipar o desempenho nos dados
portugueses. Além disso, os autores discutem a área PR e a interpolação
específica das curvas PR; a AP de `average_precision_score` é a definição
operacional adotada aqui e não deve ser confundida sem ressalvas com qualquer
cálculo trapezoidal de área PR. No projeto, a prevalência da Tarefa 2 cai de
0,664% no treino para 0,315% no teste temporal, reforçando a necessidade dessa
contextualização.

### Índices meteorológicos e limites do CEMS

Vitolo et al. (2020) descrevem o GEFF-ERA5, que calcula diariamente índices
do sistema canadiano de perigo meteorológico de incêndio a partir da reanálise
ERA5. Na versão descrita no artigo, os campos são compostos para representar
condições próximas do meio-dia local; a grelha determinística tem resolução de
0,25° (cerca de 28 km), enquanto os produtos de conjunto têm resolução mais
grosseira. O artigo descreve dados consolidados de 1979–2019 e refere a
expansão futura para 1950 — não 1940. O período e a versão do artigo não devem
ser confundidos com a disponibilidade do produto CEMS descarregado para este
projeto, que tem de ser documentada a partir dos próprios ficheiros e da
versão atual do catálogo.

O FWI e os restantes índices representam condições meteorológicas que afetam
a humidade dos combustíveis e o comportamento potencial do fogo, condicionadas
a que ocorra uma ignição; não estimam a probabilidade de ignição. Como o FWI
não é diretamente observável, Vitolo et al. comparam reanálises e discutem
incerteza de modelo, em vez de o tratar como uma verdade observada. Os autores
advertem também que a reanálise é homogénea no espaço e no tempo, mas não
dispensa observações locais de fogo e não elimina erros no processo de
reanálise. Para este projeto, a associação dos índices municipais com
ocorrências do ICNF é uma verificação de coerência/alinhamento, não uma
validação independente do FWI nem prova de disponibilidade operacional
naquele instante.

### Panorama da área e da previsão de dimensão

Jain et al. (2020) organizam a literatura em seis domínios e identificam como
métodos frequentes Random Forest, MaxEnt, redes neuronais, árvores de decisão,
SVM e algoritmos genéticos. Os autores destacam questões que também se aplicam
a este projeto: compatibilidade de escala temporal e espacial entre alvo e
preditores, representatividade das amostras, viés de seleção, mudanças nos
procedimentos de registo, interpretabilidade e necessidade de conhecimento do
domínio. A revisão é um mapeamento do campo, não uma comparação quantitativa
sistemática dos modelos; os seus números descrevem a literatura pesquisada
até 2019, não o estado completo da área em 2026.

Jain et al. (2020), na sua revisão, também descrevem trabalhos anteriores de
previsão da área ardida em Portugal, incluindo o estudo de Cortez e Morais
(2007) em Montesinho e uma classificação de dimensão do fogo com limiar
superior a 5 ha por Xie e Peng (2019).
Assim, não é defensável apresentar a previsão de dimensão do incêndio em
Portugal, por si só, como novidade. A contribuição potencial do presente
projeto deve ser formulada de forma mais específica: comparar tarefas,
protocolos de validação e conjuntos de informação num quadro comum para
concelhos de Portugal continental, distinguindo a previsão antes do dia do
incêndio da classificação no momento do alerta.

## 4. Síntese para as perguntas de investigação

- **RQ1–RQ2 (features e informação meteorológica):** Caiado e Marques fornecem
  um antecedente de previsão diária com meteorologia, enquanto Vitolo et al.
  explicam o que os índices CEMS representam e o que não representam. A
  contribuição empírica do projeto é a ablação controlada das famílias de
  features; a literatura não permite atribuir causalmente ganhos ao FWI.
- **RQ3 (tarefas e dimensão):** Jain et al. mostram que já existem estudos
  portugueses sobre área ardida e classes de dimensão. O foco diferenciador
  deve ser a definição operacional das tarefas e dos instantes de previsão,
  não a alegação de ser o primeiro estudo de dimensão.
- **RQ4 (generalização):** Roberts et al. sustentam a comparação explícita
  entre validação aleatória e bloqueios alinhados com a previsão pretendida.
  Os resultados por protocolo não são estimativas intercambiáveis de um único
  desempenho universal.

## 5. Limites desta revisão e da evidência

Esta síntese é focada nos artigos de referência do projeto e não resulta de uma
pesquisa sistemática com critérios de inclusão/exclusão e cobertura de bases
de dados documentadas. A lacuna sobre comparação conjunta dos protocolos em
Portugal deve, portanto, ser apresentada no relatório como motivação sustentada
pelos estudos analisados, e não como prova de inexistência de trabalhos
relacionados. As limitações dos próprios dados e experiências do projeto —
incluindo prevalências distintas, ausência de um teste operacional em novos
anos, possíveis duplicados e incerteza sobre o instante de disponibilidade do
CEMS — também devem ser separadas das conclusões dos artigos.

## Referências

- Caiado, J., & Marques, M. (2025). Predicting wildfire occurrences in Portugal
  using machine learning classification models. *Ecological Informatics, 92*,
  103455. https://doi.org/10.1016/j.ecoinf.2025.103455
  PDF:
  https://fenix.iseg.ulisboa.pt/downloadFile/1126033050844638/Paper_EcologicalInformatics_2025.pdf
- Jain, P., Coogan, S. C. P., Subramanian, S. G., Crowley, M., Taylor, S., &
  Flannigan, M. D. (2020). A review of machine learning applications in wildfire
  science and management. *Environmental Reviews, 28*(4), 478–505.
  https://doi.org/10.1139/er-2020-0019
  Texto integral (versão de autor): https://arxiv.org/abs/2003.00646
- Laghmich, M. A., Ariche, M., & Ahayk, B. (2026). Assessing wildfire
  susceptibility in Mediterranean forest ecosystems: a spatial ensemble machine
  learning approach in Portugal. *South-east European Forestry, 17*(1), 26014.
  https://doi.org/10.15177/seefor.26-014
- Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J.,
  Guillera-Arroita, G., Hauenstein, S., Lahoz-Monfort, J. J., Schröder, B.,
  Thuiller, W., Warton, D. I., Wintle, B. A., Hartig, F., & Dormann, C. F.
  (2017). Cross-validation strategies for data with temporal, spatial,
  hierarchical, or phylogenetic structure. *Ecography, 40*(8), 913–929.
  https://doi.org/10.1111/ecog.02881
- Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more
  informative than the ROC plot when evaluating binary classifiers on
  imbalanced datasets. *PLOS ONE, 10*(3), e0118432.
  https://doi.org/10.1371/journal.pone.0118432
  Texto integral: https://pmc.ncbi.nlm.nih.gov/articles/PMC4349800/
- Vitolo, C., Di Giuseppe, F., Barnard, C., Coughlan, R., San-Miguel-Ayanz, J.,
  Libertá, G., & Krzeminski, B. (2020). ERA5-based global meteorological
  wildfire danger maps. *Scientific Data, 7*, 216.
  https://doi.org/10.1038/s41597-020-0554-z
  Texto integral: https://pmc.ncbi.nlm.nih.gov/articles/PMC7341852/
