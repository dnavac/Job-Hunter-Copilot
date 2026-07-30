import os
from langchain_core.tools import tool
from supabase import create_client
from langchain_community.tools import DuckDuckGoSearchRun

duckduckgo = DuckDuckGoSearchRun()
@tool
def buscar_en_internet(query:str)->str:
    """
    Busca en internet usando DuckDuckGo.
    Úsala para obtener información sobre la empresa, roles o cualquier tema relacionado con la vacante.
    Devuelve el resultado de la búsqueda.
    """
    return duckduckgo.run(query)