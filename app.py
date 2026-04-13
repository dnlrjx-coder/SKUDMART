import streamlit as st
import google.generativeai as genai

# Configuración de la página
st.set_page_config(page_title="Mi Asistente IA", layout="centered")
st.title("🤖 Mi Aplicación de IA")

# 1. Recuperar la API Key de forma segura (se configura luego en Streamlit)
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

# 2. Configuración del modelo (puedes ajustar esto según tu prompt de AI Studio)
model = genai.GenerativeModel('gemini-1.5-flash')

# Interfaz de usuario
user_input = st.text_input("Escribe tu consulta aquí:", placeholder="¿En qué puedo ayudarte?")

if st.button("Generar respuesta"):
    if user_input:
        with st.spinner("Pensando..."):
            # Aquí es donde ocurre la magia
            response = model.generate_content(user_input)
            st.markdown("### Respuesta:")
            st.write(response.text)
    else:
        st.warning("Por favor, escribe algo primero.")
