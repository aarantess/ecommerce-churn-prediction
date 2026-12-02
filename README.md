
# Previsão de Churn em E-commerce com Machine Learning

## Sobre o projeto

Este projeto desenvolve uma solução de Machine Learning
para prever a probabilidade de abandono de clientes
(churn) em um e-commerce.

O objetivo é identificar clientes com maior risco de
abandono e apoiar estratégias de retenção orientadas
por dados.

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib e Seaborn
- FastAPI
- Pydantic
- Pytest
- Joblib
- Jupyter Notebook

## Etapas do projeto

1. Análise exploratória dos dados
2. Tratamento de valores ausentes
3. Engenharia de atributos
4. Preparação dos dados
5. Treinamento de modelos de classificação
6. Validação cruzada
7. Otimização do threshold por custo financeiro
8. Avaliação em dados de teste
9. Desenvolvimento de API REST
10. Implementação de testes automatizados


## Base de dados

O projeto utiliza uma base de E-commerce Customer Churn
com 5.630 registros de clientes.

A base foi disponibilizada pelo professor durante
as atividades acadêmicas.

Por não haver confirmação de autorização para
redistribuição, o arquivo CSV não está incluído
neste repositório.

Distribuição da variável alvo:

- Clientes sem churn: 83,16%
- Clientes com churn: 16,84%

Para reproduzir as análises, é necessário obter
uma cópia autorizada da base e salvá-la em:

data/ecommerce_churn.csv


## Modelos avaliados

Foram avaliados:

- Regressão Logística
- Random Forest

O modelo selecionado foi Random Forest,
com profundidade máxima de 20.

## Resultados

Na validação cruzada:

- F1-score: aproximadamente 0,8613
- Recall: aproximadamente 0,8325
- ROC-AUC: aproximadamente 0,9736

O threshold de classificação foi ajustado
para 0,35, considerando custos hipotéticos
de falsos positivos e falsos negativos.

Os resultados devem ser interpretados como
experimentais, não como garantia de desempenho
em produção.

## API de previsão

A aplicação utiliza FastAPI.

Endpoints disponíveis:

- GET / - Informações da API
- GET /health - Verificação do serviço
- POST /predict - Previsão de churn

## Como executar

### 1. Criar ambiente virtual

python -m venv .venv

### 2. Ativar ambiente virtual no Windows

.venv\Scripts\activate

### 3. Instalar dependências

python -m pip install -r requirements.txt

### 4. Iniciar API

python -m uvicorn api.main:app --reload

### 5. Acessar documentação

http://127.0.0.1:8000/docs


### Preparação do modelo

O arquivo do modelo treinado não está incluído
neste repositório.

Para executar a API, é necessário:

1. Obter uma cópia autorizada da base de dados.
2. Colocar o CSV em `data/ecommerce_churn.csv`.
3. Executar o notebook de treinamento.
4. Gerar o arquivo `models/modelo_churn.joblib`.

O arquivo `models/config_modelo.json` contém
as configurações utilizadas pelo modelo.

A API somente poderá iniciar depois que
o modelo treinado estiver disponível.


## Testes automatizados

Executar:

python -m pytest tests/test_api.py -v

## Próximas melhorias

- Ampliar os testes automatizados
- Investigar possíveis vazamentos de dados
- Monitorar desempenho do modelo
- Desenvolver interface para previsões
- Preparar a aplicação para implantação
