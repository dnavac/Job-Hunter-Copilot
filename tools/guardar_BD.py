# tools/guardar.py
import os
from langchain_core.tools import tool
from supabase import create_client


@tool
def guardar_vacante_db(
    empresa: str,
    cargo: str,
    vacante_texto: str,
    resultado_match: str,
    correo_generado: str = "",
) -> str:
    """
    Guarda una aplicación analizada en la base de datos de historial.

    IMPORTANTE: Solo debes llamar esta herramienta si el usuario CONFIRMÓ
    explícitamente que quiere guardar la aplicación (por ejemplo, respondiendo
    "sí", "guárdala", "sí quiero guardar"). Nunca la llames automáticamente
    después de un análisis sin esa confirmación explícita.

    Parámetros:
    - empresa: nombre de la empresa de la vacante
    - cargo: nombre del cargo/rol
    - vacante_texto: el texto original de la vacante analizada
    - resultado_match: clasificación del análisis ("match perfecto",
      "match casi perfecto" o "no match")
    - correo_generado: el borrador de correo si se generó uno, o cadena
      vacía si no había correo de contacto disponible
    """
    try:
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        if not url or not key:
            return "Variables de Supabase no configuradas. No se pudo guardar."

        supabase = create_client(url, key)
        supabase.table("historial_aplicaciones").insert({
            "empresa": empresa,
            "cargo": cargo,
            "vacante_texto": vacante_texto,
            "resultado_match": resultado_match,
            "correo_generado": correo_generado,
        }).execute()
        return f"Aplicación a '{empresa}' guardada exitosamente en el historial."
    except Exception as e:
        return f"Error al guardar la aplicación: {e}"