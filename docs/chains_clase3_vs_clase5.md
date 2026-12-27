# Chains en LangChain: Clase 3 vs Clase 5

En las dos clases las chains se arman igual, con **LCEL**: se encadenan piezas con `|`.
Lo que cambia son **las piezas**. La Clase 3 solo genera texto con un LLM. La Clase 5 agrega
**retrievers**, que por dentro usan un **modelo de embeddings** y un **vectorstore** (FAISS).

| | Clase 3 | Clase 5 |
|---|---|---|
| Objetivo | Generar texto | Buscar información relevante (y después generar) |
| Piezas típicas | `prompt \| llm \| parser` | `retriever`, `EnsembleRetriever`, `CohereRerank`, `prompt \| llm \| parser \| retriever` |
| Modelos que se llaman | LLM de chat | Modelo de embeddings, LLM de chat (algunas técnicas), Cohere Rerank |
| Salida | `str` (o un objeto Pydantic) | `list[Document]` en la etapa de búsqueda |
| Crear el LLM | `init_chat_model("openai:...")` | `ChatOpenAI(model="gpt-4o-mini")` |
| Chains ya armadas | Ninguna, todo con LCEL | Vienen de `langchain_classic` (`MultiQueryRetriever`, `EnsembleRetriever`, `create_sql_query_chain`) |

---

## 1. Clase 3: chain de generación

```python
chain = prompt | llm | StrOutputParser()
chain.invoke({"edad": 10, "tema": "la gravedad"})
```

### Flujo

```mermaid
flowchart LR
    A["Input<br/>dict {edad, tema}"] --> B["ChatPromptTemplate<br/>arma los mensajes"]
    B --> C["LLM de chat<br/>(gpt / claude)"]
    C --> D["StrOutputParser<br/>AIMessage → str"]
    D --> E["Output<br/>str"]
```

### Secuencia

```mermaid
sequenceDiagram
    actor U as Usuario
    participant P as ChatPromptTemplate
    participant L as LLM de chat
    participant O as StrOutputParser

    U->>P: invoke({"edad": 10, "tema": "la gravedad"})
    P->>L: lista de mensajes (system + human)
    L-->>O: AIMessage
    O-->>U: str
```

Hay **una sola llamada a un modelo**: el LLM de chat.

---

## 2. Clase 5: indexación (se hace una sola vez)

Antes de poder buscar hay que convertir el PDF en vectores. El modelo de embeddings
**no forma parte de la chain**: lo usa FAISS al indexar y al buscar.

```python
documents = PyPDFLoader(PDF_PATH).load()
chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150).split_documents(documents)
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = FAISS.from_documents(chunks, embeddings)
dense_retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
```

```mermaid
flowchart LR
    A["PDF"] --> B["PyPDFLoader<br/>list[Document]"]
    B --> C["RecursiveCharacterTextSplitter<br/>chunks de 1000"]
    C --> D["OpenAIEmbeddings<br/>chunk → vector"]
    D --> E[("FAISS<br/>vectores + chunks")]
    E --> F["as_retriever(k=4)"]
```

---

## 3. Clase 5: búsqueda densa (retriever)

```python
dense_retriever.invoke("¿Qué dice la Resolución 2025-B-04?")
```

### Flujo

```mermaid
flowchart LR
    A["Pregunta<br/>str"] --> B["OpenAIEmbeddings<br/>pregunta → vector"]
    B --> C[("FAISS<br/>similitud de vectores")]
    C --> D["Output<br/>list[Document] (top k)"]
```

### Secuencia

```mermaid
sequenceDiagram
    actor U as Usuario
    participant R as Retriever
    participant E as OpenAIEmbeddings (API)
    participant V as FAISS (local)

    U->>R: invoke("¿Qué dice la Resolución...?")
    R->>E: embed_query(pregunta)
    E-->>R: vector
    R->>V: similarity_search(vector, k=4)
    V-->>R: 4 chunks más parecidos
    R-->>U: list[Document]
```

Se llama al **modelo de embeddings**, no al LLM de chat. FAISS corre localmente
y no llama a ningún servicio externo.

---

## 4. Clase 5: híbrido + reranking

```python
hybrid_k20 = EnsembleRetriever(retrievers=[bm25_retriever_k20, dense_retriever_k20], weights=[0.4, 0.6])
retriever_con_rerank = ContextualCompressionRetriever(base_compressor=CohereRerank(top_n=3), base_retriever=hybrid_k20)
```

```mermaid
flowchart LR
    Q["Pregunta"] --> BM["BM25Retriever<br/>palabras exactas<br/>(sin modelo)"]
    Q --> DE["Dense retriever<br/>embeddings + FAISS"]
    BM --> EN["EnsembleRetriever<br/>RRF, pesos 0.4 / 0.6<br/>top 20"]
    DE --> EN
    EN --> RR["CohereRerank<br/>reordena por relevancia"]
    RR --> OUT["list[Document]<br/>top 3"]
```

```mermaid
sequenceDiagram
    actor U as Usuario
    participant C as ContextualCompressionRetriever
    participant H as EnsembleRetriever
    participant B as BM25
    participant D as Dense (Embeddings + FAISS)
    participant K as Cohere Rerank (API)

    U->>C: invoke(pregunta)
    C->>H: invoke(pregunta)
    H->>B: invoke(pregunta)
    B-->>H: 20 docs
    H->>D: invoke(pregunta)
    D-->>H: 20 docs
    H-->>C: docs fusionados (RRF)
    C->>K: rerank(pregunta, docs)
    K-->>C: docs con relevance_score
    C-->>U: top 3 Documents
```

---

## 5. Clase 5: HyDE (LLM + retriever en la misma chain)

Esta es la chain de la Clase 5 que más se parece a las de la Clase 3. Arranca igual
(`prompt | llm | parser`), pero termina en un retriever.

```python
hyde_chain = hyde_prompt | llm | StrOutputParser() | RunnableLambda(lambda txt: dense_retriever.invoke(txt))
# equivalente, porque el retriever ya es un Runnable:
# hyde_chain = hyde_prompt | llm | StrOutputParser() | dense_retriever
```

### Flujo

```mermaid
flowchart LR
    A["Input<br/>dict {pregunta}"] --> B["hyde_prompt"]
    B --> C["LLM de chat<br/>respuesta hipotética"]
    C --> D["StrOutputParser<br/>str"]
    D --> E["dense_retriever<br/>embeddings + FAISS"]
    E --> F["Output<br/>list[Document]"]

    subgraph S3 ["Igual que en la Clase 3"]
        B
        C
        D
    end
```

### Secuencia

```mermaid
sequenceDiagram
    actor U as Usuario
    participant P as hyde_prompt
    participant L as LLM de chat (API)
    participant O as StrOutputParser
    participant R as dense_retriever
    participant E as OpenAIEmbeddings (API)
    participant V as FAISS

    U->>P: invoke({"pregunta": "¿Qué onda con las faltas?"})
    P->>L: mensajes
    L-->>O: AIMessage (párrafo inventado)
    O->>R: str
    R->>E: embed_query(párrafo)
    E-->>R: vector
    R->>V: similarity_search
    V-->>R: chunks
    R-->>U: list[Document]
```

Multi-Query y Step-Back siguen la misma idea: **primero el LLM reescribe la pregunta y
después el retriever busca**. Multi-Query genera varias versiones de la pregunta y
Step-Back genera una más genérica. En los dos casos se juntan los resultados sin repetidos.

---

## 6. RAG completo: cómo se juntan las dos clases

El paso que cierra el RAG combina las dos clases. La búsqueda de la Clase 5 trae el
contexto, y una chain de la Clase 3 genera la respuesta usando ese contexto.

Así está armado en el notebook de la Clase 5 (celda 39), para comparar un RAG básico con uno avanzado:

```python
def build_chain(retriever):
    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt_rag
        | llm
        | StrOutputParser()
    )

rag_basico = build_chain(dense_retriever)
rag_avanzado = build_chain(retriever_con_rerank)  # hybrid + rerank
```

```mermaid
flowchart LR
    Q["Pregunta"] --> R["Retriever<br/>(Clase 5)"]
    Q --> PT["RunnablePassthrough"]
    R --> FD["format_docs<br/>docs → str"]
    FD --> PR["prompt_rag<br/>{context} + {question}"]
    PT --> PR
    PR --> L["LLM de chat"]
    L --> SP["StrOutputParser"]
    SP --> A["Respuesta<br/>str"]

    subgraph C5 ["Recuperación (Clase 5)"]
        R
        FD
    end
    subgraph C3 ["Generación (Clase 3)"]
        PR
        L
        SP
    end
```

```mermaid
sequenceDiagram
    actor U as Usuario
    participant R as Retriever
    participant E as Embeddings + FAISS
    participant P as prompt_rag
    participant L as LLM de chat
    participant O as StrOutputParser

    U->>R: invoke(pregunta)
    R->>E: buscar chunks similares
    E-->>R: list[Document]
    R->>P: context (str) + question
    P->>L: mensajes con contexto
    L-->>O: AIMessage
    O-->>U: respuesta (str)
```

---

## Resumen

- **Clase 3:** `prompt | llm | parser`. Entra un dict y sale texto. Se llama solo al LLM de chat.
- **Clase 5:** el **retriever** es un Runnable más. Por dentro usa el **modelo de embeddings**
  para convertir la pregunta en un vector y **FAISS** para buscar los chunks parecidos.
  Devuelve `list[Document]`, no texto.
- **`OpenAIEmbeddings` nunca va directo en la chain.** Lo usa el vectorstore al indexar y al buscar.
- **Un RAG completo combina las dos clases:** el retriever trae el contexto y la chain
  `prompt | llm | parser` genera la respuesta.
