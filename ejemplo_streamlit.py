"""Ejemplo básico de una app con Streamlit.

Instalación:
    pip install streamlit pandas numpy

Uso:
    streamlit run ejemplo_streamlit.py
"""

import numpy as np
import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Ejemplo Streamlit", page_icon="👋", layout="centered")

# Título y texto
st.title("👋 ¡Hola desde Streamlit!")
st.write("Este es un ejemplo sencillo con los elementos más comunes.")

# Barra lateral
st.sidebar.header("Opciones")
nombre = st.sidebar.text_input("¿Cómo te llamas?", value="Mundo")
n_puntos = st.sidebar.slider("Número de puntos", min_value=10, max_value=200, value=50)
mostrar_tabla = st.sidebar.checkbox("Mostrar tabla de datos", value=True)

# Saludo interactivo
st.subheader(f"Hola, {nombre}")

# Datos de ejemplo
datos = pd.DataFrame(
    np.random.randn(n_puntos, 3),
    columns=["A", "B", "C"],
)

# Gráfica
st.subheader("Gráfica de líneas")
st.line_chart(datos)

# Tabla (opcional)
if mostrar_tabla:
    st.subheader("Datos")
    st.dataframe(datos)

# Botón
if st.button("Haz clic aquí"):
    st.success("¡Botón presionado! 🎉")

# Formulario
with st.form("formulario"):
    st.subheader("Formulario")
    comentario = st.text_area("Déjanos un comentario")
    enviado = st.form_submit_button("Enviar")
    if enviado:
        st.info(f"Comentario recibido: {comentario}")
