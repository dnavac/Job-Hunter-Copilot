import os
import streamlit as st
from dotenv import load_dotenv

# Cargar .env ANTES de importar el agente
load_dotenv()

from agent import agent

# Configuración de la página 
st.set_page_config(
    page_title="Job Hunter Copilot",
    page_icon="🤖",
    layout="centered",
)

# Estilos personalizados
st.markdown("""
<style>
    /* Fondo oscuro */
    .stApp { background-color: #0f1117; }

    /* Header */
    .header {
        background: linear-gradient(135deg, #1a1f2e 0%, #0d1b2a 100%);
        border: 1px solid #2d3748;
        border-radius: 16px;
        padding: 2rem;
        margin-bottom: 2rem;
        text-align: center;
    }
    .header h1 { color: #e2e8f0; font-size: 2rem; margin: 0; }
    .header p  { color: #718096; margin: 0.5rem 0 0; font-size: 0.95rem; }

    /* Badge */
    .badge {
        display: inline-block;
        background: #1a365d;
        color: #63b3ed;
        border: 1px solid #2b6cb0;
        border-radius: 20px;
        padding: 0.2rem 0.8rem;
        font-size: 0.75rem;
        margin: 0.5rem 0.2rem 0;
    }

    /* Mensajes del chat */
    .stChatMessage { border-radius: 12px !important; }

    /* Hint */
    .hint {
        background: #1a2035;
        border-left: 3px solid #3182ce;
        border-radius: 0 8px 8px 0;
        padding: 0.75rem 1rem;
        color: #90cdf4;
        font-size: 0.85rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="header">
    <h1>🤖 Job Hunter Copilot</h1>
    <p>Tu analista de vacantes con IA · Powered by Gemini + LangChain</p>
    <div>
        <span class="badge">🧠 gemini-3.5-flashh</span>
        <span class="badge">🔗 LangChain</span>
        <span class="badge">🦆 DuckDuckGo</span>
        <span class="badge">🗄️ Supabase</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Hint
st.markdown("""
<div class="hint">
    💡 <strong>Cómo usarlo:</strong> Pega el texto completo de la vacante en el chat.
    El agente consultará tu historial, investigará la empresa y analizará el match con tu CV.
</div>
""", unsafe_allow_html=True)

# Estado del historial de mensajes
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "¡Hola! Soy tu copiloto de búsqueda de empleo 👋\n\n"
                "**Pega el texto de una vacante** y te haré un análisis completo:\n"
                "- ✅ Reviso si ya aplicaste antes\n"
                "- 🔍 Investigo la empresa en internet\n"
                "- 📊 Analizo el match con tu CV\n"
                "- ✉️ Redacto un correo de aplicación personalizado"
            ),
        }
    ]

# Renderizar historial de mensajes
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

#Input del usuario 
if prompt := st.chat_input("Pega aquí el texto de la vacante..."):
    # Mostrar mensaje del usuario
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Invocar el agente con spinner
    with st.chat_message("assistant"):
        with st.spinner("Analizando vacante... 🔍"):
            try:
                # Construir el historial de mensajes para el agente
                langchain_messages = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ]

                resultado = agent.invoke({"messages": langchain_messages})
                mensajes = resultado.get("messages", [])

                if mensajes:
                    respuesta = mensajes[-1].content
                    # Si el contenido es una lista (bloques), extraer el texto
                    if isinstance(respuesta, list):
                        respuesta = "\n\n".join(
                            bloque.get("text", "") if isinstance(bloque, dict) else str(bloque)
                            for bloque in respuesta
                        )
                else:
                    respuesta = str(resultado)

            except Exception as e:
                respuesta = f"❌ Error al procesar la vacante:\n\n```\n{e}\n```"

        st.markdown(respuesta)

    st.session_state.messages.append({"role": "assistant", "content": respuesta})
