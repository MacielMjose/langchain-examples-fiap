from langchain.prompts import PromptTemplate
from langchain_openai import OpenAI

template = """Resuma o texto a seguir em 3 frases:

Texto: {texto}"""

llm = OpenAI(temperature=0.3)

prompt = PromptTemplate(template=template, input_variables=["texto"])

texto_longo = """
A inteligência artificial está transformando diversas indústrias. Na saúde, ela está melhorando diagnósticos, enquanto no setor de transportes está otimizando rotas e aumentando a eficiência. No entanto, desafios éticos e regulatórios continuam a surgir, principalmente em relação à privacidade e ao uso de dados sensíveis.
"""

prompt_completo = prompt.format(texto=texto_longo)

resposta = llm.invoke(prompt_completo)
print(resposta)