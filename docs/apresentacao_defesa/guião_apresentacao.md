# Guião da apresentação

## Introdução — 1 minuto

Começar: “Este projeto estudou a previsão de incêndios rurais em Portugal
continental em dois momentos distintos: antes do dia do incêndio e no momento
do alerta.”

Explicar que o trabalho procura responder simultaneamente à ocorrência,
significância e generalização temporal e espacial.

## Dados e construção — 2 minutos

Referir o ICNF/SGIF como fonte principal e a CAOP2025 como fonte territorial.
Mostrar que o estudo tem 497 477 ocorrências, 278 concelhos e 2 538 418
observações concelho × dia.

Explicar a diferença entre os dois momentos:

- Tarefas 1 e 2: não se sabe que haverá incêndio.
- Tarefa 3: o incêndio já existe e prevê-se a dimensão final.

Reforçar: a área final é usada apenas para construir o alvo.

## Features e leakage — 2 minutos

No Momento A são usadas apenas calendário e histórico até d−1. O histórico de
área usa a data de extinção, não a data de alerta.

No Momento B são usadas hora do alerta, mês, dia do ano, dia da semana e
localização. Colunas posteriores ao alerta foram excluídas.

Explicar que CEMS foi integrado mas não pertence ao conjunto principal:
temporalmente é retrospetivo e a disponibilidade operacional não está
confirmada.

## Metodologia — 2 minutos

Enumerar os modelos: prevalência, histórico recente, logística e
HistGradientBoosting. Justificar que não se testou o maior número possível de
algoritmos, mas poucos modelos suficientes para uma comparação interpretável.

Explicar que a AP é a métrica principal porque a Tarefa 2 é extremamente rara.
As outras métricas são complementares. O limiar é escolhido por F1 na
validação e aplicado ao teste sem alteração.

## Protocolos — 1,5 minutos

Apresentar os quatro protocolos. Destacar que o aleatório é uma referência,
não o resultado principal. O temporal usa 2001–2017 para treino, 2018–2020
para validação e 2021–2025 para teste. O espacial deixa distritos inteiros
fora do treino.

## Resultados principais — 3 minutos

Apresentar:

- Tarefa 1: AP 0,3084.
- Tarefa 2: AP 0,0701.
- Tarefa 3: AP 0,1159.

Ler sempre a prevalência ao lado da AP. Para `Amin=10 ha`, a Tarefa 2 tem
prevalência de 0,315% no teste temporal.

Responder:

- RQ1: há sinal preditivo acima do baseline.
- RQ2: há discriminação, mas poucos positivos e muitos falsos negativos.
- RQ3: há sinal no momento do alerta, mas não é suficiente para uma
  utilização operacional direta.

## RQ4 — 2 minutos

Apresentar os protocolos e explicar que o desempenho muda. Por exemplo, na
Tarefa 1 a AP HGB passa de 0,5127 no aleatório para 0,3084 no temporal,
0,4799 no espacial e 0,2803 no espaciotemporal.

Concluir que a divisão aleatória não mede o mesmo desempenho que uma divisão
temporal ou espacial. As prevalências e anos também diferem.

## Experiências complementares — 2 minutos

Explicar:

- CEMS aumenta AP em ablação retrospetiva.
- `Amin` maior torna os dados mais raros e dificulta a tarefa.
- E5 não identifica uma estratégia universal.
- E9 mostra que F1 deixa passar muitos positivos em T2 e T3.
- E10 identifica o histórico recente e a localização como features
  importantes, sem causalidade.

## Incerteza e limitações — 1,5 minutos

Apresentar intervalos bootstrap de T1–T3:

- T1: [0,2551; 0,3528].
- T2: [0,0425; 0,1019].
- T3: [0,1011; 0,1358].

Referir que são intervalos por dobra e não substituem variação entre distritos.

Limitações principais: ausência de registo não validada, um único corte
temporal, vizinhança espacial, CEMS retrospetivo e ausência de calibração.

## Conclusão — 1 minuto

Concluir com a resposta integrada às RQ:

- O projeto identifica sinal preditivo acima da prevalência nas três tarefas.
- A generalização é menor em cenários futuros e geograficamente separados.
- Os modelos não estão prontos para operação e o threshold escolhido por F1
  deve ser analisado com custos reais de falso positivo e falso negativo.
- O estudo é metodologicamente reprodutível e distingue claramente
  retrospetivo de operacional.
