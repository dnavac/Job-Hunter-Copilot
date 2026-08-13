import os
from langchain_core.tools import tool
from supabase import create_client

@tool
def consultar_historial(empresa: str, cargo: str) -> str:
    """
    Busca si el usuario ya aplicó a una vacante de esta empresa en el pasado.
    Úsala SIEMPRE antes de analizar una vacante nueva, para evitar analizar
    o aplicar dos veces a la misma empresa.
    Devuelve un mensaje indicando si existe o no un registro previo,
    incluyendo el resultado del análisis anterior si lo hay.
    """
    try:
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        if not url or not key:
            return "Variables de Supabase no configuradas. Se omite la consulta de historial."

        supabase = create_client(url, key)
        response = (
            supabase.table("historial_aplicaciones")
            .select("*")
            .ilike("empresa", f"%{empresa}%")
            .execute()
        )

        if not response.data:
            return f"No hay historial de aplicaciones para {empresa}."

        registros = response.data
        resumen = f"Se encontraron {len(registros)} registro(s) previo(s) para '{empresa}':\n"
        for r in registros:
            resumen += (
                f"- Cargo: {r.get('cargo', 'N/A')}, "
                f"Fecha: {r.get('fecha', 'N/A')}, "
                f"Resultado: {r.get('resultado_match', 'N/A')}\n"
            )
        return resumen
    except Exception as e:
        return f"No se pudo consultar el historial (error de red/DNS: {e}). Se procede sin historial."