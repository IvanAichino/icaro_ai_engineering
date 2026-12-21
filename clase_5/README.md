# Clase 5 – RAG Avanzado

Notebook de la clase:

- `5_RAG_Avanzado.ipynb`: hybrid search (BM25 + denso), reranking con Cohere, query transformations (HyDE, Multi-Query, Step-Back), Parent Document Retriever, Text-to-SQL y evaluación con RAGAS.

## Requisitos

- Python 3.11 o superior (`python --version`); recomendado 3.12
- Git
- Una terminal bash (Git Bash en Windows, Terminal en Linux/macOS)
- Una API key de OpenAI y una de Cohere

## Dónde conseguir las API keys

| Proveedor | ¿Obligatoria? | Dónde se crea |
|---|---|---|
| OpenAI | Sí | <https://platform.openai.com/api-keys> |
| Cohere | Sí (Bloque 3 y evaluación) | <https://dashboard.cohere.com/api-keys> |

1. Creá una cuenta (o iniciá sesión) en la página del proveedor.
2. Entrá al link de la tabla y generá una clave nueva. En Cohere la *Trial key* es gratuita y alcanza para la clase.
3. Copiá la clave en el momento: después no se vuelve a mostrar completa.
4. Pegala en tu archivo `.env` (paso 6).

> El uso de la API de OpenAI se cobra aparte de la suscripción a ChatGPT. Si la clave responde con un error de cuota o saldo, cargá crédito en la sección *Billing* de la plataforma.
>
> La clave es personal: no la compartas, no la pegues en un notebook y no la subas a git.

## Paso a paso

### 1. Clonar el repositorio

```bash
git clone https://github.com/marianoGarmendia/icaro_ai_engineering.git
cd icaro_ai_engineering/clase_5
```

Si ya lo tenías clonado, alcanza con `git pull` y `cd clase_5`.

### 2. Crear el entorno virtual

Podés usar `pip` (pasos 2 a 4) o, si lo tenés disponible, [`uv`](https://docs.astral.sh/uv/), que es bastante más rápido.

#### Opción A: con `uv`

Instalación de `uv` (solo la primera vez):

```bash
# Windows (Git Bash)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux / macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Cerrá y volvé a abrir la terminal, y dentro de `clase_5`:

```bash
uv venv --python 3.12
source .venv/Scripts/activate      # Linux / macOS: source .venv/bin/activate
uv pip install -r requirements.txt
```

Listo: seguí directamente en el paso 5.

#### Opción B: con `pip`

```bash
python -m venv .venv
```

> En Linux/macOS, si `python` no existe, usá `python3`.

### 3. Activar el entorno virtual

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Si funcionó, el prompt muestra `(.venv)` al comienzo.

### 4. Instalar las dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Registrar el kernel de Jupyter

Esto hace que el notebook corra dentro de este entorno:

```bash
python -m ipykernel install --user --name clase5-icaro --display-name "Python (clase5-icaro)"
```

### 6. Configurar las API keys

Copiá el archivo de ejemplo (el `.env` ya está en `.gitignore`, no se sube a git):

```bash
cp .env.example .env
```

Abrí `.env` y completá tus claves:

```
OPENAI_API_KEY=sk-...
COHERE_API_KEY=...
```

### 7. Abrir el notebook

**VS Code:** abrí la carpeta (`code .`), abrí `5_RAG_Avanzado.ipynb`, hacé clic en *Select Kernel* (arriba a la derecha) y elegí **Python (clase5-icaro)**.

**Jupyter en el navegador:**

```bash
pip install notebook      # con uv: uv pip install notebook
jupyter notebook
```

Luego, dentro del notebook: *Kernel → Change kernel → Python (clase5-icaro)*.

> Al correrlo, el notebook genera `manual_avanzado.pdf` (el corpus de ejemplo) y `escuela.db` (la base SQLite del Bloque 6) en esta carpeta.

## Uso diario

Cada vez que abras una terminal nueva, activá el entorno antes de trabajar (paso 3). Para salir del entorno:

```bash
deactivate
```

## Problemas frecuentes

| Problema | Solución |
|---|---|
| `ModuleNotFoundError` en el notebook | El kernel elegido no es `Python (clase5-icaro)`. Cambialo y reiniciá el kernel. |
| `ModuleNotFoundError: langchain.retrievers` | Estás usando un notebook viejo: en LangChain 1.x esos imports van desde `langchain_classic`. Hacé `git pull`. |
| El kernel no aparece en VS Code | Recargá la ventana (`Ctrl+Shift+P` → *Reload Window*). |
| `AuthenticationError` / key inválida | Revisá que `.env` esté en `clase_5` y que la clave no tenga espacios ni comillas. |
| `COHERE_API_KEY no detectada` | Falta la clave de Cohere en `.env`; el Bloque 3 (reranking) no va a funcionar sin ella. |
| `source: no such file` al activar | En Git Bash de Windows la ruta es `.venv/Scripts/activate` (no `bin`). |
| PowerShell bloquea la activación | Usá Git Bash, o ejecutá `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
