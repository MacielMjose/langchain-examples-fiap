from langchain_community.document_loaders import NotionDirectoryLoader
from dotenv import load_dotenv
import os

load_dotenv()

notion_diretorio = "id da pagina" 

loader = NotionDirectoryLoader(notion_diretorio)

documentos = loader.load()

print(f"Número de documentos carregados: {len(documentos)}")

for i, documento in enumerate(documentos):
   print(f"\nConteúdo do documento {i + 1}:")
   print(documento.page_content)