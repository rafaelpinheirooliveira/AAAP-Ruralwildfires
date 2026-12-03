# Previsão de risco de incêndios rurais em Portugal e generalização espaciotemporal

Projeto semestral de Aprendizagem Automática Aplicada (AAAP), UFP, 2026/27.
Trabalho individual.

## Objetivo

Investigar em que medida a Aprendizagem Automática consegue apoiar a avaliação
do risco de incêndio rural em Portugal continental e, sobretudo, se os modelos
mantêm o desempenho em **períodos futuros** e em **regiões não vistas no
treino**.

## Tarefas

Todas são classificações binárias. `Amin` é o limiar de área ardida final que
define um incêndio significativo (`A ≥ Amin`).

| Tarefa | Momento da previsão | Unidade de observação | Pergunta |
|---|---|---|---|
| 1 | 23:59 do dia d−1 | concelho × dia | Haverá pelo menos um incêndio no dia d? |
| 2 | 23:59 do dia d−1 | concelho × dia | Haverá pelo menos um incêndio com `A ≥ Amin` no dia d? |
| 3 | `DataHoraAlerta` | ocorrência | Esta ocorrência vai atingir `A ≥ Amin`? |

A área ardida final só é usada para construir o alvo, nunca como feature.

## Questões de investigação

- **RQ1:** até que ponto a informação disponível às 23:59 de d−1 prevê a ocorrência de incêndio no dia d?
- **RQ2:** e a ocorrência de pelo menos um incêndio com `A ≥ Amin`?
- **RQ3:** no momento do alerta, é possível prever se a ocorrência atingirá `A ≥ Amin`?
- **RQ4:** os modelos mantêm o desempenho em períodos futuros e/ou regiões não vistas?

## Estado atual

**Estado técnico:** construção dos dados e experiências principais concluídas.
**Entrega final:** está preparado o
[relatório científico](docs/relatorio_cientifico.md) e concluída a revisão
bibliográfica indicada no projeto. Falta apenas preparar a apresentação e a
defesa.

- [x] Dados de ocorrências do ICNF/SGIF 2001–2025 obtidos e auditados
- [x] Limpeza dos registos (`src/clean_sgif.py`)
- [x] Dataset de ocorrências, Tarefa 3 (`src/build_occurrence_dataset.py`)
- [x] Dataset concelho × dia, Tarefas 1 e 2 (`src/build_territory_day_dataset.py`)
- [x] EDA da área ardida e escolha de `Amin` (`src/eda_burned_area.py`)
- [x] Definição das tarefas e dos alvos (`docs/tasks_and_targets.md`)
- [x] Inventário de features com hora de disponibilidade e riscos de leakage (`docs/feature_inventory.md`)
- [x] Metodologia experimental (`docs/experimental_methodology.md`)
- [x] Documentação das fontes: ICNF, CAOP e CEMS anual 2000–2025
- [x] Agregação espacial dos 26 anos CEMS e construção das features até d−1
- [x] Comparação do FWI CEMS com o ICNF nas ocorrências de 2001–2025
- [x] Avaliação reprodutível sem CEMS: modelos temporais, aleatórios, espaciais e espaciotemporais
- [x] Sensibilidade da Tarefa 3 sem os 8 378 registos marcados como possíveis duplicados
- [x] Sensibilidade a `Amin` (5, 10, 50 e 100 ha) nas Tarefas 2 e 3
- [x] E5 — comparação de estratégias de desbalanceamento nas três tarefas e quatro protocolos
- [x] Incerteza por bootstrap mensal em blocos
- [x] E9 — análise de erros no teste temporal principal, para as três tarefas e dois modelos
- [x] E10 — importância por permutação e dependência parcial nos três alvos
- [x] E3 — ablação meteorológica CEMS (Amin=10 ha), protocolos temporal e
      espacial, três tarefas e dois modelos
- [x] Saito e Rehmsmeier (2015): texto integral lido e justificação da PR-AUC revista
- [x] Relatório científico final (`docs/relatorio_cientifico.md`)
- [x] Revisão bibliográfica dos artigos prioritários concluída
- [ ] Preparação da apresentação e defesa

**CEMS:** a série anual foi obtida e integrada, e a ablação retrospetiva com
meteorologia foi concluída. A comparação com o ICNF favorece o alinhamento pela
mesma data de calendário, mas não confirma a hora física exata nem a
disponibilidade operacional da reanálise.

## Dados

| Fonte | Instituição | Conteúdo | Estado |
|---|---|---|---|
| Registos de incêndios SGIF 2001–2025 | ICNF | 497 478 ocorrências, 41 colunas, Portugal continental (278 concelhos), de 2001-01-05 a 2025-12-31 | Obtido |
| Limites administrativos (CAOP2025) | DGT | Geometrias e áreas dos concelhos | Obtida localmente; ficheiros fora do Git |
| Índices de perigo de incêndio diários (CEMS, ERA5) | Copernicus | FWI e componentes, grelha de 0,25° | Anuais 2000–2025 agregados; features construídas para 2001–2025; hora/disponibilidade exatas pendentes |

Os dados **não são versionados no Git**. O ficheiro de registos do ICNF foi
fornecido pelo professor da UC. Para reproduzir o projeto:

1. Obter `Combined_Registos_Incendios_SGIF_2001_2025.xlsx` junto do docente.
   A origem institucional é o
   [ICNF, estatísticas de incêndios rurais](https://www.icnf.pt/florestas/gfr/gfrgestaoinformacao/estatisticas).
2. Colocá-lo em `data/raw/Combined_Registos_Incendios_SGIF_2001_2025.xlsx`.
3. Obter o [GeoPackage CAOP2025 do continente](https://geo2.dgterritorio.gov.pt/caop/CAOP_Continente_2025-gpkg.zip)
   e a tabela de [áreas CAOP2025](https://www.dgterritorio.gov.pt/sites/default/files/ficheiros-cartografia/Areas_Freg_Mun_Dist_Pais_CAOP2025.zip)
   na [página da DGT](https://www.dgterritorio.gov.pt/atividades/cartografia/cartografia-tematica/caop),
   e guardá-los em `data/raw/caop/`.

Descrição das colunas e auditoria da disponibilidade temporal das features:
`docs/` (ver abaixo).

## Estrutura do repositório

```
.
├── README.md
├── requirements.txt
├── .gitignore
├── configs/        # seed, Amin, período de estudo
├── data/           # fora do Git (raw/ e processed/)
├── docs/           # documentação (ver abaixo)
├── notebooks/      # análise exploratória
├── results/        # figuras e tabelas
└── src/            # limpeza, construção dos datasets e EDA
```

### Documentação (`docs/`)

| Ficheiro | Conteúdo |
|---|---|
| `data_sources.md` | Fontes de dados, cobertura, limitações e anomalias |
| `tasks_and_targets.md` | Tarefas 1 a 3, alvos e prevalências |
| `feature_inventory.md` | Features, hora de disponibilidade e riscos de leakage |
| `experimental_methodology.md` | Protocolos de avaliação, modelos, métricas e experiências |
| `literature_review.md` | Revisão de literatura e contextualização dos artigos prioritários |
| `relatorio_cientifico.md` | Relatório científico |
| `apresentacao_defesa/` | Estrutura dos slides, guião e perguntas de defesa |
| `icnf_fire_desc_pt.md` | Dicionário de dados (fornecido pelo professor) |
| `auditoria_disponibilidade_features_sgif_pt.md` | Auditoria da disponibilidade (fornecida pelo professor) |

## Reprodução

Testado em Python 3.12 e 3.14. Executar a partir da raiz do repositório, com o
ficheiro do ICNF já em `data/raw/`.

```powershell
# 1. ambiente (Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

```bash
# 1. ambiente (macOS / Linux)
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

```bash
# 2. pipeline (a leitura do xlsx demora 4 a 10 minutos)
python src/clean_sgif.py                    # -> data/processed/sgif_clean.parquet
python src/build_occurrence_dataset.py      # -> data/processed/occurrences.parquet
python src/build_territory_day_dataset.py   # -> data/processed/territory_day.parquet
python src/eda_burned_area.py               # -> results/figures/ e results/amin_candidates.md
```

### Meteorologia (CEMS)

Os NetCDF anuais locais cobrem 2000–2025; 2000 fornece o aquecimento das
janelas no início de 2001. Os dados brutos não são versionados no Git. Para
obter a série de novo, configurar `~/.cdsapirc` e executar
`python src\download_cems.py`; o descarregador pede também 2000 e reconhece
ficheiros anuais com nomes `CEMS_YYYY.nc` ou `cems_fire_YYYY.nc`. Depois de
obter os ficheiros e a CAOP2025, reproduzir a integração e a validação:

```bash
python src/integrate_cems.py
python src/attach_cems_features.py
python src/validate_cems_fwi.py
```

O agregador aceita `CEMS_YYYY.nc` e `cems_fire_YYYY.nc`; inclui 2000 para
calcular as janelas completas de sete dias desde 1 de janeiro de 2001. A
integração espacial calcula a média ponderada pela área de interseção com os
278 concelhos. As features incluem valores de d−1 e d−2 e médias/máximos dos
três e sete dias anteriores; a série final contém apenas 2001–2025.
O sidecar `data/processed/cems_features.parquet` é unido aos datasets base
durante o carregamento das experiências, pelas chaves data e concelho; os
parquets originais de ocorrências e concelho-dia não são sobrescritos.

A comparação 2001–2025 do FWI CEMS municipal com o FWI do ICNF nas ocorrências
teve Spearman 0,939 ao alinhar a mesma data, 0,902 ao usar o dia anterior e
0,833 o dia seguinte (nível ocorrência); em médias concelho-dia, 0,952, 0,916
e 0,853, respetivamente. O carimbo `valid_time` observado nos ficheiros é
00:00 UTC. A associação apoia o alinhamento de calendário, mas não determina
a hora física a que o índice se refere nem a latência de publicação. Por isso,
as experiências usam apenas dados até d−1 e são retrospetivas, não previsões
operacionais.

### Modelação e avaliação

Depois de gerar os datasets de ocorrências e concelho-dia, executar uma tarefa
e protocolo por comando:

```powershell
python src/run_experiments.py --task 1 --protocol temporal
python src/run_experiments.py --task 2 --protocol temporal
python src/run_experiments.py --task 3 --protocol temporal
```

Protocolos disponíveis: `random`, `temporal`, `spatial` e `spatiotemporal`.
`--dry-run` mostra os tamanhos e positivos de cada divisão sem treinar;
`--max-folds 1` permite testar um fold espacial. Cada execução acrescenta
métricas e parâmetros a `results/experiments.jsonl`. O pipeline compara
prevalência, histórico recente quando aplicável, regressão logística e
HistGradientBoosting; os limiares dos modelos são escolhidos na validação.
`--resume` retoma execuções interrompidas sem repetir dobras já guardadas.
Features CEMS só entram quando se escolhe explicitamente um conjunto `*-cems`.
Nos conjuntos CEMS, a logística usa `max_iter=1000` para convergir com as
features meteorológicas; esse valor fica registado nos parâmetros da execução.
As experiências de referência sem CEMS mantêm a configuração original.
Para a sensibilidade a possíveis duplicados da Tarefa 3, acrescenta
`--exclude-possible-duplicates`; os resultados ficam identificados no JSONL.

### Resultados de referência

Se a execução estiver correta, os relatórios gerados em `data/processed/`
devem coincidir com estes valores.

| Passo | Resultado |
|---|---|
| Limpeza | 497 478 linhas à entrada, 497 477 à saída (1 sem chave de concelho) |
| Concelhos e distritos | 379 grafias unificadas em 278 concelhos, 18 distritos |
| Anomalias marcadas | 843 inconsistências de hora, 32 coordenadas inválidas, 15 164 áreas zero, 8 378 possíveis duplicados |
| Ocorrências (Tarefa 3, `Amin` = 10 ha) | 497 477 linhas; 15 851 positivos (3,19%) |
| Concelho × dia (Tarefas 1 e 2) | 2 538 418 linhas (9 131 dias × 278 concelhos); `y_fire` 281 580 (11,09%); `y_sig_amin10` 13 942 (0,55%) |

### Avaliação temporal (sem CEMS)

Teste temporal fechado: 2021–2025; seleção do modelo e do limiar na validação
2018–2020. A métrica principal é Average Precision (AP); a prevalência é o AP
do baseline constante. Estes são resultados iniciais, não substituem as
avaliações espacial e espaciotemporal nem as análises de sensibilidade.

| Tarefa | Prevalência no teste | Baseline | Histórico | Logística | HistGradientBoosting |
|---|---:|---:|---:|---:|---:|
| 1 — ocorrência | 6,07% | 0,0607 | 0,2360 | 0,2865 | **0,3084** |
| 2 — incêndio ≥10 ha | 0,315% | 0,0031 | 0,0348 | 0,0376 | **0,0701** |
| 3 — ocorrência ≥10 ha | 4,46% | 0,0446 | — | 0,0680 | **0,1159** |

O CEMS foi deliberadamente excluído: é uma reanálise e a sua disponibilidade
operacional no instante previsto não foi demonstrada.

### Avaliação não temporal (sem CEMS)

Média da Average Precision (AP) entre os cinco folds aleatórios ou seis folds
por distrito. Para o baseline constante, a AP é igual à prevalência indicada.
Cada fold e as métricas complementares estão em `results/experiments.jsonl`.

| Tarefa | Protocolo | Prevalência / AP baseline | Histórico (AP) | Logística (AP) | HistGradientBoosting (AP) |
|---|---|---:|---:|---:|---:|
| 1 — ocorrência | Aleatório | 11,09% | 0,4256 | 0,4809 | **0,5127** |
| 1 — ocorrência | Espacial | 11,33% | 0,3981 | 0,4478 | **0,4799** |
| 1 — ocorrência | Espaciotemporal | 6,15% | 0,2137 | 0,2581 | **0,2803** |
| 2 — incêndio ≥10 ha | Aleatório | 0,549% | 0,0465 | 0,0586 | **0,0920** |
| 2 — incêndio ≥10 ha | Espacial | 0,579% | 0,0498 | 0,0596 | **0,0832** |
| 2 — incêndio ≥10 ha | Espaciotemporal | 0,333% | 0,0392 | 0,0436 | **0,0660** |
| 3 — ocorrência ≥10 ha | Aleatório | 3,19% | — | 0,0613 | **0,1072** |
| 3 — ocorrência ≥10 ha | Espacial | 3,46% | — | 0,0546 | **0,0727** |
| 3 — ocorrência ≥10 ha | Espaciotemporal | 4,77% | — | 0,0627 | **0,0851** |

Em média, ambos os modelos aprendidos superam o baseline de prevalência em
todos os protocolos e tarefas; o HistGradientBoosting tem a maior AP média
nas nove combinações. A dispersão entre folds é importante, sobretudo nos
protocolos espaciais, e os valores não devem ser comparados sem considerar a
prevalência e a composição de cada teste. Isto completa a comparação de
referência sem CEMS. As análises E4 e E5 são apresentadas abaixo; a ablação
meteorológica com CEMS está documentada na secção seguinte.

### Ablação meteorológica CEMS (E3)

Esta comparação é retrospetiva e usa `Amin` = 10 ha, seed 42, logística e
HistGradientBoosting, nos testes temporal e espacial. A ordem das ablações é:

| Tarefa | Etapas dos conjuntos de features |
|---|---|
| 1 e 2 | `calendar` → `history` → `history-cems` → `history-location-cems` |
| 3 | `temporal` → `temporal-cems` → `temporal-location-cems` |

Cada etapa usa o mesmo protocolo e as mesmas dobras, permitindo comparar AP
emparelhada. Os resultados completos ficam em
`results/cems_ablation.jsonl`; para validar a cobertura de todas as tarefas,
protocolos e modelos e calcular diferenças entre etapas:

```powershell
python src\run_cems_ablation.py --dry-run
python src\run_cems_ablation.py
python src\summarize_cems_ablation.py
```

Foram verificados 154 registos (três tarefas, dois protocolos, dois modelos e
as respetivas etapas). A tabela apresenta a AP média; nos protocolos espaciais,
mostra média ± desvio padrão entre seis folds. O protocolo temporal tem um
único período de teste, pelo que não tem desvio entre folds.

| Tarefa | Protocolo | Modelo | Base | +Histórico | +CEMS | +Localização |
|---|---|---|---:|---:|---:|---:|
| 1 | Temporal | Logística | 0,0552 | 0,2865 | 0,3096 | 0,3159 |
| 1 | Temporal | HistGradientBoosting | 0,1211 | 0,3084 | 0,3344 | 0,3423 |
| 1 | Espacial | Logística | 0,1113 ± 0,0317 | 0,4478 ± 0,1202 | 0,4740 ± 0,1262 | 0,4779 ± 0,1273 |
| 1 | Espacial | HistGradientBoosting | 0,2313 ± 0,0655 | 0,4799 ± 0,1222 | 0,5021 ± 0,1268 | 0,5028 ± 0,1266 |
| 2 | Temporal | Logística | 0,0027 | 0,0376 | 0,0390 | 0,0398 |
| 2 | Temporal | HistGradientBoosting | 0,0063 | 0,0701 | 0,0759 | 0,0881 |
| 2 | Espacial | Logística | 0,0059 ± 0,0027 | 0,0596 ± 0,0256 | 0,0696 ± 0,0269 | 0,0708 ± 0,0307 |
| 2 | Espacial | HistGradientBoosting | 0,0189 ± 0,0076 | 0,0832 ± 0,0348 | 0,0962 ± 0,0376 | 0,0998 ± 0,0382 |
| 3 | Temporal | Logística | 0,0390 | — | 0,0679 | 0,0770 |
| 3 | Temporal | HistGradientBoosting | 0,0553 | — | 0,0782 | 0,1236 |
| 3 | Espacial | Logística | 0,0340 ± 0,0114 | — | 0,0622 ± 0,0174 | 0,0674 ± 0,0246 |
| 3 | Espacial | HistGradientBoosting | 0,0524 ± 0,0146 | — | 0,0780 ± 0,0202 | 0,0881 ± 0,0152 |

Adicionar CEMS aumentou a AP média em todas as combinações. O ganho emparelhado
foi de 0,0231–0,0260 na Tarefa 1 temporal e 0,0222–0,0262 na espacial; na
Tarefa 2, 0,0014–0,0058 e 0,0100–0,0129, respetivamente; na Tarefa 3,
0,0229–0,0289 e 0,0256–0,0282. A localização acrescentou ganhos menores e
mais variáveis entre folds, em especial na avaliação espacial. Estes são
resultados retrospetivos: não provam que o CEMS estivesse disponível à hora
operacional da previsão. Os contrastes emparelhados por etapa estão em
`results/cems_ablation_summary.json`.

### Sensibilidade ao limiar `Amin` (Tarefas 2 e 3)

Os limiares 5, 10, 50 e 100 ha foram avaliados nos quatro protocolos. À medida
que `Amin` aumenta, os positivos tornam-se mais raros e a AP tende a diminuir:

| Tarefa | Protocolo | Amin 5 ha | Amin 10 ha | Amin 50 ha | Amin 100 ha |
|---|---|---:|---:|---:|---:|
| 2 — incêndio significativo | Temporal | 0,0802 | 0,0701 | 0,0242 | 0,0141 |
| 2 — incêndio significativo | Aleatório | 0,1343 | 0,0920 | 0,0429 | 0,0270 |
| 2 — incêndio significativo | Espacial | 0,1240 | 0,0832 | 0,0392 | 0,0242 |
| 2 — incêndio significativo | Espaciotemporal | 0,0739 | 0,0660 | 0,0300 | 0,0168 |
| 3 — dimensão no alerta | Temporal | 0,1714 | 0,1159 | 0,0417 | 0,0290 |
| 3 — dimensão no alerta | Aleatório | 0,1550 | 0,1072 | 0,0497 | 0,0367 |
| 3 — dimensão no alerta | Espacial | 0,1112 | 0,0727 | 0,0338 | 0,0259 |
| 3 — dimensão no alerta | Espaciotemporal | 0,1301 | 0,0851 | 0,0354 | 0,0238 |

A tabela usa a AP média do HistGradientBoosting, seed 42, na amostra principal
sem excluir os registos assinalados como possíveis duplicados. As prevalências
de teste por `Amin` estão reportadas por dobra no JSONL. Os resultados mostram
que a dificuldade aumenta com a raridade da classe, não que os limiares
elevados sejam necessariamente inferiores em separação relativa (a ROC-AUC
pode subir).

### E5 — estratégias de desbalanceamento

Comparação da regressão logística (`C=1`) com dados de treino sem tratamento,
`class_weight="balanced"` e subamostragem aleatória de negativos até 10:1.
As três estratégias usam as mesmas dobras; validação e teste mantêm a
prevalência natural, e cada limiar F1 é escolhido na validação. A tabela mostra
a média da AP e do F1 entre dobras (a temporal tem uma dobra).

| Tarefa | Protocolo | AP: sem / peso / 10:1 | F1: sem / peso / 10:1 |
|---|---|---:|---:|
| 1 | Temporal | 0,2815 / 0,2865 / 0,2815 | 0,3191 / 0,3157 / 0,3191 |
| 1 | Aleatório | 0,4809 / 0,4790 / 0,4809 | 0,4684 / 0,4763 / 0,4684 |
| 1 | Espacial | 0,4492 / 0,4483 / 0,4492 | 0,4363 / 0,4421 / 0,4363 |
| 1 | Espaciotemporal | 0,2553 / 0,2593 / 0,2553 | 0,2915 / 0,2872 / 0,2915 |
| 2 | Temporal | 0,0383 / 0,0376 / 0,0401 | 0,1005 / 0,1042 / 0,1045 |
| 2 | Aleatório | 0,0586 / 0,0571 / 0,0589 | 0,1344 / 0,1346 / 0,1367 |
| 2 | Espacial | 0,0604 / 0,0574 / 0,0594 | 0,1046 / 0,1017 / 0,1046 |
| 2 | Espaciotemporal | 0,0453 / 0,0414 / 0,0452 | 0,0738 / 0,0785 / 0,0746 |
| 3 | Temporal | 0,0684 / 0,0680 / 0,0681 | 0,0889 / 0,0857 / 0,0861 |
| 3 | Aleatório | 0,0614 / 0,0614 / 0,0614 | 0,1122 / 0,1114 / 0,1114 |
| 3 | Espacial | 0,0545 / 0,0545 / 0,0544 | 0,0839 / 0,0847 / 0,0834 |
| 3 | Espaciotemporal | 0,0624 / 0,0619 / 0,0623 | 0,1015 / 0,0951 / 0,0971 |

Não há uma estratégia vencedora em todos os cenários. A subamostragem tem
ganhos pequenos de AP na Tarefa 2 temporal e aleatória, mas não nos protocolos
espacial e espaciotemporal; na Tarefa 3 as diferenças são mínimas. A Tarefa 1
já tem prevalência próxima de 1:9, pelo que o limite 10:1 não removeu exemplos
em nenhuma dobra. Foram registadas 162 execuções (54 dobras × 3 estratégias)
em `results/e5_imbalance.jsonl`. A E5 testa a logística; não permite concluir
qual seria a melhor estratégia para o HistGradientBoosting.

### E9 — falsos positivos e falsos negativos

Os erros foram caracterizados no teste temporal fechado de 2021–2025, para as
três tarefas e ambos os modelos. O limiar e os parâmetros são os mesmos
selecionados na validação de 2018–2020; a execução confirmou que os resultados
reproduzem os registos principais. A tabela mostra contagens e a taxa de falsos
negativos (FN / positivos reais).

| Tarefa | Modelo | Falsos positivos | Falsos negativos | Taxa de FN | F1 |
|---|---|---:|---:|---:|---:|
| 1 — ocorrência | Logística | 22 415 | 20 830 | 67,6% | 0,3157 |
| 1 — ocorrência | HistGradientBoosting | 27 065 | 18 808 | 61,1% | 0,3435 |
| 2 — incêndio ≥10 ha | Logística | 2 097 | 1 394 | 87,3% | 0,1042 |
| 2 — incêndio ≥10 ha | HistGradientBoosting | 2 030 | 1 309 | 82,0% | 0,1471 |
| 3 — ocorrência ≥10 ha | Logística | 1 855 | 1 645 | 90,9% | 0,0857 |
| 3 — ocorrência ≥10 ha | HistGradientBoosting | 2 054 | 1 460 | 80,7% | 0,1657 |

A proporção de falsos negativos é maior nas tarefas de incêndios
significativos: ambos os modelos deixam passar a maioria dos positivos,
sobretudo na Tarefa 3. Na Tarefa 2, cerca de dois terços dos FN correspondem a
dias com máximo entre 10 e 50 ha; os falsos positivos dividem-se entre dias sem
incêndio e dias com incêndio abaixo de 10 ha. Na Tarefa 3, cerca de dois terços
dos FN são ocorrências de 10–50 ha, e aproximadamente três quartos dos falsos
positivos são incêndios com menos de 1 ha. Na Tarefa 1, o HistGradientBoosting
reduz FN face à logística, mas gera mais falsos alarmes.

As taxas variam entre anos, meses e distritos; por exemplo, a Tarefa 1 tem mais
FN em novembro/dezembro, enquanto os erros sazonais das Tarefas 2 e 3 seguem
padrões diferentes. O detalhe por ano, mês, distrito, concelho e, na Tarefa 3,
hora do alerta está em `results/e9_error_analysis.json`. É uma análise
descritiva do protocolo temporal principal; não se deve extrapolar a mesma
distribuição de erros aos protocolos aleatório, espacial ou espaciotemporal.
Para reproduzir as seis análises:

```powershell
python src\analyze_errors.py
```

### E10 — importância por permutação e dependência parcial

As explicações usam o teste temporal de 2021–2025 depois de os parâmetros e
limiares terem sido fixados na validação. A importância é a queda média de AP
após permutar cada feature (três repetições; amostra estratificada de até
100 000 linhas). A dependência parcial mostra as três features com maior queda
média, calculadas sobre até 20 000 observações do teste. As barras dos gráficos
indicam o desvio-padrão entre permutações, não um intervalo de confiança.

| Tarefa | Modelo | Três maiores quedas de AP por permutação |
|---|---|---|
| 1 | Logística | dias desde último incêndio (0,0700); incêndios 7d (0,0633); incêndios 1d (0,0291) |
| 1 | HistGradientBoosting | incêndios 30d (0,0473); dias desde último incêndio (0,0373); dia do ano (0,0196) |
| 2 | Logística | dia do ano (0,0198); dias desde último incêndio (0,0160); área extinta 30d (0,0157) |
| 2 | HistGradientBoosting | área extinta 30d (0,0601); dias desde último incêndio (0,0330); incêndios 1d (0,0231) |
| 3 | Logística | longitude (0,0247); dia do ano (0,0125); latitude (0,0014) |
| 3 | HistGradientBoosting | latitude (0,0513); longitude (0,0464); dia do ano (0,0254) |

O histórico recente domina as tarefas concelho-dia; na Tarefa 3, localização
e sazonalidade destacam-se. Estas importâncias não são causais e podem ser
redistribuídas por features correlacionadas. Uma queda negativa (por exemplo,
`feat_mes` em alguns modelos) significa que a AP não piorou ao permutar essa
feature; não é motivo suficiente para a remover nem prova de efeito nocivo.
Os resultados completos e os valores das curvas estão em
`results/e10_explainability.json`; os seis gráficos estão em `results/figures/`.
Para reproduzir:

```powershell
python src\explain_models.py
```

### Sensibilidade a possíveis duplicados (Tarefa 3)

Foram excluídos os 8 378 registos marcados pela regra “mesma freguesia e mesmo
minuto de alerta”; 133 eram positivos para `A ≥ 10 ha`. São suspeitas, não
duplicados confirmados. A AP média mudou pouco:

| Protocolo | Prevalência: completo → sem sinalizados | Logística: AP completo → sem sinalizados | HistGradientBoosting: AP completo → sem sinalizados |
|---|---:|---:|---:|
| Aleatório | 3,186% → 3,213% | 0,0613 → 0,0615 | 0,1072 → 0,1074 |
| Temporal | 4,455% → 4,458% | 0,0680 → 0,0682 | 0,1159 → 0,1153 |
| Espacial | 3,459% → 3,469% | 0,0546 → 0,0547 | 0,0727 → 0,0742 |
| Espaciotemporal | 4,770% → 4,773% | 0,0627 → 0,0626 | 0,0851 → 0,0879 |

O teste de sensibilidade acrescenta 54 registos ao `results/experiments.jsonl`.
Os folds espaciais e temporais mantêm os grupos territoriais/temporais; na
avaliação aleatória da Tarefa 3 os grupos concelho-dia são indivisíveis, pelo
que suspeitas da mesma freguesia e minuto não atravessam treino/validação/teste.

### Respostas provisórias às RQ e limitações observadas

A tabela resume os resultados temporais do HistGradientBoosting; a prevalência
é a AP do baseline constante no mesmo teste.

| RQ / tarefa | AP no teste temporal | Prevalência no teste | Leitura |
|---|---:|---:|---|
| RQ1 / Tarefa 1 | 0,3084 | 0,0607 | Há sinal preditivo acima do baseline neste período |
| RQ2 / Tarefa 2 (`Amin` = 10 ha) | 0,0701 | 0,0031 | AP acima do baseline, mas a classe positiva é muito rara |
| RQ3 / Tarefa 3 (`Amin` = 10 ha) | 0,1159 | 0,0446 | Discriminação acima do baseline, sem eliminar a elevada taxa de falsos negativos |

Para a RQ4, a AP do HistGradientBoosting nos protocolos aleatório, temporal,
espacial e espaciotemporal foi, respetivamente: Tarefa 1 — 0,5127, 0,3084,
0,4799 e 0,2803; Tarefa 2 — 0,0920, 0,0701, 0,0832 e 0,0660; Tarefa 3 —
0,1072, 0,1159, 0,0727 e 0,0851. Isto evidencia diferenças entre protocolos,
mas não permite atribuí-las apenas à generalização: os períodos e as
prevalências dos testes também diferem. A AP deve ser lida com a prevalência
de cada teste, não como uma comparação direta entre populações diferentes.

Limitações que os resultados e a documentação sustentam:

- **Erros nos positivos:** com o limiar escolhido por F1 na validação, a taxa
  de falsos negativos no teste temporal varia entre 61,1–67,6% na Tarefa 1,
  82,0–87,3% na Tarefa 2 e 80,7–90,9% na Tarefa 3. O limiar não representa
  necessariamente um compromisso operacional aceitável.
- **Generalização espacial:** os folds são definidos por distrito; distritos
  vizinhos podem continuar semelhantes. A sensibilidade por macro-regiões não
  foi executada, pelo que não se deve afirmar independência espacial completa.
- **Generalização temporal:** há um único corte principal (treino 2001–2017,
  validação 2018–2020, teste 2021–2025); outros cortes temporais não foram
  avaliados.
- **Negativos e qualidade do registo:** os dias sem registo são tratados como
  dias sem incêndio, mas essa equivalência não foi verificada por uma fonte
  independente. Existem também ocorrências com área zero e possíveis
  duplicados; estes últimos não são duplicados confirmados. A análise de
  sensibilidade à exclusão dos sinalizados alterou pouco a AP média.
- **CEMS:** a ablação é retrospetiva. O alinhamento com FWI do ICNF favorece a
  mesma data, mas não confirma a hora física nem quando o produto estaria
  disponível em operação; não apresentar o ganho como prova de previsão
  operacional.
- **Âmbito dos modelos e decisões:** a comparação usa poucos modelos; a E5
  testa estratégias de desbalanceamento apenas na logística. O limiar otimiza
  F1, não custos de erro, e não foi demonstrada calibração das probabilidades.
- **Explicabilidade:** permutação e dependência parcial descrevem o
  comportamento do modelo, não causalidade; variáveis correlacionadas podem
  repartir ou distorcer a importância.
- **Literatura:** a leitura integral de Saito e Rehmsmeier sustenta a escolha
  da AP para classes raras, mas o artigo estuda bioinformática, não incêndios.
  Vitolo e Jain foram também confirmados nos textos integrais. A revisão é
  focada nos artigos prioritários, não uma revisão sistemática exaustiva.

## Reprodutibilidade

- Seed global em `configs/config.yaml` (`seed: 42`), registada em cada experiência.
- Cada execução regista: versão do dataset, período
  de estudo, âmbito geográfico, tarefa, momento da previsão, `Amin`, conjunto
  de features, protocolo de treino/validação/teste, modelo, hiperparâmetros,
  seed e métricas numa linha de `results/experiments.jsonl`. Na verificação de
  2026-11-29, o ficheiro continha 690 registos. O total inclui tarefas,
  protocolos, limiares `Amin`, seeds e sensibilidades; não é apenas a contagem
  da avaliação principal.

  Os intervalos mensais de 95% para a AP estão em
  `results/uncertainty.jsonl`, com 108 registos de seed 42 e 1000 réplicas por
  dobra.

### Incerteza

Os intervalos bootstrap de 95% por mês estão em
`results/uncertainty.jsonl`. O bloco é o mês da observação do teste, evitando
que dias do mesmo mês sejam tratados como independentes. Execute e recalcule:

```powershell
python src/bootstrap_uncertainty.py --replicates 1000 --resume
python src/run_experiments.py --task 1 --protocol random --models logistic histgb --seed 43 --resume
python src/run_experiments.py --task 1 --protocol random --models logistic histgb --seed 44 --resume
```

Na comparação aleatória, a AP média variou menos de 0,001 entre as seeds 42,
43 e 44. A variação espacial continua substancial entre distritos; os
intervalos mensais por dobra estão no ficheiro de incerteza e não são
intervalos sobre a média de folds.

## Decisões metodológicas já tomadas

- Unidade territorial de referência: **concelho** (278 em Portugal continental).
- A hora de referência dos registos é `DataHoraAlerta`; as colunas `Ano`, `Mes`,
  `Dia` e `Hora` do ficheiro original não são usadas por terem 843
  inconsistências com ela.
- `Amin` principal: **10 ha**, com 5, 50 e 100 ha como análise de
  sensibilidade. Justificação na EDA da área ardida
  (`results/amin_candidates.md` e `results/figures/`).
- Os registos com área zero **são mantidos** e marcados (`flag_area_zero`); a
  sensibilidade é testada com o alvo `y_fire_no_zero`.
- As features de área do histórico usam a data de **extinção**, porque a área
  final só é conhecida quando o incêndio se extingue.
- Os índices FWI do ficheiro do ICNF ficam fora das features principais até se
  confirmar a hora de cálculo.
- Divisão temporal principal: treino 2001–2017, validação 2018–2020, teste
  2021–2025; avaliação espacial por folds de distrito. As limitações e
  sensibilidades ainda não executadas estão em `docs/experimental_methodology.md`.

## Licença e dados

Os dados pertencem às instituições referidas. O repositório contém código,
documentação e resultados selecionados; os dados brutos e os datasets
processados permanecem fora do Git.
