import pandas as pd
import matplotlib.pyplot as plt

# Carregar a base analítica
base = pd.read_csv(
    "data/processed/base_analitica_florianopolis.csv"
)

# Converter ano_mes para formato de data
base["data"] = pd.to_datetime(
    base["ano_mes"],
    format="%Y-%m"
)

# Ordenar cronologicamente
base = base.sort_values("data")

# Criar figura com dois gráficos
fig, (ax1, ax2) = plt.subplots(
    2,
    1,
    figsize=(14, 9),
    sharex=True
)

# Gráfico de acidentes
ax1.plot(
    base["data"],
    base["quantidade_acidentes"],
    marker="o"
)

ax1.set_title("Evolução mensal de acidentes em Florianópolis")
ax1.set_ylabel("Quantidade de acidentes")
ax1.grid(True, alpha=0.3)

# Gráfico de precipitação
ax2.plot(
    base["data"],
    base["precipitacao_total_mm"],
    marker="o"
)

ax2.set_title("Evolução mensal da precipitação em Florianópolis")
ax2.set_ylabel("Precipitação (mm)")
ax2.set_xlabel("Mês")
ax2.grid(True, alpha=0.3)

# Ajustar apresentação
plt.xticks(rotation=45)
plt.tight_layout()

# Salvar imagem
plt.savefig(
    "data/processed/grafico_evolucao_mensal.png",
    dpi=300
)

plt.show()