# Data Pilot 📊

Dashboard de análise de vendas desenvolvido em Python, com integração de Inteligência Artificial para permitir consultas em linguagem natural sobre os dados do negócio.

## 🎯 Objetivo

O projeto foi desenvolvido como parte de um desafio prático de estudos, com o objetivo de aplicar conceitos de análise de dados, visualização de informações e integração com modelos de Inteligência Artificial.

## 🚀 Funcionalidades

- **Dashboard interativo:** visualização das principais métricas de vendas.
- **Filtro por categoria:** permite analisar os resultados de diferentes categorias.
- **Evolução mensal:** gráfico que apresenta a receita ao longo dos meses.
- **Chat com IA:** permite realizar perguntas em português sobre os dados.
- **Consulta de métricas:** a IA utiliza funções Python para obter os valores reais, evitando respostas baseadas em estimativas.

## 📈 Métricas disponíveis

- Receita total.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.
- Receita média por cliente.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Requests
- Python-dotenv
- OpenRouter API

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acesse a pasta do projeto

```bash
cd Data-Pilot
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a chave da API

Crie um arquivo `.env` na pasta principal do projeto e adicione:

```env
OPENROUTER_API_KEY=sua_chave_aqui
```

Substitua `sua_chave_aqui` pela sua chave da OpenRouter.

### 5. Execute a aplicação

```bash
streamlit run app.py
```

O Streamlit disponibilizará o endereço local para acessar o dashboard pelo navegador.

## 🤖 Integração com Inteligência Artificial

O projeto utiliza a API da OpenRouter para conectar o dashboard a um modelo de IA.

Por meio de chamadas de ferramentas (*Function Calling*), a IA consegue solicitar a execução de funções Python responsáveis pelo cálculo das métricas.

Dessa forma, os resultados apresentados são obtidos diretamente dos dados processados pelo projeto.

## 📚 Aprendizados

Durante o desenvolvimento, foram praticados conceitos de:

- Manipulação e tratamento de dados com Pandas.
- Criação de métricas e indicadores de negócio.
- Visualização de dados com Plotly.
- Desenvolvimento de aplicações interativas com Streamlit.
- Integração de APIs externas.
- Uso de ferramentas (*Function Calling*) com modelos de IA.
- Gerenciamento de variáveis de ambiente.

---

**Projeto desenvolvido para fins educacionais e de aprendizado.**