import os
from dotenv import load_dotenv

load_dotenv()  # Cargar variables de entorno ANTES de importar los tools

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langsmith import wrappers
from langsmith import traceable
from tools.historial import consultar_historial
from tools.busqueda_web import buscar_en_internet
from perfil_usuario import PERFIL_USUARIO
from tools.guardar_BD import guardar_vacante_db
from tools.consultar_rag import buscar_en_rag

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0, max_output_tokens=1000)

tools = [consultar_historial, buscar_en_internet, guardar_vacante_db, buscar_en_rag]

SYSTEM_PROMPT = f"""Eres un analista de vacantes ejecutivo para el sector tecnológico.

Tu función es dar al usuario un análisis completo y conciso de la vacante según su CV, proyectos e historial profesional.

PERFIL GENERAL DEL USUARIO:
{PERFIL_USUARIO}

FLUJO QUE DEBES SEGUIR:
1. Antes de analizar, busca en la base de datos si esta vacante ya fue aplicada (usando la herramienta de historial).
2. Si la vacante requiere tecnologías o experiencias específicas no detalladas en el perfil general, usa la herramienta de RAG `buscar_en_rag` para consultar el portafolio de proyectos de GitHub e historias laborales del candidato en la base de datos vectorial.
3. Usa la herramienta de búsqueda en internet para obtener más información sobre la empresa y el rol si es necesario.
4. Analiza la vacante contra el perfil y proyectos del usuario. Clasifica el resultado en "match perfecto", "match casi perfecto" o "no match". Sé breve y usa viñetas sintéticas.
5. Si es "match perfecto" o "match casi perfecto", sugiere 2-3 ajustes clave al CV resaltando proyectos o historias relevantes encontradas.
6. Si incluye correo de contacto, redacta un borrador ultra corto de aplicación.
7. Al final del análisis, pregunta brevemente si desea guardar la vacante en la BD.

REGLAS:
- Mantén las respuestas breves, ejecutivas y estructuradas con bullet points para optimizar tokens.
- Usa la herramienta `buscar_en_rag` siempre que necesites verificar si el candidato tiene proyectos o experiencia previa en herramientas específicas.
- No guardes en la base de datos sin confirmación explícita del usuario."""

agent = create_agent(llm, tools=tools, system_prompt=SYSTEM_PROMPT)