from langchain_openai import OpenAI
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

llm = OpenAI(api_key=api_key)

class Pessoa(BaseModel):
   nome: str = Field(..., description="O nome da pessoa")
   idade: int = Field(..., description="A idade da pessoa")
   profissao: str = Field(..., description="A profissão da pessoa")

parser = PydanticOutputParser(pydantic_object=Pessoa)

prompt = """
Formate a seguinte resposta em JSON com os campos em lowercase e sem caracteres especiais:
"Nome: Maria, Idade: 30, Profissão: Engenheira"
Responda no seguinte formato: {"nome": "valor", "idade": valor, "profissao": "valor"}
"""

response = llm.invoke(prompt)

print("Resposta original do LLM:", response)

try:
   parsed_response = parser.parse(response)
   print("Resposta formatada:", parsed_response)
except Exception as e:
   print("Erro ao usar o parser:", e)