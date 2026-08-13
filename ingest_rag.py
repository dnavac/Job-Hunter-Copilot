import os
import sys
import time
import glob
from pathlib import Path
from dotenv import load_dotenv

# Asegurar codificación UTF-8 para consola de Windows
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

load_dotenv()

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from pypdf import PdfReader
import pandas as pd

CHROMA_PATH = Path(__file__).parent / "chroma_db"
DATA_DIR = Path(__file__).parent / "data"

def cargar_cv(cv_path: Path) -> list[Document]:
    """Carga y convierte el CV en PDF a Documentos de LangChain."""
    docs = []
    if not cv_path.exists():
        print(f"⚠️ No se encontró {cv_path}")
        return docs

    reader = PdfReader(cv_path)
    texto_cv = ""
    for i, pagina in enumerate(reader.pages):
        texto_cv += f"\n--- Página {i+1} ---\n" + (pagina.extract_text() or "")
    
    if texto_cv.strip():
        docs.append(Document(
            page_content=texto_cv.strip(),
            metadata={"source": "CV", "file_name": cv_path.name}
        ))
    return docs

def cargar_resumen(resumen_path: Path) -> list[Document]:
    """Carga el resumen personal."""
    docs = []
    if resumen_path.exists():
        content = resumen_path.read_text(encoding="utf-8").strip()
        if content:
            docs.append(Document(
                page_content=content,
                metadata={"source": "Resumen Personal", "file_name": resumen_path.name}
            ))
    return docs

def cargar_proyectos(proyectos_dir: Path) -> list[Document]:
    """Carga todos los archivos Markdown (.md) de la carpeta de proyectos."""
    docs = []
    if not proyectos_dir.exists():
        return docs

    for file_path in proyectos_dir.glob("*.md"):
        content = file_path.read_text(encoding="utf-8").strip()
        if content:
            docs.append(Document(
                page_content=content,
                metadata={"source": "Proyecto GitHub", "file_name": file_path.name, "proyecto": file_path.stem}
            ))
    return docs

def cargar_excel_historias(historias_dir: Path) -> list[Document]:
    """Carga archivos Excel (.xlsx, .xls) con historias laborales y logros."""
    docs = []
    if not historias_dir.exists():
        return docs

    for file_path in list(historias_dir.glob("*.xlsx")) + list(historias_dir.glob("*.xls")):
        try:
            excel_data = pd.read_excel(file_path, sheet_name=None)
            for sheet_name, df in excel_data.items():
                df = df.dropna(how="all")
                for index, row in df.iterrows():
                    # Convertir la fila en texto estructurado clave: valor
                    row_text = f"Historia Laboral / Logro (Hoja: {sheet_name}):\n"
                    row_text += "\n".join([f"- {col}: {val}" for col, val in row.items() if pd.notna(val)])
                    
                    docs.append(Document(
                        page_content=row_text,
                        metadata={"source": "Historia Laboral Excel", "file_name": file_path.name, "sheet": sheet_name}
                    ))
        except Exception as e:
            print(f"⚠️ Error al leer Excel {file_path}: {e}")
    return docs

def ingestar_conocimiento():
    """Ejecuta el proceso completo de carga, chunking e ingesta a ChromaDB."""
    print("🚀 Iniciando proceso de ingesta a RAG (ChromaDB)...")
    
    documentos = []
    
    # 1. Cargar CV
    cv_file = DATA_DIR / "mi_cv.pdf" if (DATA_DIR / "mi_cv.pdf").exists() else Path(__file__).parent / "mi_cv.pdf"
    cv_docs = cargar_cv(cv_file)
    print(f"📄 CV cargado ({cv_file.name}): {len(cv_docs)} documento(s)")
    documentos.extend(cv_docs)
    
    # 2. Cargar Resumen
    resumen_docs = cargar_resumen(DATA_DIR / "resumen.txt")
    print(f"📝 Resumen cargado: {len(resumen_docs)} documento(s)")
    documentos.extend(resumen_docs)
    
    # 3. Cargar Proyectos GitHub
    proyectos_docs = cargar_proyectos(DATA_DIR / "proyectos")
    print(f"💻 Proyectos cargados: {len(proyectos_docs)} documento(s)")
    documentos.extend(proyectos_docs)
    
    # 4. Cargar Historias Excel
    historias_docs = cargar_excel_historias(DATA_DIR / "historias")
    print(f"📊 Historias en Excel cargadas: {len(historias_docs)} documento(s)")
    documentos.extend(historias_docs)
    
    if not documentos:
        print("❌ No se encontraron documentos para ingestar.")
        return

    # Splitter para generar fragmentos
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
    chunks = text_splitter.split_documents(documentos)
    print(f"✂️ Total de fragmentos (chunks) creados: {len(chunks)}")

    # Embeddings de Gemini
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

    # Ingesta por micro-lotes para evitar límites de la API de Gemini (Free Tier)
    EMBED_BATCH_SIZE = 10   # Chunks por lote
    EMBED_PAUSE_SECONDS = 5 # Pausa entre lotes (segundos)

    print(f"💾 Guardando en ChromaDB ({CHROMA_PATH}) con rate-limiting...")
    
    # Inicializar la base de datos con el primer lote
    vector_store = Chroma(
        persist_directory=str(CHROMA_PATH),
        embedding_function=embeddings
    )

    total_chunks = len(chunks)
    for start in range(0, total_chunks, EMBED_BATCH_SIZE):
        end = min(start + EMBED_BATCH_SIZE, total_chunks)
        batch = chunks[start:end]
        
        print(f"  → Ingestando fragmentos {start + 1}–{end} de {total_chunks}...")
        vector_store.add_documents(batch)

        # Pausa estratégica para no saturar la API
        if end < total_chunks:
            time.sleep(EMBED_PAUSE_SECONDS)

    print("✅ Ingesta completada con éxito. Base de datos RAG lista para consultar.")

if __name__ == "__main__":
    ingestar_conocimiento()
