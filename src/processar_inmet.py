
import pandas as pd
from pathlib import Path

print("Iniciando processamento dos dados do INMET...")

pasta = Path("data/raw/inmet")

arquivos = [
    pasta / "INMET_S_SC_A806_FLORIANOPOLIS_01-01-2021_A_31-12-2021.CSV",
    pasta / "INMET_S_SC_A806_FLORIANOPOLIS_01-01-2022_A_31-12-2022.CSV",
    pasta / "INMET_S_SC_A806_FLORIANOPOLIS_01-01-2023_A_31-12-2023.CSV",
    pasta / "INMET_S_SC_A806_FLORIANOPOLIS_01-01-2024_A_31-12-2024.CSV"
]

colunas = [
    "Data",
    "Hora UTC",
    "PRECIPITAÇÃO TOTAL, HORÁRIO (mm)"
]

dados = []

for arquivo in arquivos:

    print(f"\nLendo: {arquivo.name}")

    df = pd.read_csv(
        arquivo,
        sep=";",
        skiprows=8,
        usecols=colunas,
        encoding="latin1",
        dtype=str
    )

    # Limpar e converter a precipitação
    precipitacao = (
        df["PRECIPITAÇÃO TOTAL, HORÁRIO (mm)"]
        .str.strip()
        .replace(["", "9999", "9999,0"], pd.NA)
        .str.replace(",", ".", regex=False)
    )

    df["precipitacao_mm"] = pd.to_numeric(
        precipitacao,
        errors="coerce"
    )

    # Converter data e hora para UTC
    hora = (
        df["Hora UTC"]
        .str.replace(" UTC", "", regex=False)
        .str.strip()
        .str.zfill(4)
    )

    data_hora = pd.to_datetime(
        df["Data"].str.strip() + " " + hora,
        format="%Y/%m/%d %H%M",
        errors="coerce",
        utc=True
    )

    # Converter UTC para horário de Florianópolis
    df["data_hora_local"] = data_hora.dt.tz_convert(
        "America/Sao_Paulo"
    )

    df = df[[
        "data_hora_local",
        "precipitacao_mm"
    ]].copy()

    dados.append(df)

# Unir os quatro arquivos
inmet = pd.concat(dados, ignore_index=True)

inmet = inmet.dropna(subset=["data_hora_local"])
inmet = inmet.sort_values("data_hora_local")

print("\nHorários duplicados:", inmet["data_hora_local"].duplicated().sum())

# Filtrar 2022 e 2023 no horário local
inicio = pd.Timestamp("2022-01-01", tz="America/Sao_Paulo")
fim = pd.Timestamp("2024-01-01", tz="America/Sao_Paulo")

inmet = inmet[
    (inmet["data_hora_local"] >= inicio)
    & (inmet["data_hora_local"] < fim)
].copy()

# Criar calendário horário esperado
calendario = pd.date_range(
    start=inicio,
    end=fim,
    freq="h",
    inclusive="left"
)

inmet = (
    inmet.set_index("data_hora_local")
    .reindex(calendario)
)

inmet.index.name = "data_hora_local"

print("\nTotal de horas esperadas:", len(inmet))
print("Horas sem precipitação informada:", inmet["precipitacao_mm"].isna().sum())

# Criar coluna de mês
inmet["ano_mes"] = inmet.index.strftime("%Y-%m")

# Agregar por dia
diario = (
    inmet.groupby(inmet.index.date)
    .agg(
        precipitacao_diaria_mm=(
            "precipitacao_mm",
            lambda valores: valores.sum(min_count=1)
        )
    )
    .reset_index(names="data")
)

diario["ano_mes"] = pd.to_datetime(
    diario["data"]
).dt.strftime("%Y-%m")

# Agregar por mês
mensal = (
    inmet.groupby("ano_mes")
    .agg(
        precipitacao_total_mm=(
            "precipitacao_mm",
            lambda valores: valores.sum(min_count=1)
        ),
        horas_validas=("precipitacao_mm", "count"),
        horas_sem_dados=("precipitacao_mm", lambda valores: valores.isna().sum())
    )
    .reset_index()
)

dias_chuva = (
    diario.groupby("ano_mes")
    .agg(
        dias_com_chuva=(
            "precipitacao_diaria_mm",
            lambda valores: (valores > 0).sum()
        ),
        dias_com_dados=("precipitacao_diaria_mm", "count")
    )
    .reset_index()
)

mensal = mensal.merge(
    dias_chuva,
    on="ano_mes",
    how="left"
)

# Calcular cobertura usando as horas reais de cada mês
horas_esperadas = (
    inmet.groupby("ano_mes")
    .size()
    .rename("horas_esperadas")
    .reset_index()
)

mensal = mensal.merge(
    horas_esperadas,
    on="ano_mes",
    how="left"
)

mensal["percentual_cobertura"] = (
    mensal["horas_validas"]
    / mensal["horas_esperadas"]
    * 100
)

# Salvar resultado
destino = Path(
    "data/processed/precipitacao_mensal_florianopolis.csv"
)

mensal.to_csv(
    destino,
    index=False,
    encoding="utf-8-sig"
)

print("\nPROCESSAMENTO FINALIZADO!")
print("\nBase mensal de precipitação:")
print(mensal.to_string(index=False))
print("\nArquivo salvo em:", destino)
