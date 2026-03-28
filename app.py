import streamlit as st
import pandas as pd
import joblib  # Para carregar seu modelo treinado

model = joblib.load('modelo_seguro.joblib')
encoders = joblib.load('encoders_seguro.joblib')

# Mapeamento para garantir que o texto do menu bata com o CSV original
dist_map = {"C2B": "2", "EPX": "7", "JCB": "6", "Others": "1"}
prod_map = {"Value Plan": "1", "Basic Plan": "4", "Silver Plan": "16"}
dest_map = {"ASIA": "60", "EUROPE": "112", "AMERICAS": "122"}
gen_map = {"M": "1.0", "F": "0.0"}


st.title("🛡️ Simulador de Seguro: Predição de Perfil")
st.markdown(
    "Este app utiliza Machine Learning para prever o Target de novos clientes.")

# Criando campos de entrada baseados no seu código
col1, col2 = st.columns(2)

with col1:
    distributor = st.selectbox("Distribuidor", ["C2B", "EPX", "JCB", "Others"])
    product = st.selectbox(
        "Produto", ["Value Plan", "Basic Plan", "Silver Plan"])
    duration = st.slider("Duração da Viagem (Dias)", 1, 500, 20)
    age = st.slider("Idade do Cliente", 18, 100, 35)

with col2:
    destination = st.selectbox("Destino", ["ASIA", "EUROPE", "AMERICAS"])
    gender = st.radio("Gênero", ["M", "F"])
    sales = st.number_input("Valor da Venda", value=50.0)
    commission = st.number_input("Valor da Comissão", value=10.0)

# Botão de Predição
if st.button("Analisar Perfil"):
    if model and encoders:
        # 1. Monta o DataFrame com os códigos do seu dicionário de mapeamento
        input_data = pd.DataFrame([[
            dist_map[distributor], prod_map[product], duration,
            dest_map[destination], sales, commission,
            gen_map[gender], age
        ]], columns=['Distributor', 'Product', 'Duration', 'Destination', 'Sales', 'Commission', 'Gender', 'Age'])

        try:
            # 2. Transforma as colunas usando os encoders 
            for col in ['Distributor', 'Product', 'Destination', 'Gender']:
                # Pega o valor (ex: '6') e garante que é um texto sem espaços
                valor = str(input_data[col].iloc[0]).strip()
                input_data[col] = encoders[col].transform([valor])

            # ==========================================
            # 🔍 MODO DEBUG: O QUE O MODELO ESTÁ VENDO?
            # ==========================================
            st.markdown("---")
            st.write("🛠️ **MODO DEBUG: Dados exatos enviados ao modelo**")
            st.dataframe(input_data)  # Mostra a tabela na tela

            # Verifica as probabilidades exatas
            probabilidades = model.predict_proba(input_data)[0]
            chance_risco = probabilidades[1] * 100

            st.write(
                f"📊 **Certeza de ser Normal (0):** {probabilidades[0] * 100:.2f}%")
            st.write(
                f"📊 **Certeza de ser Risco (1):** {chance_risco:.2f}%")
            st.markdown("---")
            # ==========================================

            # 3. Ponto de Corte Personalizado (Threshold de 10%)
            # A média de risco da empresa é 4.6%. Se passar de 10%, consideramos Risco.
            if chance_risco >= 10.0:
                st.warning(
                    f"Resultado da Predição: **Perfil de Risco (1)** ⚠️")
                st.info(
                    f"Motivo: O risco calculado ({chance_risco:.1f}%) é muito superior à média da empresa (4.6%).")
            else:
                st.success(f"Resultado da Predição: **Perfil Normal (0)** ✅")

            st.balloons()

        except Exception as e:
            st.error(f"Erro na conversão: {e}")
            st.info("Verifique se o valor existe no seu arquivo train.csv")
