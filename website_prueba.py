import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="Mi primer Dashboard", page_icon="📊")

st.title("📊 Dashboard con Python")
st.write("¡Felicidades! Ya tienes una aplicación web funcionando.")

# Slider interactivo
cantidad = st.slider("Selecciona un valor", 0, 100, 50)

# Crear datos dinámicos
data = pd.DataFrame({
    "Categoría": ["A", "B", "C"],
    "Valores": [cantidad, cantidad * 1.5, cantidad / 2]
})

# Gráfico de Plotly
fig = px.pie(data, values='Valores', names='Categoría', title="Distribución de Valores")
st.plotly_chart(fig)