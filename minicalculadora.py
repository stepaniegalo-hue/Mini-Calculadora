import streamlit as st
import pandas as pd

st.set_page_config(page_title="Calculadora Inteligente", layout="centered")

st.markdown("""
<style>
body {
    background-color: #fff7fb;
}
h1, h2, h3 {
    color: #ad1457;
}
.stButton > button {
    background-color: #d81b60;
    color: white;
    border-radius: 8px;
    height: 3em;
    width: 100%;
    font-size: 15px;
}
.stButton > button:hover {
    background-color: #c2185b;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("Calculadora Inteligente")
st.subheader("Presupuesto Personal Mensual")
st.write("Analiza tus ingresos y gastos para tomar mejores decisiones financieras.")

with st.form("formulario"):
    ingreso = st.number_input("Ingreso mensual", min_value=0.0, step=100.0)
    renta = st.number_input("Renta", min_value=0.0, step=50.0)
    comida = st.number_input("Comida", min_value=0.0, step=50.0)
    transporte = st.number_input("Transporte", min_value=0.0, step=25.0)
    otros = st.number_input("Otros gastos", min_value=0.0, step=25.0)
    enviar = st.form_submit_button("Calcular")

if enviar:
    if ingreso <= 0:
        st.error("El ingreso debe ser mayor que cero.")
    else:
        total_gastos = renta + comida + transporte + otros
        saldo = ingreso - total_gastos

        df = pd.DataFrame({
            "Categoria": ["Ingreso", "Renta", "Comida", "Transporte", "Otros", "Total Gastos", "Saldo"],
            "Monto ($)": [ingreso, renta, comida, transporte, otros, total_gastos, saldo]
        })

        st.subheader("Resumen financiero")
        st.dataframe(df, use_container_width=True)

        st.subheader("Resultado")

        if saldo > 0:
            st.success(f"Tienes un saldo positivo de ${saldo:.2f}.")
        elif saldo == 0:
            st.warning("No tienes ahorro disponible.")
        else:
            st.error(f"Estas gastando ${abs(saldo):.2f} mas de lo que ingresas.")
