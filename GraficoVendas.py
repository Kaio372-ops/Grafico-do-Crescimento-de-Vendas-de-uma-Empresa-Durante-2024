import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Crescimento das Vendas",
    layout="wide"
)

@st.cache_data
def carregar_vendas():
    tabela = pd.read_csv("Vendas.csv")
    return tabela

with st.container():
    st.title("Crescimento das Vendas de uma Empresa ao Longo do Ano de 2024")
    st.subheader("Um projeto feito por: Kaio372-ops")
    st.write("Nota: Os dados são de uma empresa fictícia, então não leve esses dados como verdadeiros e pode haver dados pouco realistas nesse gráfico.")

with st.container():
    st.write("---")
    st.header("Desempenho de Vendas - Visão Geral")
    vendas = carregar_vendas()
    st.line_chart(vendas, x="mes_ano", y="vendas")
    col1, col2 = st.columns(2)
    col1.metric(label="Total de vendas do ano: ", value=108.394)
    col2.metric(label="Melhor mês de vendas: Dezembro", value=11.349)
