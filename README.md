# Chuva e acidentes de trânsito em Florianópolis

Projeto de análise de dados que investiga uma pergunta: **meses mais chuvosos têm mais acidentes de trânsito em Florianópolis (SC)?**

O projeto passa pelas etapas de uma análise real (coleta, limpeza, integração, auditoria, estatística e visualização) e serve como exemplo prático para quem está começando na área.

## Principais resultados

Período analisado: janeiro de 2022 a dezembro de 2023 (24 meses).

- Há uma associação positiva e modesta entre precipitação mensal e número de acidentes, **sem significância estatística** ao nível de 5%.
- O mesmo ocorre ao considerar acidentes por 10 mil habitantes e por 10 mil veículos.
- Ao controlar a tendência temporal, a precipitação continua não significativa.
- A tendência de crescimento dos acidentes no período é significativa.

### Correlação com a precipitação mensal

| Indicador | Pearson (p) | Spearman (p) |
|---|---|---|
| Quantidade de acidentes | 0,3603 (0,0837) | 0,3513 (0,0923) |
| Acidentes por 10 mil habitantes | 0,3160 (0,1325) | 0,3565 (0,0873) |
| Acidentes por 10 mil veículos | 0,3224 (0,1244) | 0,3591 (0,0848) |

### Regressão linear múltipla

Variável dependente: quantidade mensal de acidentes. Erros padrão robustos (HAC, 3 defasagens).

| Variável | Coeficiente | p-valor |
|---|---|---|
| Precipitação mensal (mm) | 0,2473 | 0,214 |
| Índice temporal (mês) | 10,9111 | 0,001 |

R² = 0,388, R² ajustado = 0,330, Durbin-Watson = 1,339.

### Limitações

- A amostra é pequena (24 observações).
- Pode haver autocorrelação residual e fatores de confusão não incluídos no modelo.
- População e frota registrada não medem a exposição real ao trânsito.
- Correlação não implica causalidade.

## Fontes dos dados

| Fonte | Conteúdo | Arquivos usados |
|---|---|---|
| RENAEST (Registro Nacional de Acidentes e Estatísticas de Trânsito) | Acidentes, população e frota | `Acidentes_DadosAbertos_20250512.csv`, `Localidade_DadosAbertos_20250512.csv` |
| INMET, estação A806 (Florianópolis) | Precipitação horária | Arquivos anuais de 2021 a 2024 |

Os dados brutos não são versionados.

## Estrutura

```
├── dashboard/     # Base analítica pronta e relatório do Power BI
├── docs/images/   # Imagens do relatório
├── src/           # Scripts em Python
└── requirements.txt
```

## Como executar

Execute todos os comandos a partir da raiz do projeto.

### 1. Preparar o ambiente

```bash
git clone https://github.com/medeiros-felipe/analise-de-dados.git
cd analise-de-dados
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install pandas scipy statsmodels matplotlib
```

### 2. Opção rápida: usar a base pronta

```bash
mkdir -p data/processed        # PowerShell: mkdir data/processed
cp dashboard/base_analitica_florianopolis.csv data/processed/
```

Depois, siga direto para o passo 4.

### 3. Opção completa: reconstruir a base

Baixe os arquivos das fontes acima e coloque-os em `data/raw/renaest/` e `data/raw/inmet/`. Em seguida:

```bash
python src/filtrar_acidentes_florianopolis.py
python src/criar_base_mensal.py
python src/processar_inmet.py
python src/criar_base_analitica.py
```

### 4. Rodar as análises

```bash
python src/resumo_exploratorio.py
python src/calcular_correlacao.py
python src/correlacao_indicadores.py
python src/analisar_tendencia.py
python src/regressao_chuva_tempo.py
python src/grafico_chuva_acidentes.py
python src/grafico_evolucao_mensal.py
```

Os gráficos são salvos em `data/processed/`.

### Scripts de apoio

`inspecionar_renaest.py`, `filtrar_florianopolis.py`, `validar_periodo_acidentes.py`, `auditar_cobertura.py` e `auditar_metricas.py` servem para explorar e validar os dados.

`testar_conexao.py` testa a conexão com um banco PostgreSQL. Ele não faz parte da análise e requer `pip install sqlalchemy "psycopg[binary]" python-dotenv`, um arquivo `.env` (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`) e uma tabela `teste_conexao`.

## Tecnologias

Python, pandas, SciPy, statsmodels, Matplotlib e Power BI.
