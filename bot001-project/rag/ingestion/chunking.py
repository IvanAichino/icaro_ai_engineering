# Cargamos, splitteamos e indexamos — IGUAL que en Clase 4
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

chunk_options_defaults = {
    "chunk_size": 1000,
    "chunk_overlap": 150
}
def chunk(documents:list[Document], options:dict = chunk_options_defaults) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=options["chunk_size"], 
        chunk_overlap=options["chunk_overlap"]
    )
    chunks = splitter.split_documents(documents)

    return chunks
    
