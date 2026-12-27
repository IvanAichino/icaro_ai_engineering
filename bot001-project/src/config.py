import os
from dotenv import load_dotenv

load_dotenv()

# Las claves se leen del archivo .env de esta carpeta (copiá .env.example y completalo).
# No pegues claves en el notebook.

config = {
    "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
    "COHERE_API_KEY": os.getenv("COHERE_API_KEY"),
}

def load_env() -> None:
    keyNames = config.keys()
    for keyName in keyNames:
        if not config[keyName]:
            raise ValueError(f"{keyName} no configurado")
    print("OpenAI + Cohere keys detectadas OK")