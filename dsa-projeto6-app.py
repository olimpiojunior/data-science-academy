# Projeto 6 - Monitoramento de Criptomoedas em Tempo Real com Kafka, MongoDB e Streamlit

# Imports
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker
import seaborn as sns
from pymongo import MongoClient
from configparser import RawConfigParser
import warnings

warnings.filterwarnings("ignore")

# Configurações da página do Streamlit
st.set_page_config(
    page_title="Monitoramento de Criptomoedas", page_icon=":100:", layout="wide"
)

# Título principal
# st.title("📈 Monitoramento de Criptomoedas em Tempo Real")
st.markdown(
    "<h1 style='font-size: 28px;'>📈 Monitoramento de Criptomoedas em Tempo Real</h1>",
    unsafe_allow_html=True,
)

# Barra lateral para navegação
st.sidebar.header("DSA Projeto 6")
st.sidebar.markdown(
    "Selecione a criptomoeda desejada para personalizar a visualização. 💀"
)


# Leitura das configurações
config_local = RawConfigParser()
config_local.read("dsa_config.conf")

# Conexão com o MongoDB
try:
    st.sidebar.text("Conectando ao MongoDB...")
    client = MongoClient(config_local["MongoDB"]["url"])
    db = client[config_local["MongoDB"]["database"]]
    collection = db[config_local["MongoDB"]["collection"]]
    st.sidebar.success("Conectado ao MongoDB com sucesso!")
except Exception as e:
    st.sidebar.error(f"Falha ao conectar ao MongoDB: {e}")
    st.stop()

# Leitura de dados do MongoDB
data_list = []
query = {"timestamp": 1, "data.name": 1, "data.priceUsd": 1, "_id": 0}

try:
    documents = collection.find({}, query)
    for doc in documents:
        timestamp = doc.get("timestamp")
        if "data" in doc:
            for data_item in doc["data"]:
                data_list.append(
                    {
                        "timestamp": timestamp,
                        "name": data_item["name"],
                        "price": round(float(data_item["priceUsd"]), 3),
                    }
                )
except Exception as e:
    st.error(f"Erro ao buscar dados do MongoDB: {e}")
    st.stop()

# Criar DataFrame
df = pd.DataFrame(data_list)
if df.empty:
    st.warning("Nenhum dado encontrado no banco de dados.")
    st.stop()

# Seleção de criptomoeda na barra lateral
currencies = df["name"].unique()
selected_currency = st.sidebar.selectbox("Selecione uma criptomoeda", currencies)

# Filtrar dados para a criptomoeda selecionada
df1 = df[df["name"] == selected_currency].copy()

# Converter timestamp para datetime
df1["timestamp"] = pd.to_datetime(df1["timestamp"])
df1 = df1.sort_values("timestamp")

# Métricas resumo
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Preço Atual", f"${df1['price'].iloc[-1]:,.2f}")
with col2:
    price_change = df1["price"].iloc[-1] - df1["price"].iloc[0]
    pct_change = (price_change / df1["price"].iloc[0]) * 100
    st.metric("Variação", f"${price_change:,.2f}", f"{pct_change:+.2f}%")
with col3:
    st.metric("Registros", f"{len(df1)}")

st.markdown("---")

# Criar o gráfico com estilo profissional
sns.set_theme(style="darkgrid", palette="muted")
fig, ax = plt.subplots(figsize=(20, 7), facecolor="#0E1117")
ax.set_facecolor("#0E1117")

# Linha principal com gradiente
ax.plot(df1["timestamp"], df1["price"], color="#00D4AA", linewidth=2.5, zorder=3)
ax.scatter(
    df1["timestamp"],
    df1["price"],
    color="#00D4AA",
    s=40,
    zorder=4,
    edgecolors="white",
    linewidths=0.8,
)

# Preenchimento com gradiente abaixo da linha
ax.fill_between(
    df1["timestamp"],
    df1["price"],
    df1["price"].min() * 0.995,
    alpha=0.15,
    color="#00D4AA",
)

# Linha de preço médio
avg_price = df1["price"].mean()
ax.axhline(y=avg_price, color="#FFD700", linestyle="--", alpha=0.6, linewidth=1)
ax.text(
    df1["timestamp"].iloc[-1],
    avg_price,
    f"  Média: ${avg_price:,.2f}",
    color="#FFD700",
    fontsize=10,
    va="bottom",
    fontweight="bold",
)

# Formatação dos eixos
ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
fig.autofmt_xdate(rotation=45, ha="right")

ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.2f}"))
ax.set_xlabel("Horário", fontsize=13, color="white", labelpad=12)
ax.set_ylabel("Preço (USD)", fontsize=13, color="white", labelpad=12)
ax.set_title(
    f"Cotação de {selected_currency} ao Longo do Tempo",
    fontsize=18,
    color="white",
    fontweight="bold",
    pad=20,
)

# Estilização dos ticks e bordas
ax.tick_params(colors="white", labelsize=10)
for spine in ax.spines.values():
    spine.set_color("#333333")

ax.grid(True, alpha=0.15, color="white")
fig.tight_layout()

# Exibir o gráfico
st.pyplot(fig)

# Visualização dos dados
st.subheader("Prévia dos Dados")
st.write("Visualize os 10 primeiros registros dos dados processados:")
st.dataframe(df1.head(10))
