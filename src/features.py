
# src/features.py

import numpy as np
import pandas as pd


def criar_features(df):
    """
    Cria a variável cashback_por_pedido.

    A função preserva os dados originais
    e trata divisões por zero.
    """

    dados = df.copy()

    cashback = pd.to_numeric(
        dados["CashbackAmount"],
        errors="coerce"
    )

    pedidos = pd.to_numeric(
        dados["OrderCount"],
        errors="coerce"
    )

    # Evitar divisão por zero
    pedidos_validos = pedidos.replace(0, np.nan)

    dados["cashback_por_pedido"] = (
        cashback / pedidos_validos
    )

    # Valores ausentes serão tratados no pipeline
    dados["cashback_por_pedido"] = (
        dados["cashback_por_pedido"]
        .replace([np.inf, -np.inf], np.nan)
    )

    return dados
