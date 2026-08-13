# 🤖 Job Hunter Copilot

Un agente de IA conversacional con **RAG (Retrieval-Augmented Generation)** construido con **LangChain + LangGraph + Gemini + ChromaDB** que analiza vacantes laborales comparándolas contra tu CV, tu portafolio de proyectos de GitHub e historias laborales en Excel, investiga la empresa en internet y genera un diagnóstico ejecutivo de match con recomendaciones personalizadas.

> Proyecto de portafolio — desarrollado por Diego Andrés Navarro Cano

---

## ✨ Características

- 🧠 **Motor RAG con ChromaDB:** Búsqueda semántica vectorial sobre tu CV en PDF, READMEs de proyectos de GitHub e historias laborales en Excel.
- ✅ **Verificación de Historial:** Consulta Supabase para saber si ya aplicaste previamente a esa empresa.
- 🔍 **Investigación de Empresa:** Búsqueda web automática vía DuckDuckGo.
- 📊 **Análisis Ejecutivo de Match:** Diagnóstico conciso con viñetas (Match Perfecto / Casi Perfecto / No Match).
- ✉️ **Borrador de Aplicación:** Redacción de correo corto personalizado si se provee email de contacto.
- 💾 **Persistencia:** Guarda aplicaciones analizadas en PostgreSQL (Supabase) con confirmación explícita.

---

## 🗂️ Estructura del Proyecto

```
job_hunter_copilot/
├── agent.py              # Agente LangChain: LLM + tools + system prompt
├── ingest_rag.py         # Script de ingesta a ChromaDB con rate-limiting
├── app.py                # Frontend Streamlit (chat interactivo)
├── main.py               # CLI: lee vacante desde vacante.txt
├── perfil_usuario.py     # Carga CV o resumen como perfil base del agente
│
├── tools/
│   ├── historial.py      # Tool: consulta historial de aplicaciones en Supabase
│   ├── busqueda_web.py   # Tool: búsqueda web con DuckDuckGo
│   ├── guardar_BD.py     # Tool: guarda la aplicación analizada en Supabase
│   └── consultar_rag.py  # Tool: búsqueda semántica RAG en ChromaDB
│
├── data/                 # ⚠️ IGNORADO EN GIT — tu información personal
│   ├── mi_cv.pdf         # Tu CV en formato PDF
│   ├── resumen.txt       # Tu resumen/presentación profesional
│   ├── proyectos/        # READMEs de tus proyectos de GitHub (.md)
│   └── historias/        # Historias laborales y logros en Excel (.xlsx)
│
├── data.example/         # ✅ SUBE A GIT — plantillas de referencia para poblar data/
│   ├── COLOCA_AQUI_mi_cv.pdf.txt
│   ├── resumen.txt
│   ├── proyectos/
│   │   └── proyecto_ejemplo.md
│   └── historias/
│       └── INSTRUCCIONES_historias_profesionales.txt
│
├── chroma_db/            # ⚠️ IGNORADO EN GIT — base de datos vectorial generada
├── .env                  # ⚠️ IGNORADO EN GIT — API keys y credenciales
├── .env.example          # ✅ SUBE A GIT — plantilla de variables de entorno
├── requirements.txt
└── README.md
```

---

## 🛠️ Stack Tecnológico

| Tecnología | Uso |
|---|---|
| **Google Gemini 2.5 Flash** | Modelo de lenguaje principal (`model="gemini-2.5-flash"`, `max_output_tokens=1000`) |
| **LangChain & LangGraph** | Orquestación del agente conversacional y tools |
| **ChromaDB & langchain-chroma** | Base de datos vectorial persistente (RAG) |
| **Google Generative AI Embeddings** | Embeddings vectoriales (`models/gemini-embedding-001`) |
| **Supabase (PostgreSQL)** | Historial de vacantes analizadas |
| **DuckDuckGo Search** | Búsqueda web sin API key |
| **pandas & openpyxl** | Ingesta de historias laborales desde Excel |
| **pypdf** | Extracción de texto desde el CV en PDF |
| **Streamlit** | Interfaz de chat interactiva |

---

## 🚀 Instalación y Configuración

### 1. Clona el repositorio

```bash
git clone https://github.com/dnavac/Job-Hunter-Copilot.git
cd Job-Hunter-Copilot
```

### 2. Crea y activa el entorno virtual

```bash
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

### 3. Instala las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configura tus variables de entorno

```bash
cp .env.example .env
```

Edita el archivo `.env` con tus credenciales:

```env
GOOGLE_API_KEY=tu_api_key_de_google_ai_studio
SUPABASE_URL=https://xxxx.supabase.co
SUPABASE_KEY=tu_anon_key_de_supabase
LANGSMITH_API_KEY=tu_api_key_de_langsmith   # opcional
LANGSMITH_PROJECT=botVacantes               # opcional
LANGSMITH_TRACING=true                      # opcional
```

> **Obtén tu `GOOGLE_API_KEY`** en [Google AI Studio](https://aistudio.google.com/app/apikey)

---

## 📁 Cómo poblar la carpeta `data/`

> ⚠️ La carpeta `data/` **nunca se sube a GitHub** (está en `.gitignore`).
> Usa `data.example/` como guía de referencia sobre qué archivos van aquí y cómo estructurarlos.

Esta carpeta contiene toda tu información profesional que el agente usará para el análisis de vacantes. Debes crearla manualmente y llenarla antes de ejecutar la ingesta.

```
data/
├── mi_cv.pdf               ← Tu CV completo en formato PDF
├── resumen.txt             ← Tu presentación personal (texto libre, 5-15 líneas)
├── proyectos/
│   ├── proyecto1.md        ← README o descripción de proyecto GitHub
│   ├── proyecto2.md
│   └── ...
└── historias/
    ├── historias_profesionales.xlsx   ← Tabla de logros e historias laborales
    └── ...
```

### 📄 `data/mi_cv.pdf`
Tu currículum vitae completo en formato PDF.
- El texto debe ser **seleccionable** (no una imagen escaneada).
- Es procesado directamente al iniciar la app para construir el perfil base del agente.

### 📝 `data/resumen.txt`
Una presentación profesional tuya en texto libre (5 a 15 líneas).
- Incluye tu cargo actual, tecnologías clave y propuesta de valor como candidato.
- Se usa como **perfil base** si no se encuentra el CV, y también como fuente adicional del RAG.

### 💻 `data/proyectos/*.md`
Un archivo Markdown por cada proyecto de GitHub que quieras incluir en el RAG.
- **Recomendación:** Usa el README de cada repositorio y adapta el texto para resaltar **tu rol específico, las decisiones técnicas que tomaste y los logros medibles**.
- Puedes incluir proyectos en los que hayas colaborado, no solo los que hayas creado tú.
- El nombre del archivo no importa, puede ser `nombre_proyecto.md`.

### 📊 `data/historias/*.xlsx`
Archivos Excel con tus historias laborales y logros organizados por filas.
- **Esta es la fuente más valiosa del RAG.** Cada fila es una historia que el agente puede recuperar cuando una vacante pida una habilidad específica.
- Columnas recomendadas:

| Empresa | Cargo | Periodo | Historia / Tarea | Resultado / Logro | Tecnologías | Tipo |
|---|---|---|---|---|---|---|
| XYZ Corp | Dev Backend | 2023-01 a 2024 | Rediseñé el módulo de reportes que causaba timeouts | Reduje el tiempo de 45s a 2s | PostgreSQL, PHP | Optimización |
| ABC S.A. | Full Stack | 2022 | Automaticé generación de reportes mensuales (3h → 5min) | Ahorro de 35h/mes de trabajo manual | n8n, Python | Automatización |

---

## 🧠 Cómo Funciona el Sistema RAG

El **RAG (Retrieval-Augmented Generation)** es lo que permite al agente responder con información específica y precisa sobre **tu experiencia real**, en lugar de depender solo del texto del CV en el system prompt.

### ¿Qué problema resuelve?

Sin RAG, el agente solo tiene acceso al texto del CV como contexto fijo en cada llamada al LLM, lo que:
- **Consume muchos tokens** por mensaje.
- **Pierde información** si el CV es muy extenso (se trunca).
- **No puede buscar** detalles específicos sobre proyectos o logros puntuales.

Con RAG, el agente **busca semánticamente** en una base de datos vectorial y recupera **solo los fragmentos más relevantes** para cada vacante específica.

---

### 🔄 Proceso de Ingesta (`ingest_rag.py`)

El script `ingest_rag.py` convierte todos tus documentos en fragmentos vectoriales y los almacena en ChromaDB. **Solo necesitas ejecutarlo una vez**, y cada vez que actualices tus archivos en `data/`.

#### Paso 1: Carga de Fuentes

El script carga los siguientes documentos y los convierte en objetos `Document` de LangChain:

| Fuente | Ruta | Procesamiento |
|---|---|---|
| CV en PDF | `data/mi_cv.pdf` | Extrae texto página a página con `pypdf` |
| Resumen personal | `data/resumen.txt` | Lee el archivo como texto plano |
| READMEs de Proyectos | `data/proyectos/*.md` | Lee cada `.md` como un documento separado |
| Historias en Excel | `data/historias/*.xlsx` | Convierte cada **fila** en un texto estructurado tipo `"Clave: Valor"` |

#### Paso 2: Fragmentación (Chunking)

Cada documento grande es dividido en **fragmentos (chunks)** más pequeños usando `RecursiveCharacterTextSplitter`:

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,    # Máximo 800 caracteres por fragmento
    chunk_overlap=150  # 150 caracteres de solapamiento entre fragmentos
)
```

El solapamiento asegura que el contexto no se pierda en los límites entre fragmentos.

#### Paso 3: Generación de Embeddings

Cada fragmento de texto se convierte en un **vector numérico** (embedding) usando la API de Google:

```python
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
```

Un embedding es un vector de cientos de números que representa el **significado semántico** del texto. Fragmentos con significado similar estarán "cerca" en el espacio vectorial.

#### Paso 4: Ingesta por Micro-lotes con Rate-Limiting

Para respetar los límites de la API de Google (Free Tier: ~100 req/min), los fragmentos se procesan en **lotes de 10** con pausas de **5 segundos** entre cada lote:

```python
EMBED_BATCH_SIZE = 10   # Fragmentos por lote
EMBED_PAUSE_SECONDS = 5 # Pausa entre lotes

for start in range(0, total_chunks, EMBED_BATCH_SIZE):
    batch = chunks[start:end]
    vector_store.add_documents(batch)
    time.sleep(EMBED_PAUSE_SECONDS)
```

#### Paso 5: Almacenamiento Persistente en ChromaDB

Los vectores se guardan en la carpeta `./chroma_db/` de forma **persistente en disco** usando ChromaDB en modo local (sin servidor, sin Docker):

```python
vector_store = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)
```

---

### 🔍 Cómo el Agente Consulta el RAG

Cuando el agente necesita verificar si tienes experiencia en una tecnología o proyecto específico, invoca la herramienta `buscar_en_rag`:

```python
@tool
def buscar_en_rag(query: str) -> str:
    """
    Busca información detallada sobre el perfil del candidato, proyectos de GitHub,
    historias laborales o experiencia técnica relevante en la base de datos RAG.
    """
    resultados = vector_store.similarity_search(query, k=4)
    # Retorna los 4 fragmentos más semánticamente similares a la query
```

La búsqueda de similitud compara el embedding de la `query` (ej. *"experiencia con Docker y CI/CD"*) con todos los vectores en la base de datos y devuelve los **4 fragmentos más cercanos** semánticamente, junto con su fuente (CV, proyecto, historia laboral).

---

### ▶️ Ejecutar la Ingesta

Una vez que tengas tus archivos en `data/`:

```powershell
# Activa el entorno virtual si no está activo
.\.venv\Scripts\Activate.ps1

# Ejecuta la ingesta
python ingest_rag.py
```

Salida esperada:
```
🚀 Iniciando proceso de ingesta a RAG (ChromaDB)...
📄 CV cargado (mi_cv.pdf): 1 documento(s)
📝 Resumen cargado: 1 documento(s)
💻 Proyectos cargados: 5 documento(s)
📊 Historias en Excel cargadas: 7 documento(s)
✂️ Total de fragmentos (chunks) creados: 77
💾 Guardando en ChromaDB con rate-limiting...
  → Ingestando fragmentos 1–10 de 77...
  → ...
✅ Ingesta completada con éxito. Base de datos RAG lista para consultar.
```

> **Re-ejecuta `ingest_rag.py`** cada vez que agregues nuevos proyectos, actualices tu CV o añadas nuevas historias laborales al Excel.

---

## 🤖 Flujo Completo del Agente

```
Usuario pega texto de vacante en el chat
              ↓
[Tool] consultar_historial  → ¿Ya se analizó esta empresa en Supabase?
              ↓
[Tool] buscar_en_rag        → Busca experiencia relevante en ChromaDB
              (ej. "experiencia Python automatización" → recupera historias y proyectos)
              ↓
[Tool] buscar_en_internet   → Investiga la empresa en DuckDuckGo
              ↓
[LLM] Gemini 2.5 Flash      → Genera análisis ejecutivo conciso:
                               • Clasificación de match
                               • 🟢 Puntos fuertes (con evidencia del RAG)
                               • 🔴 Brechas o gaps
                               • 3 tips para ajustar el CV
              ↓
[LLM]                       → Borrador de correo (si hay email de contacto)
              ↓
Pregunta si desea guardar el análisis en Supabase (requiere confirmación)
```

---

## 💻 Modos de Uso

### Modo Chat (Streamlit) — Recomendado

```powershell
streamlit run app.py
```

Abre `http://localhost:8501`, pega la vacante en el chat y el agente hará todo automáticamente.

### Modo CLI (Consola)

```powershell
# 1. Pega el texto de la vacante en vacante.txt
# 2. Ejecuta:
python main.py
```

---

## 🗄️ Base de Datos Supabase

El agente consulta y puede guardar en la tabla `historial_aplicaciones`:

```sql
create table historial_aplicaciones (
  id uuid primary key default gen_random_uuid(),
  empresa text not null,
  cargo text,
  vacante_texto text,
  fecha date default current_date,
  resultado_match text,
  correo_generado text,
  created_at timestamptz default now()
);
```

---

## 🔒 Seguridad & Archivos Ignorados en Git

Los siguientes archivos/carpetas están en `.gitignore` y **nunca se suben a GitHub**:

| Ignorado | Motivo |
|---|---|
| `.env` | Contiene API keys y credenciales |
| `data/` | Información personal: CV, resumen, proyectos, historias |
| `chroma_db/` | Base de datos vectorial generada localmente |

Usa `data.example/` como guía para saber qué archivos debes crear en `data/`.

---

## 🗺️ Roadmap

- [x] Agente conversacional con Gemini 2.5 Flash
- [x] Consulta de historial en Supabase
- [x] Búsqueda web con DuckDuckGo
- [x] Sistema RAG con ChromaDB (CV, proyectos GitHub, historias en Excel)
- [x] Ingesta por micro-lotes con rate-limiting para Free Tier
- [x] Frontend de chat con Streamlit
- [x] Manejo robusto de errores de red/DNS
- [ ] Exportar análisis de match a PDF
- [ ] Soporte multi-perfil / múltiples CVs

---

## 👨‍💻 Autor

**Diego Andrés Navarro Cano**
- LinkedIn: [desarrolladorbackend-automatizaciones](https://www.linkedin.com/in/desarrolladorbackend-automatizaciones/)
- GitHub: [dnavac](https://github.com/dnavac)
- Email: diegonava10232001@gmail.com

---

## 📄 Licencia

MIT
