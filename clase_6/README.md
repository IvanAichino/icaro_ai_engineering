# Clase 6 – Agentes ReAct y herramientas

Notebooks de la clase:

- `6_Agentes_ReAct.ipynb`: tools con `@tool` y Pydantic, `create_agent`, streaming, visualización del grafo y del camino del agente, Tavily, calculadora segura, control del bucle (`recursion_limit`, errores accionables, timeouts) y producción (sandbox Pyodide, validación, LangSmith).
- `6b_LangGraph_StateGraph.ipynb`: el agente por dentro. Un grafo mínimo sin LLM y el mismo agente ReAct armado a mano con `StateGraph`, nodos, edges y edges condicionales.
- `visualizar.py`: funciones para dibujar grafos de LangGraph (`mostrar_grafo`) y el recorrido de una ejecución (`mostrar_camino`, `amostrar_camino`).

## Requisitos

- Python 3.11 o superior (recomendado 3.12)
- Una API key de OpenAI y una de Tavily
- Opcional, para el sandbox del Bloque 7: [Deno](https://docs.deno.com/runtime/getting_started/installation/)
- Conexión a internet para dibujar los diagramas (se renderizan con mermaid.ink)

## Dónde conseguir las API keys

| Proveedor | ¿Obligatoria? | Dónde se crea |
|---|---|---|
| OpenAI | Sí | <https://platform.openai.com/api-keys> |
| Tavily | Sí para el Bloque 5 (web search); el resto funciona sin ella | <https://app.tavily.com> (free tier: 1.000 búsquedas/mes) |
| LangSmith | No (Bloque 7.3) | <https://smith.langchain.com> |

## Paso a paso

Igual que en la [clase 5](../clase_5/README.md), dentro de `clase_6`:

```bash
uv venv --python 3.12
source .venv/Scripts/activate      # Linux / macOS: source .venv/bin/activate
uv pip install -r requirements.txt
python -m ipykernel install --user --name clase6-icaro --display-name "Python (clase6-icaro)"
cp .env.example .env               # y completá las claves
```

Sin `uv`: `python -m venv .venv`, activar y `pip install -r requirements.txt`.

Abrí los notebooks y elegí el kernel **Python (clase6-icaro)**.

## Visualizar grafos y caminos

```python
from visualizar import mostrar_grafo, mostrar_camino

mostrar_grafo(agent)                  # nodos, edges (fijos y condicionales) y tools
result = mostrar_camino(agent, {"messages": [{"role": "user", "content": "¿Clima en Córdoba?"}]})
```

`mostrar_camino` ejecuta el agente, imprime la traza paso a paso, dibuja el grafo con los nodos visitados resaltados y un diagrama de secuencia (Usuario → model → tools → respuesta). Devuelve el estado final, igual que `invoke`. Para agentes con tools async usá `await amostrar_camino(...)`.

Sin internet se imprime el código Mermaid: pegalo en <https://mermaid.live>. `mostrar_grafo(agent, ascii=True)` además dibuja el grafo en ASCII.

## Problemas frecuentes

| Problema | Solución |
|---|---|
| `TAVILY_API_KEY no detectada` | Los agentes funcionan igual, sin búsqueda web. Cargá la clave en `.env` y reiniciá el kernel. |
| `AuthenticationError` / key inválida o vencida | Revisá que `.env` esté en `clase_6`, sin espacios ni comillas, y que la clave no haya expirado. |
| `ImportError: PyodideSandboxTool` | Esa clase solo existe en `langchain-sandbox` 0.0.6, incompatible con LangChain v1. Usá `langchain-sandbox==0.0.3` (el notebook arma la tool a mano). |
| `Falta Deno` en el Bloque 7 | Instalá Deno y reiniciá la terminal y el kernel. |
| El agente se corta con la excepción de una tool | En LangChain v1 las excepciones de las tools cortan el agente. Devolvé un string con el error o usá `ToolErrorMiddleware` (Bloque 6). |
| `DeprecationWarning: langchain-experimental` | Es esperado: `PythonREPLTool` se usa solo como ejemplo de lo que NO hay que hacer. |
