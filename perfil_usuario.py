from pathlib import Path
from pypdf import PdfReader

BASE_DIR = Path(__file__).parent
CV_PATH = BASE_DIR / "mi_cv.pdf"
CV_ALT_PATH = BASE_DIR / "data" / "mi_cv.pdf"
RESUMEN_PATH = BASE_DIR / "data" / "resumen.txt"

def obtener_perfil_usuario() -> str:
    """Extrae el texto del CV en PDF o del archivo de resumen como fallback."""
    # 1. Buscar mi_cv.pdf en la raíz
    if CV_PATH.exists():
        try:
            reader = PdfReader(CV_PATH)
            texto = "\n".join([p.extract_text() for p in reader.pages if p.extract_text()])
            if texto.strip():
                return texto.strip()
        except Exception as e:
            print(f"Error al leer {CV_PATH}: {e}")

    # 2. Buscar data/mi_cv.pdf
    if CV_ALT_PATH.exists():
        try:
            reader = PdfReader(CV_ALT_PATH)
            texto = "\n".join([p.extract_text() for p in reader.pages if p.extract_text()])
            if texto.strip():
                return texto.strip()
        except Exception as e:
            print(f"Error al leer {CV_ALT_PATH}: {e}")

    # 3. Buscar data/resumen.txt
    if RESUMEN_PATH.exists():
        try:
            texto_resumen = RESUMEN_PATH.read_text(encoding="utf-8").strip()
            if texto_resumen:
                return texto_resumen
        except Exception as e:
            print(f"Error al leer {RESUMEN_PATH}: {e}")

    # 4. Fallback seguro si no hay archivos aún
    return "Candidato Profesional (Perfil detallado e información técnica disponible a través de la herramienta RAG)."

# Se extrae al importar el módulo
PERFIL_USUARIO = obtener_perfil_usuario()

