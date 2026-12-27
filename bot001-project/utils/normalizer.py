import unicodedata

def normalizar(texto: str) -> str:
    # Pasa a minúsculas y saca las tildes: "Resumí" -> "resumi"
    sin_tildes = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode()
    return sin_tildes.lower().strip()

cositas = ["resumí?", "Resumí", "RESUMÍ", "resumi", "RESUMI"]

normalizadas = [normalizar(cosa) for cosa in cositas]

print(normalizadas)  # Output: ['resumi', 'resumi', 'resumi', 'resumi', 'resumi']