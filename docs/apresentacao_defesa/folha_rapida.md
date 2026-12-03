# Folha rápida para a defesa

## Projeto em uma frase

O projeto avalia três tarefas de classificação de incêndios rurais em Portugal
continental e compara generalização aleatória, temporal, espacial e
espaciotemporal.

## Dados

- ICNF/SGIF: 497 477 ocorrências após limpeza.
- Portugal continental: 278 concelhos e 18 distritos.
- Concelho × dia: 2 538 418 observações.
- Divisão temporal: treino 2001–2017; validação 2018–2020; teste 2021–2025.
- `Amin` principal: 10 ha.
- CEMS agregado de 2000–2025, usado apenas como ablação retrospetiva.

## Tarefas

| Tarefa | Momento | Unidade | Positivos | Prevalência |
|---|---|---|---:|---:|
| 1 | 23:59 de d−1 | concelho × dia | 281 580 | 11,09% |
| 2 | 23:59 de d−1 | concelho × dia | 13 942 | 0,549% |
| 3 | `DataHoraAlerta` | ocorrência | 15 851 | 3,19% |

## Principais resultados temporais

HistGradientBoosting no teste 2021–2025:

| Tarefa | AP | Prevalência | Limite |
|---|---:|---:|---|
| 1 | 0,3084 | 0,0607 | Falsos negativos: 61,1% |
| 2 | 0,0701 | 0,0031 | Falsos negativos: 82,0% |
| 3 | 0,1159 | 0,0446 | Falsos negativos: 80,7% |

## RQ4

AP média do HistGradientBoosting sem CEMS:

| Tarefa | Aleatório | Temporal | Espacial | Espaciotemporal |
|---|---:|---:|---:|---:|
| 1 | 0,5127 | 0,3084 | 0,4799 | 0,2803 |
| 2 | 0,0920 | 0,0701 | 0,0832 | 0,0660 |
| 3 | 0,1072 | 0,1159 | 0,0727 | 0,0851 |

## Outras decisões

- Métrica principal: Average Precision.
- O limiar é escolhido na validação por F1 e aplicado ao teste sem alteração.
- AP é interpretada junto da prevalência.
- E5: nenhuma estratégia de desbalanceamento vence em todos os cenários.
- CEMS: ganhos retrospetivos, sem demonstrar disponibilidade operacional.
- Possíveis duplicados: 8 378 sinalizados; não tratados como duplicados
  confirmados.

## Três limitações para não esquecer

1. Dias sem registo são assumidos como dias sem incêndio, sem validação externa.
2. Os folds espaciais por distrito não garantem independência entre distritos
   vizinhos.
3. Não há calibração formal nem um teste operacional em tempo real.
