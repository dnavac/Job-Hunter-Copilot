import os
from pathlib import Path
from langchain_core.tools import tool
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

CHROMA_PATH = Path(__file__).parent.parent / "chroma_db"

@tool
def buscar_en_rag(query: str) -> str:
    """
    Busca información detallada sobre el perfil del candidato, proyectos de GitHub, 
    historias laborales (Excel) o experiencia técnica relevante en la base de datos RAG (ChromaDB).
    Usa esta herramienta para verificar si el usuario tiene experiencia específica en alguna tecnología o proyecto.
    """
    if not CHROMA_PATH.exists():
        return "La base de datos RAG no ha sido creada aún. Por favor ejecuta ingest_rag.py."

    try:
        embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
        vector_store = Chroma(
            persist_directory=str(CHROMA_PATH),
            embedding_function=embeddings
        )

        resultados = vector_store.similarity_search(query, k=4)
        if not resultados:
            return "No se encontraron evidencias o proyectos relacionados con la búsqueda en la base de datos RAG."

        respuesta = f"Resultados encontrados en el RAG para '{query}':\n\n"
        for i, doc in enumerate(resultados, 1):
            origen = doc.metadata.get("source", "Desconocido")
            archivo = doc.metadata.get("file_name", "")
            respuesta += f"--- Resultado {i} (Origen: {origen} - {archivo}) ---\n"
            respuesta += f"{doc.page_content}\n\n"

        return respuesta.strip()

    except Exception as e:
        return f"Error al consultar la base de datos RAG: {str(e)}"