import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Carregar variáveis do arquivo .env
load_dotenv()

# Configurar conexão
url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME")
)

# Criar conexão
engine = create_engine(url)

try:
    with engine.connect() as conexao:

        print("Conexão com PostgreSQL realizada!")

        resultado = conexao.execute(
            text("SELECT * FROM teste_conexao")
        )

        df = pd.DataFrame(
            resultado.fetchall(),
            columns=resultado.keys()
        )

        print("\nDados encontrados no banco:")
        print(df)

except Exception as erro:
    print("Erro na conexão:")
    print(erro)

finally:
    engine.dispose()