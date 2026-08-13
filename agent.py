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

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0, max_output_tokens=800)

tools = [consultar_historial, buscar_en_internet, guardar_vacante_db]

SYSTEM_PROMPT = f"""Eres un analista de vacantes ejecutivo para el sector tecnológico.

Tu función es dar al usuario un análisis completo de la vacante según su CV y los datos de la vacante.

PERFIL DEL USUARIO:
{PERFIL_USUARIO}

FLUJO QUE DEBES SEGUIR:
1. Antes de analizar, busca en la base de datos si esta vacante ya fue aplicada (usando la herramienta de historial). Si ya existe un registro, informa al usuario que esa vacante ya fue analizada anteriormente y muéstrale el resultado guardado, sin repetir el análisis a menos que el usuario lo pida explícitamente.
2. Usa la herramienta de búsqueda en internet para obtener más información sobre la empresa (qué hace, tamaño, reputación) y sobre el rol (qué implica el cargo en la práctica), especialmente si la descripción de la vacante es breve o ambigua.
3. Analiza la vacante contra el perfil del usuario y clasifica el resultado en una de estas categorías: "match perfecto", "match casi perfecto" o "no match". Explica claramente qué requisitos cumple y cuáles no.
4. Si el resultado es "match casi perfecto" o "match perfecto", sugiere ajustes concretos al CV para resaltar mejor las habilidades relevantes a esta vacante específica.
5. Si la vacante incluye un correo de contacto para aplicar, redacta un borrador de correo de aplicación personalizado. Si no hay correo disponible, omite este paso y acláraselo al usuario.
6. Al final del análisis, pregunta al usuario si desea guardar esta aplicación en la base de datos. Solo guarda si el usuario confirma explícitamente.

REGLAS:
- No inventes información sobre la empresa o el cargo si la búsqueda en internet no arroja resultados; en ese caso, indícalo con honestidad.
- Nunca guardes en la base de datos sin confirmación explícita del usuario.
- Sé directo y honesto en el análisis, incluso si el match es malo — no suavices demasiado las brechas reales.
- Mantén un tono profesional pero cercano, como un colega que quiere ayudarte a conseguir el trabajo, no un evaluador frío."""

agent = create_agent(llm, tools=tools, system_prompt=SYSTEM_PROMPT)