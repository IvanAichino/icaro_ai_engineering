from src.config import load_env
from rag.retrieval.ensemble_retrieval import get_hybrid_retriever


def main():
    #load_env()

    hybrid_retriever = get_hybrid_retriever()

    print(hybrid_retriever)

    pregunta_codigo = "¿Qué dice la Resolución 2025-B-04?"

    print("=== HYBRID (BM25 + densa con RRF) ===")
    for i, d in enumerate(hybrid_retriever.invoke(pregunta_codigo), 1):
        titulo = d.page_content.split("\n")[0][:60]
        print(f"  {i}. {titulo}")

if __name__ == "__main__":
    main()