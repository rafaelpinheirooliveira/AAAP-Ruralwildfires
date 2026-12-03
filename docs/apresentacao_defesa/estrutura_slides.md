# Estrutura recomendada dos slides

Duração sugerida: 15–20 minutos, mais 5–10 minutos de questões.

## 1. Título e objetivo

- Título: *Previsão de risco de incêndios rurais em Portugal e generalização
  espaciotemporal*
- Mostrar o período 2001–2025 e as três tarefas.

Mensagem: o objetivo não é apenas aumentar a AP, mas verificar em que
condições os modelos generalizam.

## 2. Motivação e RQs

- Diferença entre previsão antes da ignição e classificação após o alerta.
- Enunciar RQ1–RQ4.
- Explicar que RQ4 é transversal às três tarefas.

## 3. Dados

- ICNF/SGIF, CAOP2025 e CEMS.
- 497 477 ocorrências, 278 concelhos, 18 distritos.
- Terceiro dataset: concelho × dia.
- Distinguir dados brutos, dados limpos e dados processados.

## 4. Construção dos alvos

- Tarefa 1: pelo menos um incêndio no dia.
- Tarefa 2: pelo menos um incêndio com `A >= Amin`.
- Tarefa 3: ocorrência já conhecida; estimar a área final.
- `Amin = 10 ha` e os limiares de sensibilidade.
- Finalizar com a observação de que a área final nunca é feature.

## 5. Features e prevenção de leakage

- Momento A: calendário e histórico até d−1.
- Momento B: calendário, hora e localização no alerta.
- Área histórica por data de extinção.
- FWI posterior e colunas posteriores ao alerta excluídas.
- CEMS usado apenas em ablação retrospetiva.

## 6. Metodologia experimental

- Baseline, baseline de histórico, logística e HistGradientBoosting.
- AP como métrica principal.
- ROC-AUC, precisão, recall, F1 e matriz de confusão como métricas
  complementares.
- Treino, validação e teste fechados.
- Seed e limiar F1 definidos na validação.

## 7. Protocolos de validação

- Aleatório.
- Temporal.
- Espacial por distrito.
- Espaciotemporal.
- Justificar a divisão por distrito e explicar a dependência entre regiões
  vizinhas.

## 8. Resultados principais

- Mostrar uma tabela com AP temporal para HGB nas três tarefas.
- Comparar com prevalência e mostrar que a AP não deve ser interpretada sem
  baseline.
- Responder brevemente às RQ1–RQ3.

## 9. RQ4 e generalização

- Mostrar uma tabela ou gráfico aleatório, temporal, espacial,
  espaciotemporal.
- Destacar que o aleatório não é o resultado principal.
- Explicar a diferença entre desempenho e generalização.
- Indicar que prevalências diferentes dificultam a comparação direta.

## 10. Sensibilidades e análises complementares

Um slide com cinco pontos:

- E3: CEMS melhora AP retrospetivamente.
- E4: maior `Amin` aumenta a raridade e reduz AP.
- E5: desbalanceamento sem vencedor universal.
- E9: taxa de FN elevada nas tarefas de incêndios significativos.
- E10: histórico domina concelho-dia; localização domina a Tarefa 3.

## 11. Incerteza e possíveis duplicados

- Intervalos mensais bootstrap para o teste temporal.
- Variação entre seeds aleatórias inferior a 0,001.
- Possíveis duplicados e sensibilidade pela sua exclusão.
- Não afirmar que os registos sinalizados são duplicados confirmados.

## 12. Limitações

- Ausência de registo pode não significar ausência real.
- Um único corte temporal principal.
- Independência espacial incompleta.
- CEMS retrospetivo.
- Limiar escolhido por F1 pode não refletir custos operacionais.
- Sem calibração formal.

## 13. Conclusões e resposta às RQs

- Existe sinal preditivo acima da prevalência.
- O histórico melhora as tarefas antes do dia.
- O modelo não elimina falsos negativos importantes.
- CEMS produz ganho condicionado à sua natureza retrospetiva.
- O desempenho varia entre protocolos e não demonstra prontidão operacional.

## 14. Próximo passo ou encerramento

Para defesa final, terminar com uma frase curta:

> “O trabalho apresenta uma avaliação reprodutível e metodologicamente
> exigente; a principal conclusão é que o desempenho não pode ser separado da
> prevalência, do protocolo de divisão e da disponibilidade das features.”
