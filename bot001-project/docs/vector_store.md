```mermaid
flowchart TD
    A["Ejecutás main.py"] --> B{"¿Existe faiss_index/?"}

    subgraph CREAR["Solo la primera vez"]
        C["PDF"] --> D["Dividir en chunks"]
        D --> E["Modelo de embeddings (OpenAI)<br/>convierte TODOS los chunks"]
        E --> F["FAISS.from_documents<br/>arma el vectorstore"]
        F --> G["save_local"]
    end

    subgraph CARGAR["Ejecuciones siguientes"]
        H["load_local<br/>no llama a OpenAI"]
    end

    DISCO[("faiss_index/<br/>index.faiss: vectores<br/>index.pkl: textos e IDs")]

    B -- No --> C
    B -- Sí --> H
    G -. escribe .-> DISCO
    DISCO -. lee .-> H

    G --> V["vectorstore en memoria"]
    H --> V

    subgraph CONSULTA["En cada invoke"]
        P["Pregunta"] --> Q["Modelo de embeddings (OpenAI)<br/>convierte SOLO la pregunta"]
        Q --> R["FAISS busca los 4 vectores<br/>más cercanos"]
        R --> S["Devuelve los 4 Documents"]
    end

    V --> R

    classDef openai fill:#ffe0b2,stroke:#e65100,color:#000
    classDef disco fill:#bbdefb,stroke:#0d47a1,color:#000
    class E,Q openai
    class DISCO disco
```