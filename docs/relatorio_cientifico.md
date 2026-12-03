# Previsão de incêndios rurais em Portugal continental: avaliação temporal e espacial

**Relatório científico — Aprendizagem Automática Aplicada, 2026/27**

**Universidade Fernando Pessoa**

## Resumo

Este trabalho avalia modelos de aprendizagem automática para prever incêndios
rurais em Portugal continental e analisa a sua generalização para períodos
futuros e distritos não observados no treino. Foram usados registos do
ICNF/SGIF de 2001–2025, harmonizados para 278 concelhos, e três alvos binários:
ocorrência diária, ocorrência de pelo menos um incêndio com área ardida final
igual ou superior a 10 ha, e dimensão final de uma ocorrência já conhecida no
momento do alerta. Compararam-se um baseline de prevalência, um baseline de
histórico recente, regressão logística e HistGradientBoosting, com validação
aleatória, temporal, espacial por distrito e espaciotemporal. A métrica
principal foi Average Precision (AP), interpretada em conjunto com a
prevalência de cada teste.

No teste temporal de 2021–2025, o HistGradientBoosting obteve AP de 0,3084,
0,0701 e 0,1159 nas Tarefas 1, 2 e 3, respetivamente, acima dos baselines de
prevalência correspondentes (0,0607, 0,0031 e 0,0446). Apesar deste sinal
preditivo, a taxa de falsos negativos foi elevada para incêndios significativos.
Uma ablação retrospetiva indicou ganhos de AP ao acrescentar meteorologia CEMS,
mas a hora física e a disponibilidade operacional da reanálise não foram
confirmadas. Os resultados mostram utilidade preditiva no conjunto estudado,
mas não demonstram desempenho operacional nem independência espacial
completa.

**Palavras-chave:** incêndios rurais; previsão; aprendizagem automática;
generalização espaciotemporal; desbalanceamento; CEMS; Portugal.

## 1. Introdução

Os incêndios rurais resultam da interação entre ignição, combustível,
meteorologia, topografia e atividade humana. A previsão de ocorrência e a
previsão da dimensão final são problemas relacionados, mas distintos: um
índice meteorológico de perigo descreve condições favoráveis ao comportamento
do fogo, não a probabilidade de existir uma ignição. Do mesmo modo, mapear
locais onde houve fogo no passado não equivale a prever a ocorrência num dia
futuro.

Uma avaliação aleatória pode produzir estimativas otimistas quando exemplos
de treino e teste partilham dependências temporais ou espaciais. O problema é
particularmente relevante neste estudo, cujas observações de concelho-dia e
incêndio são dependentes e cujos alvos têm prevalências diferentes. Por isso,
comparam-se protocolos aleatório, temporal, espacial e espaciotemporal, sem
tratar os seus resultados como estimativas intercambiáveis de um único
desempenho.

O objetivo é avaliar em que medida as features disponíveis em dois momentos
de previsão permitem discriminar os alvos definidos e como varia essa
capacidade quando se alteram o período, a região, o limiar de área ardida e a
informação meteorológica. As perguntas de investigação são:

- **RQ1:** até que ponto a informação disponível às 23:59 de d−1 prevê a
  ocorrência de incêndio no dia d?
- **RQ2:** até que ponto essa informação prevê pelo menos um incêndio com
  área ardida final `A ≥ Amin` no dia d?
- **RQ3:** no momento do alerta, é possível prever se uma ocorrência atingirá
  `A ≥ Amin`?
- **RQ4:** os modelos mantêm o desempenho em períodos futuros e/ou regiões
  não vistas?

## 2. Trabalhos relacionados

Caiado e Marques (2025) estudam a classificação diária de ocorrências em
quatro distritos portugueses, combinando registos do ICNF com meteorologia do
IPMA. Comparam regressão logística, Random Forest e XGBoost e usam uma
avaliação aleatória estratificada. O trabalho é próximo da Tarefa 1, mas não
avalia diretamente generalização a anos futuros ou a distritos excluídos. A
classe que o artigo designa *settlements* requer cautela: a variável ICNF
`AreaPov_ha` representa área ardida em povoamentos florestais, não em
povoações habitadas.

Laghmich et al. (2026) constroem um mapa nacional de suscetibilidade com
amostras MODIS equilibradas e preditores ambientais estáticos ou agregados.
O artigo reporta validação espacial, mas não previsão diária. A amostra
equilibrada e a definição de pontos sem deteção limitam a comparação direta
com a prevalência real de concelho-dia.

Roberts et al. (2017) mostram que a validação aleatória pode subestimar o
erro quando permanecem dependências entre treino e teste e defendem que os
blocos sejam escolhidos de acordo com o objetivo de previsão e a estrutura dos
dados. O bloqueio também pode forçar extrapolação e tornar a estimativa
conservadora para tarefas de interpolação. Saito e Rehmsmeier (2015)
fundamentam a leitura de métricas precisão-recall em classes raras: a
precisão torna explícita a fração de previsões positivas que está correta e
a linha de base PR depende da prevalência.

Jain et al. (2020) descrevem uma literatura ampla e heterogénea, com menos
estudos de previsão operacional do que de mapeamento e descrição de padrões
históricos. A revisão inclui trabalhos portugueses anteriores de previsão da
área ardida, pelo que a contribuição deste projeto não é apresentada como a
primeira previsão de dimensão em Portugal. Vitolo et al. (2020) explicam que
os índices GEFF-ERA5/FWI representam condições meteorológicas para o
comportamento potencial do fogo, condicionadas a ocorrer uma ignição. A
revisão bibliográfica é focada e narrativa, não uma pesquisa sistemática
exaustiva; consequentemente, a lacuna proposta é delimitada aos estudos
analisados.

## 3. Dados, alvos e features

### 3.1 Fontes e preparação

O conjunto principal provém do ficheiro combinado de ocorrências do
ICNF/SGIF, fornecido no âmbito da unidade curricular. Inclui 497 478 registos,
41 colunas e cobertura de 5 de janeiro de 2001 a 31 de dezembro de 2025. Após
a limpeza, uma linha sem chave de concelho foi excluída, resultando em
497 477 ocorrências. As grafias administrativas foram harmonizadas para 278
concelhos do continente e 18 distritos. A correspondência municipal foi
confirmada com a CAOP2025 da Direção-Geral do Território (DGT), em
PT-TM06/ETRS89 (EPSG:3763).

O dataset concelho × dia contém 2 538 418 observações (9 131 dias × 278
concelhos). A data da ocorrência é derivada de `DataHoraAlerta`, e não das
colunas de hora do ficheiro original, que apresentam inconsistências em 843
registos. O conjunto contém 15 164 ocorrências com área total registada como
zero e 8 378 registos assinalados como possíveis duplicados por coincidência
de freguesia e minuto de alerta. Estes últimos são suspeitas, não duplicados
confirmados.

Para a ablação meteorológica foram usados os índices diários CEMS/ERA5 de
2000–2025, agregados à CAOP2025 por média ponderada pela área de interseção
entre células e concelhos. O ano 2000 fornece o aquecimento das janelas para
o início de 2001. Foram construídas features dos sete índices do sistema
canadiano (FWI, FFMC, DMC, DC, ISI, BUI e DSR), com atrasos d−1 e d−2 e
agregados temporais anteriores. A série é retrospetiva; o carimbo `valid_time`
observado às 00:00 UTC e a documentação de valores próximos do meio-dia
local não bastam para confirmar a hora física nem a latência de publicação.

### 3.2 Definição das tarefas

`Amin` é o limiar da área ardida final usado exclusivamente para construir o
alvo. A área final nunca é uma feature.

| Tarefa | Instante e unidade | Alvo principal | Positivos/prevalência |
|---|---|---|---:|
| 1 | 23:59 de d−1; concelho × dia | Existiu pelo menos uma ocorrência no concelho no dia d | 281 580 / 11,09% |
| 2 | 23:59 de d−1; concelho × dia | Existiu pelo menos uma ocorrência com `A ≥ 10 ha` no dia d | 13 942 / 0,549% |
| 3 | `DataHoraAlerta`; ocorrência | A ocorrência atingiu `A ≥ 10 ha` | 15 851 / 3,19% |

Na Tarefa 2, os negativos incluem tanto dias sem incêndio como dias com
incêndios abaixo de `Amin`. Na Tarefa 3, o incêndio já existe e o modelo
estima se a sua área final ultrapassará o limiar. Assim, as duas tarefas de
dimensão têm populações e significados diferentes.

Assume-se que um concelho-dia sem registo corresponde a ausência de incêndio.
Essa equivalência não foi verificada por uma fonte independente. A Tarefa 1
principal mantém ocorrências com área zero, por serem ocorrências registadas;
uma variante sem área zero foi considerada como sensibilidade.

### 3.3 Features

Nas Tarefas 1 e 2, o conjunto principal tem nove features: mês, dia do ano,
dia da semana, contagens de incêndios no concelho nos 1, 7 e 30 dias
anteriores, dias desde o último incêndio e duas estatísticas de área de
incêndios já extintos nos 30 dias anteriores. As features de área usam a data
de extinção, pois a área final de um incêndio ainda ativo não é conhecida.

Na Tarefa 3, o conjunto principal tem seis features: mês, dia do ano, dia da
semana, hora do alerta e latitude/longitude. Código de distrito/concelho,
coordenadas projetadas e colunas com cobertura temporal problemática não
entram no conjunto principal. O FWI registado no ficheiro do ICNF também foi
excluído por não se conhecer a sua hora de cálculo. Em todas as tarefas,
colunas de alvo, área final, causa apurada e informação posterior ao instante
de previsão foram excluídas para reduzir leakage.

## 4. Metodologia experimental

### 4.1 Protocolos de avaliação

| Protocolo | Treino | Validação | Teste | Interpretação |
|---|---|---|---|---|
| Aleatório | Folds de treino | Interna ao treino | 5 folds aleatórios; na Tarefa 3, concelho-dia indivisível | Referência; mistura períodos e regiões |
| Temporal | 2001–2017 | 2018–2020 | 2021–2025 | Generalização para anos posteriores |
| Espacial | Distritos fora do fold de teste | Fold de distritos separado | 6 folds de 3 distritos, todos os anos | Generalização a distritos não vistos |
| Espaciotemporal | Outros distritos, 2001–2017 | Outros distritos, 2018–2020 | Distrito retido, 2021–2025 | Generalização simultânea no tempo e espaço |

Os folds espaciais são definidos por distrito. Distritos vizinhos podem
continuar semelhantes, pelo que o protocolo não garante independência
geográfica completa. Uma sensibilidade por macro-regiões não foi executada.
O protocolo aleatório é uma referência, não o resultado principal.

### 4.2 Modelos, limiar e métricas

Foram comparados o baseline constante de prevalência, um baseline simples de
histórico recente (Tarefas 1–2), regressão logística e
HistGradientBoosting. A logística usa imputação mediana e normalização num
`Pipeline`; a pesquisa inclui `C=1` e pesos de classe. O
HistGradientBoosting compara configurações pequenas de folhas e usa
ponderação de classe. A floresta aleatória foi excluída da comparação
principal devido ao custo computacional nos milhões de observações.

A Average Precision (AP) é a métrica principal por acomodar a avaliação de
classes raras. A AP é apresentada com a prevalência do teste, que constitui a
linha de base para pontuação constante. São também registadas ROC-AUC,
precisão, *recall*, F1, matriz de confusão, *balanced accuracy* e Brier score.
AP não é independente da prevalência e não deve ser comparada entre
populações sem contexto.

Os parâmetros e o limiar são escolhidos apenas na validação. Para os modelos
aprendidos e o baseline histórico, o limiar maximiza F1 na validação e é
aplicado sem alteração ao teste. O teste não participa na seleção. O baseline
constante usa limiar 0,5, pois a pontuação é constante.

### 4.3 Experiências complementares

Foram realizadas: (i) sensibilidade a `Amin` = 5, 10, 50 e 100 ha nas Tarefas
2–3; (ii) E5, comparação de ausência de tratamento, `class_weight="balanced"`
e subamostragem de negativos até 10:1, com logística; (iii) E3, ablação
meteorológica CEMS para `Amin=10 ha`; (iv) E9, caracterização de erros no
teste temporal; (v) E10, importância por permutação e dependência parcial; e
(vi) sensibilidade à exclusão dos possíveis duplicados na Tarefa 3.

Para a incerteza, foram obtidos intervalos bootstrap de 95% da AP, com 1 000
réplicas por experiência e amostragem de meses completos do teste. O bloco
mensal evita tratar observações do mesmo mês como independentes, mas os
intervalos são por dobra e não são intervalos de confiança da média entre
folds. Também foram comparadas seeds 42, 43 e 44 no protocolo aleatório.

## 5. Configuração experimental

A divisão temporal contém 1 726 102 concelhos-dia e 424 147 ocorrências no
treino; 304 688 concelhos-dia e 32 725 ocorrências na validação; e 507 628
concelhos-dia e 40 605 ocorrências no teste. No teste temporal, há 30 807
positivos na Tarefa 1, 1 597 na Tarefa 2 e 1 809 na Tarefa 3. A prevalência
de `A ≥ 10 ha` na Tarefa 2 diminui de 0,664% no treino para 0,315% no teste.

As experiências de referência sem CEMS usam seed 42. A E3 compara as mesmas
dobras por etapa de features, também com seed 42. As transformações são
ajustadas no treino de cada divisão. A E5 conserva a prevalência natural na
validação e no teste; a subamostragem afeta apenas o treino.

## 6. Resultados

### 6.1 Comparação principal sem CEMS

No teste temporal, o HistGradientBoosting excede a AP dos baselines nas três
tarefas. A Tarefa 2 apresenta a menor AP absoluta e a menor prevalência.

| Tarefa | Prevalência/AP baseline | Histórico | Logística | HistGradientBoosting |
|---|---:|---:|---:|---:|
| 1 — ocorrência diária | 0,0607 | 0,2360 | 0,2865 | **0,3084** |
| 2 — dia com incêndio ≥10 ha | 0,0031 | 0,0348 | 0,0376 | **0,0701** |
| 3 — ocorrência ≥10 ha | 0,0446 | — | 0,0680 | **0,1159** |

Na avaliação não temporal, o HistGradientBoosting teve a maior AP média nas
nove combinações tarefa/protocolo. A prevalência média do teste varia entre
protocolos; a tabela apresenta-a junto da AP para evitar interpretar diferenças
de pontuação sem a respetiva taxa base.

| Tarefa | Protocolo | Prevalência | Histórico | Logística | HistGradientBoosting |
|---|---|---:|---:|---:|---:|
| 1 | Aleatório | 11,09% | 0,4256 | 0,4809 | **0,5127** |
| 1 | Espacial | 11,33% | 0,3981 | 0,4478 | **0,4799** |
| 1 | Espaciotemporal | 6,15% | 0,2137 | 0,2581 | **0,2803** |
| 2 | Aleatório | 0,549% | 0,0465 | 0,0586 | **0,0920** |
| 2 | Espacial | 0,579% | 0,0498 | 0,0596 | **0,0832** |
| 2 | Espaciotemporal | 0,333% | 0,0392 | 0,0436 | **0,0660** |
| 3 | Aleatório | 3,19% | — | 0,0613 | **0,1072** |
| 3 | Espacial | 3,46% | — | 0,0546 | **0,0727** |
| 3 | Espaciotemporal | 4,77% | — | 0,0627 | **0,0851** |

Os resultados demonstram discriminação acima do baseline de prevalência nos
cenários avaliados, mas não permitem atribuir toda a diferença entre
protocolos à generalização: os conjuntos de teste também diferem em
prevalência e composição.

### 6.2 Ablação meteorológica CEMS (E3)

A comparação emparelhada do HistGradientBoosting usa as etapas
calendário → histórico → CEMS → localização para as Tarefas 1–2 e tempo →
CEMS → localização para a Tarefa 3. As etapas partilham a mesma divisão.

| Tarefa | Protocolo | Base de features | + CEMS | + localização |
|---|---|---:|---:|---:|
| 1 | Temporal | 0,3084 | 0,3344 | 0,3423 |
| 1 | Espacial | 0,4799 | 0,5021 | 0,5028 |
| 2 | Temporal | 0,0701 | 0,0759 | 0,0881 |
| 2 | Espacial | 0,0832 | 0,0962 | 0,0998 |
| 3 | Temporal | 0,0553 | 0,0782 | 0,1236 |
| 3 | Espacial | 0,0524 | 0,0780 | 0,0881 |

A AP aumentou após a adição de CEMS em todas as combinações reportadas. A
contribuição incremental de localização foi menor nas Tarefas 1–2 e mais
variável entre folds espaciais; na Tarefa 3 temporal, a localização acrescentou
0,0454 de AP após CEMS. Estes ganhos são retrospetivos e não demonstram que a
reanálise estivesse disponível no momento operacional da previsão.

Na comparação entre o FWI CEMS municipal e o FWI registado pelo ICNF, a
correlação de Spearman foi 0,939 ao nível de ocorrência e 0,952 em médias
concelho-dia ao alinhar a mesma data. O valor foi inferior ao alinhar CEMS com
o dia anterior. O resultado apoia o alinhamento de calendário, mas não
determina a hora física nem a latência de disponibilização.

### 6.3 Sensibilidade a `Amin` (E4)

A tabela seguinte usa a média de AP do HistGradientBoosting, seed 42 e amostra
principal, sem excluir registos assinalados como possíveis duplicados. Para
Tarefa 2, a AP diminui à medida que o limiar aumenta nos quatro protocolos.

| Tarefa | Protocolo | 5 ha | 10 ha | 50 ha | 100 ha |
|---|---|---:|---:|---:|---:|
| 2 | Temporal | 0,0802 | 0,0701 | 0,0242 | 0,0141 |
| 2 | Aleatório | 0,1343 | 0,0920 | 0,0429 | 0,0270 |
| 2 | Espacial | 0,1240 | 0,0832 | 0,0392 | 0,0242 |
| 2 | Espaciotemporal | 0,0739 | 0,0660 | 0,0300 | 0,0168 |
| 3 | Temporal | 0,1714 | 0,1159 | 0,0417 | 0,0290 |
| 3 | Aleatório | 0,1550 | 0,1072 | 0,0497 | 0,0367 |
| 3 | Espacial | 0,1112 | 0,0727 | 0,0338 | 0,0259 |
| 3 | Espaciotemporal | 0,1301 | 0,0851 | 0,0354 | 0,0238 |

O padrão acompanha o aumento da raridade: no conjunto total, os positivos da
Tarefa 2 diminuem de 22 255 (`Amin=5`) para 3 178 (`Amin=100`); na Tarefa 3,
de 26 236 para 3 416. A AP absoluta não mede sozinha a separação relativa
entre limiares com prevalências diferentes.

### 6.4 Estratégias para desbalanceamento (E5)

A E5 manteve fixa a regressão logística e comparou nenhuma estratégia,
ponderação `balanced` e subamostragem de negativos até 10:1. Não houve uma
estratégia vencedora universal. A tabela mostra a AP média por protocolo.

| Tarefa | Protocolo | Sem tratamento | Pesos `balanced` | Subamostragem 10:1 |
|---|---|---:|---:|---:|
| 1 | Temporal | 0,2815 | 0,2865 | 0,2815 |
| 1 | Aleatório | 0,4809 | 0,4790 | 0,4809 |
| 1 | Espacial | 0,4492 | 0,4483 | 0,4492 |
| 1 | Espaciotemporal | 0,2553 | 0,2593 | 0,2553 |
| 2 | Temporal | 0,0383 | 0,0376 | 0,0401 |
| 2 | Aleatório | 0,0586 | 0,0571 | 0,0589 |
| 2 | Espacial | 0,0604 | 0,0574 | 0,0594 |
| 2 | Espaciotemporal | 0,0453 | 0,0414 | 0,0452 |
| 3 | Temporal | 0,0684 | 0,0680 | 0,0681 |
| 3 | Aleatório | 0,0614 | 0,0614 | 0,0614 |
| 3 | Espacial | 0,0545 | 0,0545 | 0,0544 |
| 3 | Espaciotemporal | 0,0624 | 0,0619 | 0,0623 |

Os ganhos com subamostragem na Tarefa 2 temporal e aleatória são pequenos;
nos outros protocolos e na Tarefa 3 as diferenças são mínimas. A Tarefa 1
tem prevalência próxima de 1:9, pelo que o limite 10:1 não removeu exemplos.
Como a E5 usa apenas logística, não determina a estratégia ótima para
HistGradientBoosting.

### 6.5 Análise de erros (E9)

Os limiares foram selecionados por F1 na validação de 2018–2020 e aplicados
sem alteração ao teste temporal. A taxa de falsos negativos é
`FN / positivos reais`.

| Tarefa | Modelo | FP | FN | Taxa de FN | F1 |
|---|---|---:|---:|---:|---:|
| 1 — ocorrência | Logística | 22 415 | 20 830 | 67,6% | 0,3157 |
| 1 — ocorrência | HistGradientBoosting | 27 065 | 18 808 | 61,1% | 0,3435 |
| 2 — ≥10 ha | Logística | 2 097 | 1 394 | 87,3% | 0,1042 |
| 2 — ≥10 ha | HistGradientBoosting | 2 030 | 1 309 | 82,0% | 0,1471 |
| 3 — ≥10 ha | Logística | 1 855 | 1 645 | 90,9% | 0,0857 |
| 3 — ≥10 ha | HistGradientBoosting | 2 054 | 1 460 | 80,7% | 0,1657 |

Ambos os modelos deixam passar a maioria dos positivos nas Tarefas 2–3. Na
Tarefa 3, cerca de dois terços dos falsos negativos são ocorrências entre
10–50 ha; cerca de três quartos dos falsos positivos são incêndios abaixo de
1 ha. Na Tarefa 1, o HistGradientBoosting reduz falsos negativos face à
logística, mas produz mais falsos alarmes. Esta análise descreve o teste
temporal e não se presume que a distribuição de erros seja igual noutros
protocolos.

### 6.6 Explicabilidade (E10)

A importância por permutação é a queda média de AP após três permutações em
até 100 000 linhas do teste temporal. As curvas de dependência parcial usam
até 20 000 observações. As maiores quedas médias para HistGradientBoosting
foram:

| Tarefa | Features com maior importância (queda de AP) |
|---|---|
| 1 | Incêndios nos últimos 30 dias (0,0473); dias desde o último incêndio (0,0373); dia do ano (0,0196) |
| 2 | Área de incêndios extintos nos últimos 30 dias (0,0601); dias desde o último incêndio (0,0330); contagem de incêndios no dia anterior (0,0231) |
| 3 | Latitude (0,0513); longitude (0,0464); dia do ano (0,0254) |

O histórico recente domina as tarefas concelho-dia; no alerta, destacam-se
localização e sazonalidade. A importância pode ser redistribuída entre
features correlacionadas. A dependência parcial e a permutação descrevem o
comportamento do modelo, não relações causais; os desvios entre permutações
não são intervalos de confiança.

### 6.7 Incerteza e sensibilidade a possíveis duplicados

Os intervalos bootstrap de 95% da AP temporal para HistGradientBoosting são:

| Tarefa | AP | IC bootstrap 95% |
|---|---:|---:|
| 1 — ocorrência | 0,3084 | [0,2551; 0,3528] |
| 2 — ≥10 ha | 0,0701 | [0,0425; 0,1019] |
| 3 — ≥10 ha | 0,1159 | [0,1011; 0,1358] |

Cada intervalo usa 1 000 réplicas de amostragem de meses completos do teste.
Na avaliação aleatória, a variação média de AP entre seeds 42, 43 e 44 foi
inferior a 0,001 nas tarefas e modelos comparados. Os intervalos mensais são
por experiência/fold; não representam a incerteza da média entre distritos.

Na sensibilidade da Tarefa 3 foram excluídos 8 378 registos assinalados como
possíveis duplicados, dos quais 133 eram positivos para `A ≥ 10 ha`. As
mudanças médias de AP foram pequenas:

| Protocolo | Logística: completo → sem sinalizados | HistGradientBoosting: completo → sem sinalizados |
|---|---:|---:|
| Aleatório | 0,0613 → 0,0615 | 0,1072 → 0,1074 |
| Temporal | 0,0680 → 0,0682 | 0,1159 → 0,1153 |
| Espacial | 0,0546 → 0,0547 | 0,0727 → 0,0742 |
| Espaciotemporal | 0,0627 → 0,0626 | 0,0851 → 0,0879 |

Os registos são suspeitas e não duplicados confirmados. A sensibilidade
quantifica o efeito de excluir a população sinalizada; não altera a
interpretação do alvo nem prova que não exista leakage.

## 7. Discussão

### RQ1 — Ocorrência no dia seguinte

No teste temporal, a AP da Tarefa 1 com HistGradientBoosting foi 0,3084,
aproximadamente cinco vezes a prevalência de teste (0,0607), mostrando sinal
discriminativo útil neste conjunto. O histórico recente aumentou a AP
relativamente ao calendário isolado, e a ablação CEMS acrescentou ganho
retrospetivo. A taxa de falsos negativos de 61,1% mostra, no entanto, que
ultrapassar o baseline não significa identificar a maioria dos incêndios com
um limiar otimizado por F1.

### RQ2 — Dia com incêndio significativo

Para `Amin=10 ha`, a AP temporal foi 0,0701, acima da prevalência de 0,0031.
Este resultado mostra discriminação apesar da raridade extrema, mas a taxa
de falsos negativos do HistGradientBoosting foi 82,0%. A descida de AP com
limiares maiores acompanha a diminuição do número de positivos e reforça a
necessidade de reportar limiar, prevalência e custos de erro em conjunto.

### RQ3 — Dimensão no momento do alerta

Na Tarefa 3, a AP temporal foi 0,1159 contra prevalência de 0,0446. A
localização e a sazonalidade foram as features mais importantes segundo a
permutação. Apesar da AP acima do baseline, a taxa de falsos negativos foi
80,7%; a avaliação não sustenta a utilização do score como alerta operacional
sem uma decisão explícita sobre custos de falso negativo, calibração e
disponibilidade das features.

### RQ4 — Generalização temporal e espacial

Os protocolos produzem resultados distintos: por exemplo, a AP de Tarefa 1
foi 0,5127 no teste aleatório, 0,3084 no teste temporal, 0,4799 no espacial
e 0,2803 no espaciotemporal. A Tarefa 2 mostra 0,0920, 0,0701, 0,0832 e
0,0660, respetivamente. Isto demonstra que o desempenho depende do cenário de
avaliação, mas não permite atribuir as diferenças exclusivamente a leakage
ou a generalização: a prevalência, os anos e a composição territorial dos
testes também diferem. O bloqueio por distrito é uma avaliação mais exigente
que a divisão aleatória para alguns objetivos, mas não remove dependência
entre distritos vizinhos.

### Limitações

1. **Um único corte temporal principal:** treino 2001–2017, validação
   2018–2020 e teste 2021–2025; não foram avaliados múltiplos cortes futuros.
2. **Independência espacial incompleta:** os folds são distritos e podem
   incluir vizinhos com regimes de fogo semelhantes; não foi executada a
   sensibilidade por macro-regiões.
3. **Registos negativos:** ausência de registo é tratada como ausência de fogo,
   sem validação externa; área zero e possíveis duplicados também introduzem
   incerteza na construção dos alvos.
4. **CEMS:** o ganho da ablação é retrospetivo. O alinhamento diário não
   demonstra a hora física nem a disponibilidade da reanálise no momento da
   decisão.
5. **Desbalanceamento e limiar:** F1 foi usado para escolher o limiar, mas
   não representa necessariamente os custos operacionais; a E5 comparou
   estratégias apenas com logística.
6. **Calibração e interpretação:** não foi realizada uma análise formal de
   calibração; os scores não devem ser interpretados como probabilidades
   operacionais calibradas. A explicabilidade não estabelece causalidade.
7. **Âmbito de modelos e literatura:** a comparação usa modelos clássicos
   limitados por custo computacional; a revisão bibliográfica é focada, não
   sistemática.

## 8. Conclusões

Os resultados indicam que features de calendário e, sobretudo, histórico
recente permitem prever ocorrências e incêndios significativos acima do
baseline de prevalência. O HistGradientBoosting apresentou a maior AP média
nas combinações de referência avaliadas. A AP diminuiu em geral com o aumento
de `Amin`, e os resultados diferiram entre protocolos de avaliação.

A análise de erros revela que os modelos ainda falham a maioria dos incêndios
significativos ao limiar escolhido por F1. A E5 não identificou uma estratégia
de desbalanceamento universalmente superior; a E10 aponta o histórico como
principal para previsões concelho-dia e a localização/sazonalidade para a
classificação no alerta. A ablação CEMS melhorou a AP em todos os cenários
comparados, mas deve permanecer como resultado retrospetivo até se resolver a
incerteza temporal do produto.

Em resposta às RQ1–RQ4, existe evidência de sinal preditivo acima da
prevalência nos três alvos, mas o desempenho não elimina os falsos negativos
nem demonstra prontidão operacional. A generalização varia com o protocolo e
os resultados devem ser apresentados com a prevalência e as limitações de
cada teste. O trabalho fornece uma avaliação reprodutível da previsão de
ocorrência e dimensão em Portugal continental, não uma garantia de previsão
perfeita ou causal.

## 9. Reprodutibilidade e disponibilidade

O pipeline e os registos de execução estão no repositório. A configuração
principal usa seed 42. A execução registada foi feita com Python 3.14.7 e
scikit-learn 1.8.0. As métricas e parâmetros por experiência encontram-se em
`results/experiments.jsonl`, os intervalos bootstrap em
`results/uncertainty.jsonl`, e os resultados específicos em
`results/e5_imbalance.jsonl`, `results/cems_ablation.jsonl`,
`results/e9_error_analysis.json` e `results/e10_explainability.json`. Os
scripts de construção dos datasets e execução estão em `src/`; os comandos e
as dependências estão documentados no README.

Os dados brutos do ICNF foram fornecidos pelo docente e não estão incluídos
no Git. Os ficheiros CEMS e CAOP também permanecem fora do versionamento. A
reprodução integral exige obter essas fontes, configurar o acesso ao CEMS e
seguir as instruções de [README.md](../README.md) e
[data_sources.md](data_sources.md).

## Referências

- Caiado, J., & Marques, M. (2025). Predicting wildfire occurrences in
  Portugal using machine learning classification models. *Ecological
  Informatics, 92*, 103455. https://doi.org/10.1016/j.ecoinf.2025.103455
- Direção-Geral do Território (DGT). (2026). *Carta Administrativa Oficial de
  Portugal — CAOP2025*. https://www.dgterritorio.gov.pt/atividades/cartografia/cartografia-tematica/caop
- Instituto da Conservação da Natureza e das Florestas (ICNF). (2025).
  *Estatísticas de incêndios rurais*. https://www.icnf.pt/florestas/gfr/gfrgestaoinformacao/estatisticas
- Jain, P., Coogan, S. C. P., Subramanian, S. G., Crowley, M., Taylor, S., &
  Flannigan, M. D. (2020). A review of machine learning applications in
  wildfire science and management. *Environmental Reviews, 28*(4), 478–505.
  https://doi.org/10.1139/er-2020-0019
- Laghmich, M. A., Ariche, M., & Ahayk, B. (2026). Assessing wildfire
  susceptibility in Mediterranean forest ecosystems: a spatial ensemble
  machine learning approach in Portugal. *South-east European Forestry,
  17*(1), 26014. https://doi.org/10.15177/seefor.26-014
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
- Vitolo, C., Di Giuseppe, F., Barnard, C., Coughlan, R., San-Miguel-Ayanz,
  J., Libertá, G., & Krzeminski, B. (2020). ERA5-based global meteorological
  wildfire danger maps. *Scientific Data, 7*, 216.
  https://doi.org/10.1038/s41597-020-0554-z
- Copernicus Emergency Management Service (CEMS). (2026). *Fire danger
  indices historical data*. https://doi.org/10.24381/cds.0e89c522
