import pandas as pd
from scipy.stats import pearsonr, spearmanr

# Carregar a base
base = pd.read_csv(
    "data/processed/base_analitica_florianopolis.csv"
)

# Selecionar as variáveis
chuva = base["precipitacao_total_mm"]
acidentes = base["quantidade_acidentes"]

# Calcular correlação de Pearson
pearson, p_pearson = pearsonr(chuva, acidentes)

# Calcular correlação de Spearman
spearman, p_spearman = spearmanr(chuva, acidentes)

# Exibir resultados
print("\nCORRELAÇÃO ENTRE CHUVA E ACIDENTES")

print(f"\nPearson: {pearson:.4f}")
print(f"Valor-p de Pearson: {p_pearson:.4f}")

print(f"\nSpearman: {spearman:.4f}")
print(f"Valor-p de Spearman: {p_spearman:.4f}")