# Clase 2: práctica de Prompt Engineering (ICARO)

Boilerplate para la práctica de las slides 44 a 51: notebook `2_Prompt_Engineering.ipynb`.
Las dependencias se manejan con [uv](https://docs.astral.sh/uv/) (`pyproject.toml` + `uv.lock`).

## Setup

```powershell
uv sync                    # crea .venv e instala las dependencias del uv.lock
```

Completá tu clave en `.env` (si no existe, copiá `.env.example`):

```
OPENAI_API_KEY=sk-...
```

## Abrir el notebook

**Jupyter en el navegador:**

```powershell
uv run jupyter notebook 2_Prompt_Engineering.ipynb
```

**VS Code:** abrí el `.ipynb`, elegí **Select Kernel → Python Environments** y seleccioná `.venv\Scripts\python.exe`.

## Agregar dependencias

```powershell
uv add <paquete>
```

## Actividades

1. Descomposición de prompts (Contexto · Tarea · Formato · Restricciones)
2. System prompt y personalidad consistente
3. Few-shot: generador de hashtags
4. Chain-of-Thought en razonamiento lógico
5. Structured Outputs: extracción a JSON
6. Prompt injection y defensas
7. Function Calling

Cada sección tiene celdas `TODO` para completar y una celda markdown para anotar las conclusiones.
