# Clase 3 – LangChain / LangGraph

Notebooks de la clase:

- `3_LangChain_actualizado.ipynb`
- `desafio_clase3.ipynb`

## Requisitos

- Python 3.10 o superior (`python --version`)
- Git
- Una terminal bash (Git Bash en Windows, Terminal en Linux/macOS)
- Una API key de OpenAI (y opcionalmente Anthropic / LangSmith)

## Paso a paso

### 1. Clonar el repositorio

```bash
git clone https://github.com/marianoGarmendia/icaro_ai_engineering.git
cd icaro_ai_engineering/clase_3
```

### 2. Crear el entorno virtual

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
pip install notebook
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
