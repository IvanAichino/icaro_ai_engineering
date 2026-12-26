# Curso de AI Engineering · ICARO

Repositorio oficial del **curso de AI Engineering de ICARO**. Acá se publica el material práctico de cada clase (notebooks, código y guías), que se va actualizando a medida que avanza el curso.

## Clases

| Clase | Tema | Carpeta | Guía de inicio |
|-------|------|---------|----------------|
| 2 | Prompt Engineering | [`clase_2/`](clase_2/) | [GUIA_INICIO.md](clase_2/GUIA_INICIO.md) · [PDF](clase_2/GUIA_INICIO.pdf) |
| 3 | LangChain / LangGraph | [`clase_3/`](clase_3/) | [README](clase_3/README.md) |
| 4 | RAG: fundamentos | [`clase_4/`](clase_4/) | — |
| 5 | RAG avanzado | [`clase_5/`](clase_5/) | [README](clase_5/README.md) |
| 6 | Agentes ReAct, tools y LangGraph | [`clase_6/`](clase_6/) | [README](clase_6/README.md) |

> Cada clase nueva se agrega como una carpeta propia (`clase_N/`) con su propio README.

## ¿Es tu primera vez con VS Code o Python?

Empezá por la [guía de inicio de la clase 2](clase_2/GUIA_INICIO.md): te lleva paso a paso desde cero (sin nada instalado) hasta tener las celdas del notebook corriendo.

## Cómo usar este repositorio

```bash
git clone https://github.com/marianoGarmendia/icaro_ai_engineering.git   # solo la primera vez
git pull                   # para traer las clases nuevas
```

Cada carpeta de clase es un proyecto independiente con sus dependencias (se instalan con [uv](https://docs.astral.sh/uv/)) y su propio `.env` para las claves de API, que **nunca** se suben al repositorio.
