# 🤖 Job Hunter Copilot

Un agente de IA conversacional construido con **LangChain + LangGraph + Gemini** que analiza vacantes laborales comparándolas contra tu CV, investiga la empresa en internet y genera correos de aplicación personalizados.

> Proyecto de portafolio

---

## 📸 Demo

El agente recibe el texto de una vacante y devuelve:

- ✅ Verificación de historial (¿ya aplicaste antes?)
- 🔍 Investigación de la empresa vía DuckDuckGo
- 📊 Análisis de match (perfecto / casi perfecto / no match)
- ✉️ Borrador de correo de aplicación personalizado
- 💾 Opción de guardar en base de datos (Supabase)

---

## 🧠 Arquitectura

```
job_hunter_copilot/
├── agent.py            # Agente LangChain con system prompt + tools
├── main.py             # CLI: lee vacante desde vacante.txt
├── app.py              # Frontend Streamlit (chat interactivo)
├── perfil_usuario.py   # Extrae texto del CV (PDF → string)
├── tools/
│   ├── historial.py    # Tool: consulta historial en Supabase
│   ├── busqueda_web.py # Tool: búsqueda web con DuckDuckGo
│   └── guardar_BD.py   # Tool: guarda la aplicación analizada en Supabase
├── mi_cv.pdf           # Tu CV (no subir al repo → .gitignore)
├── vacante.txt         # Texto de la vacante a analizar (CLI)
└── .env                # Variables de entorno (no subir al repo)
```

### Flujo del agente

```
Usuario pega vacante
        ↓
[Tool] consultar_historial → ¿Ya fue analizada esta empresa?
        ↓
[Tool] buscar_en_internet  → Info sobre la empresa y el rol
        ↓
[LLM]  Análisis de match vs. perfil del CV
        ↓
[LLM]  Sugerencias de CV + borrador de correo
        ↓
Pregunta si guardar en historial (confirmación explícita)
```

---

## 🛠️ Stack tecnológico

| Tecnología | Uso |
|---|---|
| [LangChain](https://python.langchain.com/) | Framework del agente y tools |
| [LangGraph](https://langchain-ai.github.io/langgraph/) | Motor de ejecución del agente (ReAct) |
| [Google Gemini 2.5 Flash](https://ai.google.dev/) | Modelo de lenguaje (LLM) |
| [LangSmith](https://smith.langchain.com/) | Trazabilidad y monitoreo de ejecuciones |
| [Supabase](https://supabase.com/) | Base de datos PostgreSQL (historial de aplicaciones) |
| [DuckDuckGo Search](https://pypi.org/project/langchain-community/) | Búsqueda web sin API key |
| [pypdf](https://pypdf.readthedocs.io/) | Extracción de texto del CV en PDF |
| [Streamlit](https://streamlit.io/) | Frontend de chat interactivo |

---

## 🚀 Instalación y uso

### 1. Clona el repositorio

```bash
git clone https://github.com/tu-usuario/job-hunter-copilot.git
cd job-hunter-copilot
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

### 4. Configura las variables de entorno

Copia `.env.example` y rellena tus credenciales:

```bash
cp .env.example .env
```

```env
# .env
GOOGLE_API_KEY=tu_api_key_de_google_ai_studio
SUPABASE_URL=https://xxxx.supabase.co
SUPABASE_KEY=tu_anon_key_de_supabase
LANGSMITH_API_KEY=tu_api_key_de_langsmith      # opcional
LANGSMITH_PROJECT=botVacantes                   # opcional
LANGSMITH_TRACING=true                          # opcional
```

### 5. Agrega tu CV

Coloca tu CV en PDF en la raíz del proyecto con el nombre `mi_cv.pdf`.

---

## 💻 Modos de uso

### Modo CLI (vacante desde archivo)

```bash
# 1. Pega el texto de la vacante en vacante.txt
# 2. Ejecuta:
python main.py
```

### Modo Chat (Streamlit)

```bash
streamlit run app.py
```

Abre `http://localhost:8501` en tu navegador. Pega la vacante en el chat y conversa con el agente.

---

## 🗄️ Base de datos (Supabase)

El agente consulta y puede guardar en una tabla `historial_aplicaciones` en Supabase:

```sql
create table historial_aplicaciones (
  id uuid primary key default gen_random_uuid(),
  empresa text not null,
  cargo text,
  fecha date default current_date,
  resultado_match text,
  correo_generado text,
  created_at timestamptz default now()
);
```

---

## 📋 Requisitos del sistema

```
Python >= 3.10
```

### `requirements.txt`

```
langchain>=1.3
langchain-google-genai
langchain-community
langgraph
langsmith
supabase
python-dotenv
pypdf
ddgs
streamlit
```

---

## 🔒 Seguridad

Los siguientes archivos **nunca deben subirse al repositorio** (ya están en `.gitignore`):

- `.env` — contiene API keys y credenciales
- `mi_cv.pdf` — información personal
- `vacante.txt` — contenido opcional

---

## 🗺️ Roadmap

- [x] Agente funcional con análisis de vacante
- [x] Consulta de historial en Supabase
- [x] Búsqueda web de la empresa (DuckDuckGo)
- [x] Extracción de CV desde PDF
- [x] Frontend de chat con Streamlit
- [x] Guardar aplicación en BD desde el chat
- [ ] Soporte para múltiples CVs / perfiles
- [ ] Análisis batch de múltiples vacantes
- [ ] Exportar análisis a PDF

---

## 👨‍💻 Autor

**Diego Andrés Navarro Cano**
- LinkedIn: [desarrolladorbackend-automatizaciones](https://www.linkedin.com/in/desarrolladorbackend-automatizaciones/)
- Email: diegonava10232001@gmail.com

---

## 📄 Licencia

MIT
