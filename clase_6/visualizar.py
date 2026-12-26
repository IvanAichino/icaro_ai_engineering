"""Helpers para visualizar grafos de LangGraph y el camino que recorre un agente.

Uso en un notebook:

    from visualizar import mostrar_grafo, mostrar_camino, amostrar_camino

    mostrar_grafo(agent)                       # cómo está armado: nodos, edges, tools
    result = mostrar_camino(agent, {"messages": [...]})   # qué camino tomó en una corrida
    result = await amostrar_camino(agent, {...})          # idem, para agentes con tools async

Funciona con cualquier grafo compilado: el que devuelve `create_agent` o uno armado a
mano con `StateGraph`. Los diagramas se escriben en Mermaid y se renderizan como PNG con
el servicio público mermaid.ink (necesita internet). Si no hay conexión, se imprime el
código Mermaid para pegarlo en https://mermaid.live.
"""

from __future__ import annotations

import base64
import time
from typing import Any

import requests
from IPython.display import Image, display
from langchain_core.messages import AIMessage, BaseMessage, ToolMessage

__all__ = ["mostrar_grafo", "mostrar_camino", "amostrar_camino"]

_INICIO = "__start__"
_FIN = "__end__"


# ---------------------------------------------------------------------------
# Render
# ---------------------------------------------------------------------------
def _mermaid_a_png(mermaid: str, reintentos: int = 2) -> bytes:
    """Renderiza Mermaid a PNG con https://mermaid.ink.

    Usamos base64 *URL-safe*: el `draw_mermaid_png` de langchain-core usa base64 común,
    y cuando el código contiene una "/" mermaid.ink responde 404.
    """
    codigo = base64.urlsafe_b64encode(mermaid.encode("utf-8")).decode("ascii")
    url = f"https://mermaid.ink/img/{codigo}"
    for intento in range(reintentos + 1):
        try:
            r = requests.get(url, params={"type": "png", "bgColor": "!white"}, timeout=20)
            if r.ok and r.headers.get("content-type", "").startswith("image/"):
                return r.content
            error = f"mermaid.ink respondió {r.status_code}"
        except requests.RequestException as exc:
            error = f"{type(exc).__name__}: {exc}"
        if intento < reintentos:
            time.sleep(1.5)
    raise RuntimeError(error)


def _render(mermaid: str) -> None:
    """Muestra un diagrama Mermaid como PNG; si falla, imprime el código fuente."""
    try:
        display(Image(_mermaid_a_png(mermaid)))
    except Exception as exc:  # sin internet, mermaid.ink caído, etc.
        print(f"(No se pudo renderizar el PNG: {exc})")
        print("Pegá este código en https://mermaid.live para verlo:\n")
        print(mermaid)


def _limpiar(texto: Any, max_chars: int) -> str:
    """Deja un texto apto para una etiqueta Mermaid: una línea, sin caracteres especiales."""
    s = " ".join(str(texto).split())
    for viejo, nuevo in ((";", ","), ("#", "nro "), ("<", "‹"), (">", "›"), ('"', "'")):
        s = s.replace(viejo, nuevo)
    return s if len(s) <= max_chars else s[: max_chars - 1] + "…"


# ---------------------------------------------------------------------------
# 1) Estructura del grafo
# ---------------------------------------------------------------------------
def _tools_por_nodo(graph) -> dict[str, list[str]]:
    """Busca nodos ToolNode y devuelve {nombre_nodo: [nombres de tools]}."""
    encontrados: dict[str, list[str]] = {}
    for nombre, nodo in getattr(graph, "nodes", {}).items():
        runnable = getattr(nodo, "bound", nodo)
        tools = getattr(runnable, "tools_by_name", None)
        if tools:
            encontrados[nombre] = list(tools)
    return encontrados


def mostrar_grafo(graph, xray: bool = False, ascii: bool = False) -> str:
    """Muestra cómo está compuesto un grafo compilado: nodos, edges y tools.

    Args:
        graph: grafo compilado (`create_agent(...)` o `StateGraph(...).compile()`).
        xray: si es True, expande subgrafos internos.
        ascii: si es True, además dibuja el grafo en ASCII (no necesita internet).

    Returns:
        El código Mermaid del grafo (útil para pegarlo en mermaid.live o en un README).
    """
    g = graph.get_graph(xray=xray)

    print("Nodos:")
    for nodo_id in g.nodes:
        if nodo_id in (_INICIO, _FIN):
            continue
        print(f"  • {nodo_id}")

    print("\nEdges  (──► fijo   ┄┄► condicional: lo decide una función de routing)")
    ancho = max((len(e.source) for e in g.edges), default=0)
    for e in g.edges:
        flecha = "┄┄►" if e.conditional else "──►"
        etiqueta = f"   [{e.data}]" if e.data else ""
        print(f"  {e.source:>{ancho}} {flecha} {e.target}{etiqueta}")

    tools = _tools_por_nodo(graph)
    if tools:
        print("\nTools:")
        for nodo, nombres in tools.items():
            print(f"  {nodo}: {', '.join(nombres)}")

    mermaid = g.draw_mermaid()
    _render(mermaid)

    if ascii:
        try:
            print(g.draw_ascii())
        except ImportError:
            print("Para el dibujo ASCII instalá grandalf:  pip install grandalf")

    return mermaid


# ---------------------------------------------------------------------------
# 2) Camino que tomó una corrida
# ---------------------------------------------------------------------------
def _mensajes(update: Any) -> list[BaseMessage]:
    if not isinstance(update, dict):
        return []
    msgs = update.get("messages", [])
    if not isinstance(msgs, list):
        msgs = [msgs]
    return [m for m in msgs if isinstance(m, BaseMessage)]


def _describir(msg: BaseMessage, max_chars: int) -> tuple[str, bool]:
    """Devuelve (descripción, es_respuesta_final)."""
    if isinstance(msg, AIMessage) and msg.tool_calls:
        llamadas = ", ".join(f"{tc['name']}({tc['args']})" for tc in msg.tool_calls)
        return f"llama a {_limpiar(llamadas, max_chars)}", False
    if isinstance(msg, ToolMessage):
        estado = " [ERROR]" if getattr(msg, "status", None) == "error" else ""
        return f"{msg.name or 'tool'}{estado} devolvió: {_limpiar(msg.content, max_chars)}", False
    if isinstance(msg, AIMessage):
        return f"respuesta final: {_limpiar(msg.text, max_chars)}", True
    return f"{type(msg).__name__}: {_limpiar(msg.content, max_chars)}", False


class _Recorrido:
    """Acumula los pasos de una corrida y arma la traza y los diagramas."""

    def __init__(self, inputs: dict, max_chars: int):
        self.max_chars = max_chars
        self.pasos: list[tuple[str, list[str], bool]] = []  # (nodo, descripciones, final)
        self.estado_final: Any = None
        self.quien = "Usuario"
        primero = _mensajes(inputs)
        msgs = inputs.get("messages", []) if isinstance(inputs, dict) else []
        if primero:
            contenido = primero[-1].content
        elif msgs and isinstance(msgs[-1], dict):
            contenido = msgs[-1].get("content", "")
        else:  # grafo sin mensajes: mostramos el estado inicial
            contenido, self.quien = inputs, "Entrada"
        self.pregunta = _limpiar(contenido, max_chars)

    def agregar(self, modo: str, chunk: Any) -> None:
        if modo == "values":
            self.estado_final = chunk
            return
        for nodo, update in chunk.items():
            descripciones, final = [], False
            for msg in _mensajes(update):
                texto, es_final = _describir(msg, self.max_chars)
                descripciones.append(texto)
                final = final or es_final
            descripciones = descripciones or ["actualiza el estado"]
            # Las tool calls en paralelo llegan como updates separados del mismo nodo:
            # las juntamos en un solo paso.
            if self.pasos and self.pasos[-1][0] == nodo and not self.pasos[-1][2]:
                _, previas, _ = self.pasos.pop()
                descripciones = previas + descripciones
            self.pasos.append((nodo, descripciones, final))

    # -- salida -------------------------------------------------------------
    def imprimir(self) -> None:
        print(f"{self.quien}: {self.pregunta}\n")
        for i, (nodo, descripciones, _) in enumerate(self.pasos, 1):
            print(f"Paso {i} · nodo '{nodo}'")
            for d in descripciones:
                print(f"    → {d}")
        visitados = " → ".join(["START", *(n for n, _, _ in self.pasos), "END"])
        print(f"\nCamino: {visitados}   ({len(self.pasos)} pasos)")

    def secuencia(self) -> str:
        nodos = list(dict.fromkeys(n for n, _, _ in self.pasos))
        alias = {n: f"n{i}" for i, n in enumerate(nodos)}
        lineas = ["sequenceDiagram", f"  actor U as {self.quien}"]
        lineas += [f"  participant {alias[n]} as {n}" for n in nodos]
        anterior = "U"
        etiqueta = self.pregunta
        for i, (nodo, descripciones, final) in enumerate(self.pasos, 1):
            actual = alias[nodo]
            lineas.append(f"  {anterior}->>{actual}: {i}. {etiqueta}")
            if final:
                lineas.append(f"  {actual}-->>U: {descripciones[-1]}")
                anterior = None
                break
            etiqueta = "<br/>".join(descripciones)
            anterior = actual
        if anterior and anterior != "U":
            lineas.append(f"  {anterior}-->>U: fin. {etiqueta}")
        return "\n".join(lineas)

    def grafo_resaltado(self, graph) -> str:
        base = graph.get_graph().draw_mermaid()
        visitados = list(dict.fromkeys(n for n, _, _ in self.pasos))
        if not visitados:
            return base
        conteo = {n: sum(1 for p, _, _ in self.pasos if p == n) for n in visitados}
        extra = ["\tclassDef visitado fill:#fde68a,stroke:#b45309,stroke-width:3px"]
        extra.append(f"\tclass {','.join(visitados)} visitado")
        texto = base.rstrip() + "\n" + "\n".join(extra) + "\n"
        print("Veces que se ejecutó cada nodo: " + ", ".join(f"{n}={c}" for n, c in conteo.items()))
        return texto


def _mostrar(rec: _Recorrido, graph, vista: str) -> None:
    rec.imprimir()
    if vista in ("ambos", "grafo"):
        _render(rec.grafo_resaltado(graph))
    if vista in ("ambos", "secuencia"):
        _render(rec.secuencia())


def mostrar_camino(
    graph,
    inputs: dict,
    config: dict | None = None,
    vista: str = "ambos",
    max_chars: int = 70,
) -> Any:
    """Ejecuta el grafo y muestra el camino que tomó, paso a paso.

    Imprime una traza en texto y dibuja:
      - "grafo": el grafo con los nodos visitados resaltados,
      - "secuencia": un diagrama de secuencia Usuario → nodos → tools → respuesta.

    Args:
        graph: grafo compilado.
        inputs: el input del grafo, ej. {"messages": [{"role": "user", "content": "..."}]}.
        config: config de LangGraph, ej. {"recursion_limit": 10}.
        vista: "ambos" (default), "grafo", "secuencia" o "texto".
        max_chars: largo máximo de cada etiqueta.

    Returns:
        El estado final del grafo (lo mismo que devolvería `graph.invoke(...)`).
    """
    rec = _Recorrido(inputs, max_chars)
    try:
        for modo, chunk in graph.stream(inputs, config=config, stream_mode=["updates", "values"]):
            rec.agregar(modo, chunk)
    finally:  # si la corrida falla (ej. GraphRecursionError) igual mostramos lo que pasó
        _mostrar(rec, graph, vista)
    return rec.estado_final


async def amostrar_camino(
    graph,
    inputs: dict,
    config: dict | None = None,
    vista: str = "ambos",
    max_chars: int = 70,
) -> Any:
    """Versión async de `mostrar_camino` (para agentes con tools async). Usar con `await`."""
    rec = _Recorrido(inputs, max_chars)
    try:
        async for modo, chunk in graph.astream(inputs, config=config, stream_mode=["updates", "values"]):
            rec.agregar(modo, chunk)
    finally:
        _mostrar(rec, graph, vista)
    return rec.estado_final
