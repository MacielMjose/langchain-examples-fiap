from langchain.prompts import PromptTemplate
from langchain_openai import OpenAI

template = "Descreva as principais características de um produto chamado {produto}."

llm = OpenAI(temperature=0.7)

prompt = PromptTemplate(template=template, input_variables=["produto"])

prompt_completo = prompt.format(produto="Smartphone X")

resposta = llm.invoke(prompt_completo)
print(resposta)