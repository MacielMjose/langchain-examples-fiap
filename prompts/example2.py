from langchain.prompts import PromptTemplate
from langchain_openai import OpenAI

template = """
Extraia as informações abaixo da avaliação de produto fornecida:
- Nome do produto
- Avaliação do cliente
- Tempo de entrega

Avaliação: {avaliacao}
"""

llm = OpenAI(temperature=0.5)

prompt = PromptTemplate(template=template, input_variables=["avaliacao"])

avaliacao_produto = """
Comprei um notebook Dell. Excelente qualidade, mas demorou 10 dias para chegar.
"""

prompt_completo = prompt.format(avaliacao=avaliacao_produto)

resposta = llm.invoke(prompt_completo)
print(resposta)