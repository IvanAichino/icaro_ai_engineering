# Clase 3 – LangChain / LangGraph

Notebooks de la clase:

- `3_LangChain_actualizado.ipynb`
- `desafio_clase3.ipynb`

## Requisitos

- Python 3.10 o superior (`python --version`)
- Git
- Una terminal bash (Git Bash en Windows, Terminal en Linux/macOS)
- Una API key de OpenAI (y opcionalmente Anthropic / LangSmith)

## Dónde conseguir las API keys

| Proveedor | ¿Obligatoria? | Dónde se crea |
|---|---|---|
| OpenAI | Sí | <https://platform.openai.com/api-keys> |
| Anthropic | No | <https://platform.claude.com/settings/keys> |

1. Creá una cuenta (o iniciá sesión) en la página del proveedor.
2. Entrá al link de la tabla y hacé clic en *Create new secret key* (OpenAI) o *Create Key* (Anthropic).
3. Copiá la clave en el momento: después no se vuelve a mostrar completa.
4. Pegala en tu archivo `.env` (paso 6).

> El uso de la API se cobra aparte de las suscripciones a ChatGPT o Claude. Si la clave responde con un error de cuota o saldo, cargá crédito en la sección *Billing* de la plataforma.
>
> La clave es personal: no la compartas, no la pegues en un notebook y no la subas a git.

## Paso a paso

### 1. Clonar el repositorio

```bash
git clone https://github.com/marianoGarmendia/icaro_ai_engineering.git
cd icaro_ai_engineering/clase_3
```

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

Cerrá y volvé a abrir la terminal, y dentro de `clase_3`:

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

Esto hace que los notebooks corran dentro de este entorno:

```bash
python -m ipykernel install --user --name clase3-icaro --display-name "Python (clase3-icaro)"
```

### 6. Configurar las API keys

Creá un archivo `.env` en la carpeta `clase_3` (ya está en `.gitignore`, no se sube a git):

```bash
cat > .env << 'EOF'
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=
LANGSMITH_API_KEY=
EOF
```

Reemplazá `sk-...` por tu clave real. Las otras son opcionales.

### 7. Abrir los notebooks

**VS Code:** abrí la carpeta (`code .`), abrí un `.ipynb`, hacé clic en *Select Kernel* (arriba a la derecha) y elegí **Python (clase3-icaro)**.

**Jupyter en el navegador:**

```bash
pip install notebook      # con uv: uv pip install notebook
jupyter notebook
```

Luego, dentro del notebook: *Kernel → Change kernel → Python (clase3-icaro)*.

## Uso diario

Cada vez que abras una terminal nueva, activá el entorno antes de trabajar (paso 3). Para salir del entorno:

```bash
deactivate
```

## Problemas frecuentes

| Problema | Solución |
|---|---|
| `ModuleNotFoundError` en el notebook | El kernel elegido no es `Python (clase3-icaro)`. Cambialo y reiniciá el kernel. |
| El kernel no aparece en VS Code | Recargá la ventana (`Ctrl+Shift+P` → *Reload Window*). |
| `AuthenticationError` / key inválida | Revisá que `.env` esté en `clase_3` y que la clave no tenga espacios ni comillas. |
| `source: no such file` al activar | En Git Bash de Windows la ruta es `.venv/Scripts/activate` (no `bin`). |
| PowerShell bloquea la activación | Usá Git Bash, o ejecutá `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
