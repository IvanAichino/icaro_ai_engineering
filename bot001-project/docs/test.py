import inspect
from langchain_community.vectorstores import FAISS

# 1. Ver la firma y documentación oficial (docstring)
#help(FAISS.save_local)

# 2. Ver el código fuente exacto que ejecuta Python
# print('---------------------------------')
# print(inspect.getsource(FAISS.save_local))

help(FAISS.load_local)
print('---------------------------------')
print(inspect.getsource(FAISS.load_local))