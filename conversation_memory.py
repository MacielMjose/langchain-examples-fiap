from langchain_openai import OpenAI
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

llm = OpenAI(api_key=api_key)

memory = ConversationBufferMemory()

conversation = [
   {"role": "user", "content": "Qual é o meu nome?"},
   {"role": "assistant", "content": "Desculpe, não sei seu nome. Como você se chama?"}
]

memory.add_messages(conversation)

prompt = """
Você agora tem o contexto da conversa que já ocorreu. Continue a conversa como se estivesse ciente da interação anterior.
"""
response = llm.invoke(prompt + str(memory.buffer))

print("Resposta do modelo:", response)
print("Memória da conversa:", memory.buffer)