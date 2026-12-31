import os
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import requests
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")



def consultar_ia(mensagens, ferramentas=None):
    try:
        dados = {
            "model": "openrouter/free",
            "messages": mensagens
        }

        if ferramentas:
            dados["tools"] = ferramentas
            dados["tool_choice"] = "auto"

        resposta = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json=dados,
            timeout=60
        )

        if resposta.status_code == 429:
            raise Exception(
                "Limite de requisições atingido. "
                "Aguarde alguns minutos e tente novamente."
            )

        resposta.raise_for_status()
        return resposta.json()

    except requests.exceptions.Timeout:
        raise Exception("A IA demorou muito para responder.")

    except requests.exceptions.ConnectionError:
        raise Exception("Não foi possível conectar ao OpenRouter.")

    except requests.exceptions.HTTPError as erro:
        raise Exception(f"Erro na API do OpenRouter: {erro}")

FERRAMENTAS = [
    {
        "type": "function",
        "function": {
            "name": "calcular_receita_total",
            "description": "Calcula a receita total dos pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_total_pedidos",
            "description": "Calcula a quantidade de pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_ticket_medio",
            "description": "Calcula o ticket médio dos pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_clientes_unicos",
            "description": "Calcula a quantidade de clientes únicos com pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_taxa_cancelamento",
            "description": "Calcula a porcentagem de pedidos cancelados.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_receita_media_por_cliente",
            "description": "Calcula a receita média por cliente com pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]

def executar_ferramenta(nome, df):
    ferramentas_disponiveis = {
        "calcular_receita_total": calcular_receita_total,
        "calcular_total_pedidos": calcular_total_pedidos,
        "calcular_ticket_medio": calcular_ticket_medio,
        "calcular_clientes_unicos": calcular_clientes_unicos,
        "calcular_taxa_cancelamento": calcular_taxa_cancelamento,
        "calcular_receita_media_por_cliente": calcular_receita_media_por_cliente
    }

    funcao = ferramentas_disponiveis.get(nome)

    if funcao is None:
        raise ValueError(f"Ferramenta desconhecida: {nome}")

    return funcao(df)

# 1. FUNÇÕES DE DADOS E MÉTRICAS
def carregar_dados_limpos(caminho='sales_clean.csv'):
    return pd.read_csv(caminho, sep=';', decimal=',')

def calcular_receita_total(df):
    concluidos = df[df['status'].isin(['concluido', 'entregue'])]
    return float(concluidos['receita'].sum())

def calcular_total_pedidos(df):
    concluidos = df[df['status'].isin(['concluido', 'entregue'])]
    return int(concluidos['id_pedido'].nunique())

def calcular_ticket_medio(df):
    receita = calcular_receita_total(df)
    pedidos = calcular_total_pedidos(df)
    return float(receita / pedidos) if pedidos > 0 else 0.0

def calcular_clientes_unicos(df):
    concluidos = df[df['status'].isin(['concluido', 'entregue'])]
    return int(concluidos['cliente_id'].nunique())

def calcular_taxa_cancelamento(df):
    total_pedidos = df['id_pedido'].nunique()
    if total_pedidos == 0: return 0.0
    cancelados = df[df['status'] == 'cancelado']['id_pedido'].nunique()
    return float((cancelados / total_pedidos) * 100)

def calcular_receita_media_por_cliente(df):
    receita = calcular_receita_total(df)
    clientes = calcular_clientes_unicos(df)
    return float(receita / clientes) if clientes > 0 else 0.0

# 2. INTERFACE STREAMLIT
st.set_page_config(page_title="Business Dashboard & IA Chat", layout="wide")
st.title("📈 Business Intelligence & Conversa Inteligente com Dados")

try:
    df = carregar_dados_limpos()
except Exception:
    st.warning("Gere os dados 'sales_clean.csv' no notebook primeiro!")
    st.stop()

# Painel de Controle Superior
st.sidebar.header("Filtros de Negócio")
categorias = ['Todas'] + sorted(df['categoria'].dropna().unique().tolist())
categoria_selecionada = st.sidebar.selectbox("Escolha uma categoria:", categorias)

# Filtro dinâmico dos dados para os Cards e Gráficos
if categoria_selecionada == 'Todas':
    df_filtrado = df.copy()
else:
    df_filtrado = df[df['categoria'] == categoria_selecionada]


# Métricas Principais (Layout em 5 colunas para acomodar a nova métrica)
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Receita Total", f"R$ {calcular_receita_total(df_filtrado):,.2f}")
col2.metric("Pedidos Concluídos", calcular_total_pedidos(df_filtrado))
col3.metric("Ticket Médio", f"R$ {calcular_ticket_medio(df_filtrado):,.2f}")
col4.metric("Clientes Únicos", calcular_clientes_unicos(df_filtrado))
col5.metric("Receita/Cliente", f"R$ {calcular_receita_media_por_cliente(df_filtrado):,.2f}")

# Gráficos de Vendas Mensais utilizando Plotly
st.subheader("Evolução Temporal da Operação")
df_filtrado['mes_ano'] = pd.to_datetime(df_filtrado['data']).dt.to_period('M').astype(str)
df_mes = df_filtrado[df_filtrado['status'].isin(['concluido', 'entregue'])].groupby('mes_ano')['receita'].sum().reset_index()

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=df_mes['mes_ano'],
    y=df_mes['receita'],
    mode='lines+markers+text',
    text=[f"R$ {v:,.2f}" for v in df_mes['receita']],
    textposition="top center",
    line=dict(color='#2b5c8f', width=3)
))
fig.update_layout(title="Receita por Mês (Vendas Concluídas)", template="plotly_white", height=300)
fig.update_xaxes(type='category')
st.plotly_chart(fig, use_container_width=True)


# 3. CONVERSA COM OS DADOS (CHAT COM IA)

st.divider()
st.subheader("💬 Pergunte aos seus dados")

pergunta_usuario = st.text_input(
    "Digite sua dúvida:",
    key="pergunta_usuario"
)

if pergunta_usuario:

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é um assistente de análise de vendas. "
                "Responda em português. "
                "Utilize as ferramentas disponíveis para obter "
                "os valores das métricas. Nunca invente resultados."
            )
        },
        {
            "role": "user",
            "content": pergunta_usuario
        }
    ]

    try:
        # 1. Envia a pergunta e as ferramentas para a IA
        resposta_ia = consultar_ia(mensagens, FERRAMENTAS)

        mensagem_ia = resposta_ia["choices"][0]["message"]

        # 2. Verifica se a IA solicitou alguma ferramenta
        chamadas = mensagem_ia.get("tool_calls")

        if chamadas:

            mensagens.append(mensagem_ia)

            # 3. Executa as ferramentas solicitadas
            for chamada in chamadas:

                nome = chamada["function"]["name"]

                resultado = executar_ferramenta(
                    nome,
                    df_filtrado
                )

                mensagens.append({
                    "role": "tool",
                    "tool_call_id": chamada["id"],
                    "content": str(resultado)
                })

            # 4. Envia os resultados para a IA elaborar a resposta
            resposta_final = consultar_ia(mensagens)

            texto_final = resposta_final["choices"][0]["message"]["content"]

        else:
            texto_final = mensagem_ia["content"]

        # 5. Exibe a resposta no Streamlit
        st.info(texto_final)

    except Exception as erro:
        st.error(f"Erro ao consultar a IA: {erro}")
