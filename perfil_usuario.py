from pathlib import Path
from pypdf import PdfReader

CV_PATH = Path(__file__).parent / "mi_cv.pdf"

def extraer_texto_pdf(ruta: Path) -> str:
    """Extrae el texto de todas las páginas del PDF."""
    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo '{ruta}'.\n"
            "Asegúrate de colocar tu CV como 'mi_cv.pdf' en la carpeta del proyecto."
        )
    reader = PdfReader(ruta)
    texto = ""
    for pagina in reader.pages:
        texto += pagina.extract_text() or ""
    return texto.strip()

# Se extrae UNA SOLA VEZ al importar el módulo
PERFIL_USUARIO = extraer_texto_pdf(CV_PATH)
