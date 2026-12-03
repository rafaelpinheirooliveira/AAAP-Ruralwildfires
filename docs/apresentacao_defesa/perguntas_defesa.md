# Perguntas possíveis na defesa

## Dados e targets

### Por que 278 concelhos?

A CAOP2025 contém 278 códigos municipais distintos no continente e confirma os
278 códigos presentes no ICNF. A unidade foi escolhida para ligar ocorrências,
territórios e CEMS.

### Por que usar concelho × dia?

É a unidade necessária para prever se haverá ocorrência no território no dia
seguinte. Permite conservar dias negativos e separar as Tarefas 1 e 2.

### Por que `Amin = 10 ha`?

É um dos limiares das classes de área do ICNF e foi escolhido por EDA, com
sensibilidade a 5, 50 e 100 ha. Produz uma classe significativa mas ainda com
positivos suficientes.

### Qual é a diferença entre Tarefa 2 e Tarefa 3?

Na Tarefa 2 ainda não se sabe se haverá incêndio. Na Tarefa 3 o incêndio já
está registado e pretende-se estimar se ultrapassará o limiar.

### Como são tratados dias sem registo?

São usados como negativos sob a hipótese de ausência de incêndio. Não existe
uma fonte independente que confirme esta equivalência.

### Por que manter áreas zero?

Os 15 164 registos existem no sistema e foram mantidos no alvo principal. Há
uma variante sem área zero para sensibilidade, mas a área zero não é usada como
feature.

## Prediction time e leakage

### Como garantiu que não há leakage?

O código separa alvo e features, usa histórico até d−1, exclui área final,
extinção, causa e informação posterior ao alerta. Limites e janelas são
deslocados. O teste não participa na seleção do modelo ou threshold.

### Por que a área histórica usa a data de extinção?

Um incêndio pode ter começado antes de d−1 e ainda não estar extinto às 23:59.
A área final não estaria disponível. Por isso a contagem usa o alerta e a área
extinta usa a data de extinção.

### Por que não usar FWI do ICNF?

A hora de cálculo é desconhecida e a coluna pode representar outra definição ou
método. Misturá-la diretamente poderia introduzir dependências temporais.

### Por que não dizer que CEMS estava disponível em operação?

CEMS é uma reanálise histórica. O `valid_time` observado não prova a hora física
do índice nem a disponibilidade às 23:59 de d−1.

## Modelos e métricas

### Por que poucos modelos?

O enunciado pede uma comparação pequena e justificada. Foram usados dois
baselines, logística e um modelo não linear de árvores.

### Por que não usar accuracy?

Em classes raras a accuracy pode ser elevada prevendo quase sempre zero. AP,
precisão, recall e F1 mostram melhor o desempenho sobre os positivos.

### Por que AP em vez de ROC-AUC?

A AP evita esconder o efeito da classe negativa dominante e deve ser apresentada
junto da prevalência. A ROC-AUC continua como métrica complementar.

### Como escolheu o threshold?

Maximiza F1 na validação e é aplicado ao teste sem alteração. O baseline
constante usa 0,5.

### Os scores são probabilidades?

Não foram demonstradas probabilidades calibradas. Os scores não devem ser
interpretados como probabilidades operacionais.

## Generalização

### Qual protocolo é o mais exigente?

Espaciotemporal combina treino em distritos antigos com teste em distritos
futuros não observados. O temporal mede futuro; o espacial mede região nova;
o aleatório é uma referência otimista.

### Por que distritos?

O estudo tem 18 distritos. Usá-los permite excluir regiões inteiras em vez de
concelhos isolados.

### Distritos vizinhos são independentes?

Não necessariamente. Distritos vizinhos podem partilhar clima e padrões
geográficos. Por isso o teste espacial não demonstra independência geográfica
completa.

### Por que o espaciotemporal pode ter AP menor?

Porque força extrapolação no tempo e no espaço. A prevalência e a composição
do teste também são diferentes.

## Incerteza e desbalanceamento

### Como foi medida a incerteza?

Com bootstrap em blocos mensais no teste, usando 1 000 réplicas. O bloco mensal
preserva a dependência temporal dentro do mês.

### O que representa o intervalo bootstrap?

Representa a incerteza amostral dentro de uma dobra. Não representa a
incerteza da média entre distritos.

### Que estratégia de desbalanceamento venceu?

Nenhuma em todos os cenários. A E5 testou logística: nenhum peso ou
subamostragem melhora consistentemente todas as tarefas e protocolos.

### Por que não aplicar SMOTE?

Os dados incluem calendário e geografia. Interpolar exemplos sintéticos nessas
variáveis teria pouco significado físico. Subamostragem foi suficiente para
a sensibilidade pedida.

## CEMS e explicabilidade

### CEMS melhora a previsão?

Na ablação retrospetiva há ganho em AP em todas as combinações reportadas.
Mas o ganho não prova operação em tempo real.

### Importância por permutação é causal?

Não. Mede a queda de AP ao destruir uma feature. Variáveis correlacionadas
podem repartir importância entre si.

### Dependência parcial é causal?

Não. Mostra a associação média aprendida pelo modelo em dados observados.

### O que é mais importante?

Nas tarefas concelho-dia, o histórico recente. Na Tarefa 3, latitude,
longitude e dia do ano.

## Erros e limitações

### Qual é o maior problema dos resultados?

A taxa de falsos negativos é elevada nas Tarefas 2 e 3. A AP acima da
prevalência não significa cobertura adequada dos incêndios significativos.

### Qual threshold seria adequado?

Depende dos custos operacionais. F1 foi usado como decisão padrão, mas não
representa necessariamente a melhor política.

### O que distingue falso positivo de falso negativo?

Falso positivo alerta um evento que não atingiu o alvo; falso negativo deixa
de detectar um positivo real. Os custos podem ser muito diferentes.

### Quais seriam os próximos passos justificados?

Múltiplos cortes temporais, macro-regiões, calibração probabilística, análise
de custos, previsão CEMS operacionalmente disponível e validação dos negativos
por fonte independente.
