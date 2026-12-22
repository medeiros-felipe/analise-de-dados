# analise-de-dados

### Resultado preliminar — Correlação entre precipitação e acidentes

Na análise exploratória dos 24 meses de dados de Florianópolis, referentes ao período de janeiro de 2022 a dezembro de 2023, foi identificada uma associação positiva entre a precipitação mensal e a quantidade mensal de acidentes.

- Correlação de Pearson: 0,3603 (p = 0,0837).
- Correlação de Spearman: 0,3513 (p = 0,0923).

Embora os dois métodos indiquem uma associação positiva de intensidade modesta, os resultados não apresentam significância estatística ao nível de 5%.

Portanto, não é possível afirmar que o aumento da precipitação esteja associado de maneira estatisticamente significativa ao aumento dos acidentes neste período. Os resultados são exploratórios e devem ser interpretados considerando o tamanho reduzido da amostra e possíveis fatores de confusão.

### Análise de correlação com indicadores relativos

Foi realizada uma análise complementar para investigar se a associação entre precipitação e acidentes se mantinha após considerar o tamanho da população e da frota de Florianópolis.

Os resultados apresentaram correlações positivas:

- Acidentes por 10 mil habitantes: Pearson = 0,3160; Spearman = 0,3565.
- Acidentes por 10 mil veículos: Pearson = 0,3224; Spearman = 0,3591.

Todos os valores-p permaneceram acima de 0,05.

A associação positiva observada na quantidade absoluta de acidentes também aparece nos indicadores relativos. Entretanto, não há evidência estatística suficiente para afirmar uma associação significativa entre precipitação e acidentes no período analisado.

Ressalta-se que os indicadores relativos utilizam população e frota registrada como denominadores, não representando diretamente a exposição efetiva ao trânsito.

### Regressão linear múltipla — Precipitação e tendência temporal

Foi ajustado um modelo de regressão linear múltipla utilizando a quantidade mensal de acidentes como variável dependente e a precipitação mensal e o índice temporal como variáveis independentes.

**Resultados:**
- R²: 0,388.
- R² ajustado: 0,330.
- Coeficiente da precipitação: 0,2473 (p = 0,214).
- Coeficiente do índice temporal: 10,9111 (p = 0,001).
- Durbin-Watson: 1,339.

A precipitação não apresentou associação estatisticamente significativa com a quantidade de acidentes após a inclusão da tendência temporal no modelo.

Por outro lado, o índice temporal apresentou coeficiente positivo e estatisticamente significativo, indicando tendência crescente na quantidade mensal de acidentes durante o período analisado.

Os resultados são exploratórios, considerando a amostra de apenas 24 meses, a possibilidade de autocorrelação residual e a ausência de outras variáveis explicativas relevantes.
