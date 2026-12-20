
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="KIRON MONITOR",
    page_icon="📊",
    layout="wide"
)

st.title("📊 KIRON MONITOR")
st.subheader("Painel de estudos estatísticos")

st.info(
    "Ambiente de demonstração com dados fictícios. "
    "As estatísticas descrevem a amostra e não preveem resultados."
)

# Dados fictícios de demonstração
dados = pd.DataFrame({
    "placar_casa": [1, 0, 2, 1, 0, 3, 1, 2, 0, 1],
    "placar_fora": [0, 1, 0, 2, 0, 1, 1, 2, 2, 0]
})

dados["total_gols"] = (
    dados["placar_casa"] + dados["placar_fora"]
)

dados["classificacao"] = dados["total_gols"].apply(
    lambda x: "Under 2.5" if x <= 2 else "Over 2.5"
)

total = len(dados)
under = (dados["classificacao"] == "Under 2.5").sum()
over = (dados["classificacao"] == "Over 2.5").sum()

col1, col2, col3 = st.columns(3)

col1.metric("Registros", total)
col2.metric("Under 2.5", under)
col3.metric("Over 2.5", over)

st.divider()

st.subheader("Distribuição dos registros")

fig, ax = plt.subplots()

ax.bar(
    ["Under 2.5", "Over 2.5"],
    [under, over]
)

ax.set_ylabel("Quantidade")
ax.set_title("Dados fictícios de demonstração")

st.pyplot(fig)

st.subheader("Histórico de demonstração")
st.dataframe(dados, use_container_width=True)
