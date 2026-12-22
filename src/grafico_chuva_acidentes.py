import pandas as pd
import matplotlib.pyplot as plt

# Carregar a base
base = pd.read_csv(
    "data/processed/base_analitica_florianopolis.csv"
)

# Criar gráfico de dispersão
plt.figure(figsize=(10, 6))

plt.scatter(
    base["precipitacao_total_mm"],
    base["quantidade_acidentes"],
    alpha=0.7
)

# Adicionar títulos e rótulos
plt.title(
    "Relação entre precipitação e acidentes em Florianópolis (2022-2023)"
)

plt.xlabel("Precipitação mensal (mm)")
plt.ylabel("Quantidade mensal de acidentes")

plt.grid(True, alpha=0.3)

plt.tight_layout()

# Salvar gráfico
plt.savefig(
    "data/processed/grafico_chuva_acidentes.png",
    dpi=300
)

plt.show()