
import pandas as pd
import streamlit as st
import joblib
import json
import plotly.graph_objects as go
from pathlib import Path


# ==================================================
# CONFIGURAÇÃO DA PÁGINA
# ==================================================

st.set_page_config(
    page_title="Churn Analytics",
    page_icon="📊",
    layout="wide"
)


# ==================================================
# CAMINHOS DOS ARQUIVOS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

CAMINHO_MODELO = BASE_DIR / "models" / "modelo_churn.joblib"
CAMINHO_CONFIG = BASE_DIR / "models" / "config_modelo.json"


# ==================================================
# CARREGAMENTO DO MODELO
# ==================================================

@st.cache_resource
def carregar_modelo():
    return joblib.load(CAMINHO_MODELO)


modelo = carregar_modelo()


# Carregar configurações do modelo
with open(CAMINHO_CONFIG, "r", encoding="utf-8") as arquivo:
    config = json.load(arquivo)

THRESHOLD = config["threshold"]


# ==================================================
# CABEÇALHO DO DASHBOARD
# ==================================================

st.title("📊 Churn Analytics")

st.subheader("Previsão de abandono de clientes")

st.write(
    "Aplicação de Machine Learning para identificar "
    "clientes com maior probabilidade de abandono "
    "em um e-commerce."
)

st.divider()


# ==================================================
# INDICADORES DO DASHBOARD
# ==================================================

st.markdown("### Visão geral do projeto")

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    with st.container(border=True):
        st.metric(
            label="Clientes analisados",
            value="5.630",
            help="Total de registros da base histórica"
        )

with col2:
    with st.container(border=True):
        st.metric(
            label="Taxa histórica de churn",
            value="16,84%",
            help="Percentual de clientes que abandonaram"
        )

with col3:
    with st.container(border=True):
        st.metric(
            label="Threshold de decisão",
            value=f"{THRESHOLD:.0%}",
            help="Limite utilizado para classificar o risco"
        )

st.divider()


# ==================================================
# FORMULÁRIO DE PREVISÃO
# ==================================================

st.subheader("Análise individual de cliente")

st.write(
    "Preencha as informações abaixo para calcular "
    "a probabilidade de abandono."
)


with st.form("formulario_churn"):

    aba_perfil, aba_comportamento, aba_compras = st.tabs(
        [
            "👤 Perfil do cliente",
            "📱 Comportamento",
            "🛒 Histórico de compras"
        ]
    )

    # ----------------------------------------------
    # ABA 1 - PERFIL DO CLIENTE
    # ----------------------------------------------

    with aba_perfil:

        col1, col2 = st.columns(2)

        with col1:

            genero = st.selectbox(
                "Gênero",
                ["Male", "Female"]
            )

            estado_civil = st.selectbox(
                "Estado civil",
                ["Single", "Married", "Divorced"]
            )

            city_tier = st.selectbox(
                "Categoria da cidade",
                [1, 2, 3]
            )

        with col2:

            tenure = st.number_input(
                "Tempo como cliente (meses)",
                min_value=0.0,
                value=12.0
            )

            enderecos = st.number_input(
                "Quantidade de endereços cadastrados",
                min_value=1,
                value=2
            )

            warehouse = st.number_input(
                "Distância do armazém até a residência",
                min_value=0.0,
                value=10.0
            )

    # ----------------------------------------------
    # ABA 2 - COMPORTAMENTO
    # ----------------------------------------------

    with aba_comportamento:

        col1, col2 = st.columns(2)

        with col1:

            login = st.selectbox(
                "Dispositivo de acesso",
                [
                    "Mobile Phone",
                    "Computer",
                    "Phone"
                ]
            )

            horas_app = st.number_input(
                "Horas de uso do aplicativo",
                min_value=0.0,
                value=3.0
            )

            dispositivos = st.number_input(
                "Dispositivos cadastrados",
                min_value=1,
                value=3
            )

        with col2:

            satisfacao = st.selectbox(
                "Nível de satisfação",
                [1, 2, 3, 4, 5]
            )

            reclamacao = st.selectbox(
                "Possui reclamação?",
                [0, 1],
                format_func=lambda x: (
                    "Sim" if x == 1 else "Não"
                )
            )

            categoria = st.selectbox(
                "Categoria de produto preferida",
                [
                    "Laptop & Accessory",
                    "Mobile Phone",
                    "Fashion",
                    "Grocery",
                    "Others",
                    "Mobile",
                    "Grocery & Food"
                ]
            )

    # ----------------------------------------------
    # ABA 3 - HISTÓRICO DE COMPRAS
    # ----------------------------------------------

    with aba_compras:

        col1, col2 = st.columns(2)

        with col1:

            pagamento = st.selectbox(
                "Forma de pagamento",
                [
                    "Debit Card",
                    "Credit Card",
                    "E wallet",
                    "UPI",
                    "COD",
                    "Cash on Delivery",
                    "CC"
                ]
            )

            pedidos = st.number_input(
                "Quantidade de pedidos",
                min_value=0.0,
                value=3.0
            )

            cupons = st.number_input(
                "Cupons utilizados",
                min_value=0.0,
                value=2.0
            )

        with col2:

            aumento_pedidos = st.number_input(
                "Aumento anual de pedidos (%)",
                value=15.0
            )

            dias_ultimo_pedido = st.number_input(
                "Dias desde o último pedido",
                min_value=0.0,
                value=5.0
            )

            cashback = st.number_input(
                "Valor de cashback recebido",
                min_value=0.0,
                value=150.0
            )

    st.divider()

    enviar = st.form_submit_button(
        "Calcular risco de churn",
        type="primary",
        use_container_width=True
    )


# ==================================================
# REALIZAR PREVISÃO DE CHURN
# ==================================================

if enviar:

    # Organizar os dados informados
    dados_cliente = {
        "Tenure": tenure,
        "PreferredLoginDevice": login,
        "CityTier": city_tier,
        "WarehouseToHome": warehouse,
        "PreferredPaymentMode": pagamento,
        "Gender": genero,
        "HourSpendOnApp": horas_app,
        "NumberOfDeviceRegistered": dispositivos,
        "PreferedOrderCat": categoria,
        "SatisfactionScore": satisfacao,
        "MaritalStatus": estado_civil,
        "NumberOfAddress": enderecos,
        "Complain": reclamacao,
        "OrderAmountHikeFromlastYear": aumento_pedidos,
        "CouponUsed": cupons,
        "OrderCount": pedidos,
        "DaySinceLastOrder": dias_ultimo_pedido,
        "CashbackAmount": cashback
    }

    # Converter os dados para DataFrame
    df_cliente = pd.DataFrame([dados_cliente])

    # Garantir a ordem das variáveis do treinamento
    df_cliente = df_cliente[
        config["variaveis_entrada"]
    ]

    # ----------------------------------------------
    # CALCULAR PROBABILIDADE
    # ----------------------------------------------

    probabilidade = float(
        modelo.predict_proba(df_cliente)[0, 1]
    )

    # Classificação baseada no threshold
    alto_risco = probabilidade >= THRESHOLD

    # ----------------------------------------------
    # EXIBIR RESULTADO
    # ----------------------------------------------

    st.divider()

    st.subheader("Resultado da análise")

    col_resultado, col_classificacao = st.columns(2)

    with col_resultado:

        with st.container(border=True):
            st.metric(
                label="Probabilidade de churn",
                value=f"{probabilidade:.2%}"
            )

    with col_classificacao:

        with st.container(border=True):

            st.markdown("**Classificação do cliente**")

            if alto_risco:
                st.error("Alto risco de abandono")
            else:
                st.success("Menor risco de abandono")

    # ----------------------------------------------
    # INDICADOR VISUAL DE RISCO
    # ----------------------------------------------

    st.markdown("### Indicador de risco")

    if alto_risco:
        faixa = "Acima do limite de risco"
    else:
        faixa = "Abaixo do limite de risco"

    st.progress(
        probabilidade,
        text=f"{faixa} — {probabilidade:.2%}"
    )

    st.caption(
        f"Threshold de decisão: {THRESHOLD:.0%}"
    )


    # GRÁFICO INTERATIVO DE PROBABILIDADE

    st.markdown("### Probabilidade de abandono")

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=[probabilidade * 100],
            y=["Cliente analisado"],
            orientation="h",
            marker_color=(
                "#DC2626" if alto_risco else "#16A34A"
            ),
            text=[f"{probabilidade:.2%}"],
            textposition="outside",
            name="Probabilidade"
        )
    )

    fig.add_vline(
        x=THRESHOLD * 100,
        line_dash="dash",
        line_color="#F59E0B",
        annotation_text=f"Limite: {THRESHOLD:.0%}",
        annotation_position="top right"
    )

    fig.update_layout(
        xaxis=dict(
            title="Probabilidade de churn (%)",
            range=[0, 105]
        ),
        yaxis_title=None,
        height=280,
        margin=dict(l=10, r=30, t=45, b=30),
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # ----------------------------------------------
    # INTERPRETAÇÃO DO RESULTADO
    # ----------------------------------------------

    st.markdown("### Interpretação da análise")

    if alto_risco:

        st.warning(
            "Este cliente apresenta probabilidade de "
            "abandono igual ou superior ao limite "
            "definido pelo modelo."
        )

        st.markdown(
            "**Ação sugerida:** avaliar o histórico "
            "de relacionamento, investigar possíveis "
            "insatisfações e considerar uma ação "
            "de retenção personalizada."
        )

    else:

        st.success(
            "Este cliente apresenta probabilidade de "
            "abandono inferior ao limite definido "
            "pelo modelo."
        )

        st.markdown(
            "**Ação sugerida:** manter o acompanhamento "
            "do relacionamento e monitorar mudanças "
            "no comportamento de compra."
        )

    # ----------------------------------------------
    # OBSERVAÇÃO SOBRE O MODELO
    # ----------------------------------------------

    st.caption(
        "As previsões são estimativas estatísticas "
        "e devem apoiar, não substituir, "
        "a análise de negócio."
    )
