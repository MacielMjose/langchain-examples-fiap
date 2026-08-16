from langchain_openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

llm = OpenAI(api_key=api_key)

def primeira_etapa(input_text):
   prompt = f"Analise o seguinte texto: {input_text}"
   return llm.invoke(prompt)

def segunda_etapa(analisado):
   prompt = f"Agora resuma a análise: {analisado}"
   return llm.invoke(prompt)

def executar_cadeia(input_text):
   analise = primeira_etapa(input_text)
   print("Análise:", analise)
  
   resumo = segunda_etapa(analise)
   return resumo

resultado = executar_cadeia("Os impactos da IA na sociedade moderna.")

print("Resultado final:", resultado)