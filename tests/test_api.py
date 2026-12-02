
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_health():
    resposta = client.get("/health")

    assert resposta.status_code == 200

    dados = resposta.json()

    assert dados["status"] == "ok"
    assert dados["modelo_carregado"] is True
    assert dados["threshold"] == 0.35


# TESTE DE VALIDAÇÃO DOS DADOS

def test_predict_sem_dados():
    resposta = client.post(
        "/predict",
        json={}
    )

    assert resposta.status_code == 422


# TESTE DE PREVISÃO COM CLIENTE REAL

import pandas as pd
from pathlib import Path

def test_predict_cliente_real():

    caminho = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "ecommerce_churn.csv"
    )

    # Carregar um cliente da base
    df = pd.read_csv(caminho)
    cliente = df.iloc[[0]]

    # Selecionar somente as variáveis de entrada
    from api.main import config, modelo, THRESHOLD

    cliente = cliente[
        config["variaveis_entrada"]
    ]

    # Preparar JSON
    import json

    dados = json.loads(
        cliente.to_json(orient="records")
    )[0]

    # Enviar para API
    resposta = client.post(
        "/predict",
        json=dados
    )

    assert resposta.status_code == 200

    resultado = resposta.json()

    # Conferir se a probabilidade é válida
    assert 0 <= resultado["probabilidade_churn"] <= 1

    # Comparar com o modelo original
    probabilidade_esperada = float(
        modelo.predict_proba(cliente)[0, 1]
    )

    assert resultado["probabilidade_churn"] == round(
        probabilidade_esperada, 4
    )

    assert resultado["previsao_churn"] == int(
        probabilidade_esperada >= THRESHOLD
    )
