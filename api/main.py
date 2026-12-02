
# api/main.py

from pathlib import Path
import sys
import json
import joblib
import pandas as pd

from pydantic import create_model
from fastapi import HTTPException
from fastapi import FastAPI

# Identificar a pasta principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Permitir importar a engenharia de atributos
sys.path.insert(0, str(BASE_DIR))

# Importante para carregar o pipeline salvo
from src.features import criar_features

# Caminhos dos arquivos
CAMINHO_MODELO = BASE_DIR / "models" / "modelo_churn.joblib"
CAMINHO_CONFIG = BASE_DIR / "models" / "config_modelo.json"

# Carregar o modelo treinado
modelo = joblib.load(CAMINHO_MODELO)

# Carregar as configurações
with open(CAMINHO_CONFIG, "r", encoding="utf-8") as arquivo:
    config = json.load(arquivo)

THRESHOLD = config["threshold"]


# Tipos das variáveis de entrada

campos_categoricos = {
    "PreferredLoginDevice",
    "PreferredPaymentMode",
    "Gender",
    "PreferedOrderCat",
    "MaritalStatus"
}

campos_inteiros = {
    "CityTier",
    "NumberOfDeviceRegistered",
    "SatisfactionScore",
    "NumberOfAddress",
    "Complain"
}

# Criar esquema a partir da configuração salva
campos_modelo = {}

for coluna in config["variaveis_entrada"]:

    if coluna in campos_categoricos:
        tipo = str

    elif coluna in campos_inteiros:
        tipo = int

    else:
        tipo = float | None

    campos_modelo[coluna] = (tipo, ...)

ClienteEntrada = create_model(
    "ClienteEntrada",
    **campos_modelo
)


# Inicializar a API
app = FastAPI(
    title="E-commerce Churn API",
    description="API para previsão de abandono de clientes",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "mensagem": "API de Churn funcionando!",
        "status": "online"
    }


@app.get("/health")
def verificar_status():
    return {
        "status": "ok",
        "modelo": config["modelo"],
        "threshold": THRESHOLD,
        "modelo_carregado": True
    }


# ENDPOINT DE PREVISÃO DE CHURN

@app.post("/predict")
def prever_churn(cliente: ClienteEntrada):

    try:
        # Converter dados recebidos para DataFrame
        dados = pd.DataFrame([
            cliente.model_dump()
        ])

        # Garantir ordem das colunas
        dados = dados[
            config["variaveis_entrada"]
        ]

        # Calcular probabilidade de churn
        probabilidade = float(
            modelo.predict_proba(dados)[0, 1]
        )

        # Aplicar threshold financeiro
        previsao = int(
            probabilidade >= THRESHOLD
        )

        return {
            "probabilidade_churn": round(
                probabilidade, 4
            ),
            "probabilidade_percentual": round(
                probabilidade * 100, 2
            ),
            "previsao_churn": previsao,
            "classificacao": (
                "Alto risco de abandono"
                if previsao == 1
                else "Menor risco de abandono"
            ),
            "threshold_utilizado": THRESHOLD
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erro interno ao realizar a previsão."
        )
