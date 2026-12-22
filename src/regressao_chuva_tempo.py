import pandas as pd
import statsmodels.api as sm

# Carregar a base
base = pd.read_csv(
    "data/processed/base_analitica_florianopolis.csv"
)

# Criar índice temporal
base["indice_tempo"] = range(1, len(base) + 1)

# Definir variável dependente
y = base["quantidade_acidentes"]

# Definir variáveis independentes
X = base[
    [
        "precipitacao_total_mm",
        "indice_tempo"
    ]
]

# Adicionar intercepto
X = sm.add_constant(X)

# Ajustar regressão
modelo = sm.OLS(y, X).fit(
    cov_type="HAC",
    cov_kwds={"maxlags": 3}
)

# Exibir resultados
print("\nRESULTADO DA REGRESSÃO")
print(modelo.summary())