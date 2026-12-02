# 📊 Previsão de Churn em E-commerce com Machine Learning

**Projeto de Ciência de Dados | Machine Learning | Python | Streamlit | FastAPI**

## 🎯 Sobre o projeto

Este projeto apresenta o desenvolvimento de uma solução de Machine Learning para estimar a probabilidade de abandono de clientes (*Customer Churn*) em um e-commerce.

O objetivo é transformar dados históricos de comportamento e relacionamento em informações que possam apoiar estratégias de retenção, permitindo identificar clientes que merecem atenção prioritária.

A solução contempla análise exploratória, preparação de dados, treinamento e avaliação de modelos, otimização do limite de decisão, disponibilização de uma API REST e desenvolvimento de um dashboard interativo.

## 💼 Problema de negócio

A perda de clientes representa um desafio para empresas que dependem de compras recorrentes e relacionamentos de longo prazo.

Identificar antecipadamente possíveis abandonos pode contribuir para:

- Priorizar ações de retenção.
- Investigar fatores associados à insatisfação.
- Direcionar esforços das equipes de relacionamento.
- Apoiar decisões com base em evidências.
- Avaliar o impacto financeiro de diferentes critérios de classificação.

**Questão central:** é possível utilizar informações históricas de clientes para estimar a probabilidade de abandono e apoiar decisões de retenção?

## 🛠️ Tecnologias utilizadas

| Categoria | Tecnologias |
|---|---|
| Linguagem | Python |
| Manipulação de dados | Pandas, NumPy |
| Visualização e análise | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Ambiente de análise | Jupyter Notebook |
| Dashboard interativo | Streamlit |
| API REST | FastAPI, Pydantic |
| Testes automatizados | Pytest |
| Persistência do modelo | Joblib |
| Versionamento | Git, GitHub |

## 📂 Estrutura do projeto

```text
projeto-churn-ia/
│
├── .streamlit/
│   └── config.toml
│
├── api/
│   └── main.py
│
├── data/
│   └── notebooks/
│       └── 01_analise_exploratoria_github.ipynb
│
├── models/
│   └── config_modelo.json
│
├── src/
│   └── features.py
│
├── tests/
│   └── test_api.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

A estrutura apresentada corresponde aos principais arquivos versionados no repositório. A base de dados e o modelo treinado são mantidos apenas no ambiente local.

## 📊 Base de dados

O projeto utiliza uma base de *E-commerce Customer Churn* com **5.630 registros de clientes**.

A base foi disponibilizada pelo professor durante atividades acadêmicas.

Como não há confirmação de autorização para redistribuição, o arquivo CSV não está incluído neste repositório.

### Distribuição da variável-alvo

| Classificação | Percentual |
|---|---:|
| Clientes sem churn | 83,16% |
| Clientes com churn | 16,84% |

A distribuição demonstra que as classes são desbalanceadas, aspecto considerado durante o desenvolvimento e a avaliação dos modelos.

Para reproduzir as análises, é necessário obter uma cópia autorizada da base e armazená-la em `data/ecommerce_churn.csv`.

## 🔎 Metodologia

O projeto foi desenvolvido nas seguintes etapas:

1. Análise exploratória dos dados.
2. Investigação e tratamento de valores ausentes.
3. Engenharia de atributos.
4. Preparação das variáveis numéricas e categóricas.
5. Separação dos dados em conjuntos de treinamento e teste.
6. Treinamento de modelos de classificação.
7. Validação cruzada.
8. Comparação de métricas de desempenho.
9. Otimização do threshold considerando custos financeiros hipotéticos.
10. Avaliação do modelo selecionado.
11. Desenvolvimento da API de previsão.
12. Implementação de testes automatizados.
13. Construção de dashboard interativo com Streamlit.

## 🤖 Modelos avaliados

Foram avaliados dois algoritmos:

- **Regressão Logística:** utilizada como modelo de comparação.
- **Random Forest:** selecionado com profundidade máxima de 20.

A seleção considerou métricas de classificação e a capacidade de identificar clientes com potencial de abandono.

## 📈 Resultados experimentais

Resultados aproximados obtidos na validação cruzada para o modelo selecionado:

| Métrica | Resultado |
|---|---:|
| F1-score | 0,8613 |
| Recall | 0,8325 |
| ROC-AUC | 0,9736 |

### Otimização do threshold

O limite de decisão foi ajustado para **0,35 (35%)**, considerando um cenário hipotético de custos:

- Falso positivo: R$ 20.
- Falso negativo: R$ 200.

A abordagem busca incorporar uma perspectiva de negócio ao processo de classificação.

Esses valores são premissas de simulação, não custos reais observados de uma empresa.

**Nota:** os resultados são experimentais. Antes de qualquer aplicação em produção, é necessário aprofundar a investigação de possíveis vazamentos de dados, avaliar a generalização do modelo e validar as estimativas de probabilidade.

## 🖥️ Dashboard interativo — Streamlit

Foi desenvolvida uma interface interativa para realizar previsões individuais de churn.

### Funcionalidades

- Indicadores gerais da base histórica.
- Formulário de entrada com 18 variáveis.
- Organização das informações em três abas: perfil do cliente, comportamento e histórico de compras.
- Cálculo da probabilidade estimada de churn.
- Classificação conforme o threshold configurado.
- Indicador visual de risco.
- Gráfico interativo desenvolvido com Plotly.
- Recomendações gerais de acompanhamento e retenção.

A interface permite explorar o funcionamento do modelo sem necessidade de enviar requisições diretamente à API.

## 🔌 API REST — FastAPI

O projeto também disponibiliza uma API para realizar previsões por meio de requisições HTTP.

### Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Informações da API |
| GET | `/health` | Verificação do serviço |
| POST | `/predict` | Previsão individual de churn |

A documentação interativa é disponibilizada automaticamente pelo FastAPI.

## 🚀 Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/aarantess/ecommerce-churn-prediction.git
cd ecommerce-churn-prediction
```

O comando de clonagem requer permissão de acesso enquanto o repositório permanecer privado.

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual no Windows

```powershell
.venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Preparar o modelo

O arquivo `models/modelo_churn.joblib` não está incluído no repositório.

Para executar a aplicação ou a API, é necessário obter uma cópia autorizada da base de dados e reproduzir o treinamento localmente, gerando o arquivo do modelo.

O arquivo `models/config_modelo.json` contém informações utilizadas na configuração da previsão.

O notebook disponibilizado no GitHub apresenta a análise do projeto, mas não substitui um procedimento automatizado e integral de reprodução do treinamento.

### 6. Executar o dashboard Streamlit

```bash
python -m streamlit run app.py
```

Acesse:

`http://localhost:8501`

### 7. Executar a API FastAPI

Em outro terminal, com o ambiente virtual ativado:

```bash
python -m uvicorn api.main:app --reload
```

A documentação da API estará disponível em:

`http://127.0.0.1:8000/docs`

## 🧪 Testes automatizados

O projeto possui testes para verificar funcionalidades essenciais da API, incluindo a resposta do endpoint de saúde, a validação de entradas e a execução de previsões.

Para executar:

```bash
python -m pytest tests/test_api.py -v
```

Os testes que dependem do modelo exigem que o arquivo treinado esteja disponível localmente.

## ⚠️ Limitações

Este projeto foi desenvolvido para fins acadêmicos e de portfólio.

Algumas limitações importantes:

- A base original não está disponível publicamente neste repositório.
- O modelo treinado precisa ser gerado no ambiente local.
- Os custos financeiros utilizados na otimização são hipotéticos.
- As previsões dependem das características da base utilizada.
- Ainda são necessárias verificações adicionais de vazamento de dados, calibração e generalização.
- As recomendações exibidas no dashboard são orientações gerais, não decisões automatizadas de negócio.

## 🔭 Próximas melhorias

- Investigar possíveis vazamentos de dados.
- Avaliar a calibração das probabilidades.
- Ampliar os testes automatizados.
- Automatizar o pipeline de treinamento e geração do modelo.
- Implementar monitoramento de desempenho.
- Avaliar estratégias de implantação segura da aplicação.
- Adicionar explicabilidade das previsões.

## 📌 Considerações finais

O projeto integra diferentes etapas de uma solução de Machine Learning, desde a exploração dos dados até a construção de interfaces para utilização do modelo.

Além da avaliação estatística, incorpora uma perspectiva de negócio por meio da otimização do threshold e da apresentação de recomendações para apoiar estratégias de retenção.

**Status:** protótipo funcional desenvolvido para estudo e demonstração em portfólio, ainda não validado para uso em produção.
