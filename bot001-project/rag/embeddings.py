from langchain_openai import OpenAIEmbeddings

def get_embeddings(model:str = "text-embedding-3-small") -> OpenAIEmbeddings:
    embeddings = OpenAIEmbeddings(model=model)
    return embeddings