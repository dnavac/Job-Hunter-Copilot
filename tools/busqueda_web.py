import os
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

duckduckgo = DuckDuckGoSearchRun()
@tool
def buscar_en_internet(query: str) -> str:
    """
    Busca en internet usando DuckDuckGo.
    Úsala para obtener información sobre la empresa, roles o cualquier tema relacionado con la vacante.
    Devuelve el resultado de la búsqueda.
    """
    try:
        return duckduckgo.run(query)
    except Exception as e:
        return f"No se pudo realizar la búsqueda web (error de red/DNS: {e}). Se continúa sin búsqueda web."