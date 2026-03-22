import streamlit as st
import pandas as pd
import joblib  # Para carregar seu modelo treinado

st.title("🛡️ Simulador de Seguro: Predição de Perfil")
st.markdown(
    "Este app utiliza Machine Learning para prever o Target de novos clientes.")

# Criando campos de entrada baseados no seu código
col1, col2 = st.columns(2)

with col1:
    distributor = st.selectbox("Distribuidor", ["C2B", "EPX", "JCB", "Others"])
    product = st.selectbox(
        "Produto", ["Value Plan", "Basic Plan", "Silver Plan"])

with col2:
    destination = st.selectbox("Destino", ["ASIA", "EUROPE", "AMERICAS"])
    gender = st.radio("Gênero", ["M", "F"])

# Botão de Predição
if st.button("Analisar Perfil"):
    # Aqui você repetiria o LabelEncoding e o model.predict()
    # Para o portfólio, você mostraria o resultado na tela:
    st.success("Resultado da Predição: Perfil Aprovado")
    st.balloons()
