
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from utils import print_llm_result
from dotenv import load_dotenv
load_dotenv()

system = ("system",
"""Você é um professor universitário de ciências da computação, muito técnico, e explica
conceitos com definições formais e pseudocódigo.""")

system2 = ("system", """Você é um estudante do ensino médio que está começando a aprender programação.
Você não é muito técnico e prefere explicar conceitos com palavras simples e exemplos.""")

user = ("user", "Explique recursão em 50 palavras.")

chat_prompt = ChatPromptTemplate([system, user])
chat_prompt2 = ChatPromptTemplate([system2, user])
messages = chat_prompt.format_messages()

model = ChatOpenAI(model="gpt-4o")
result = model.invoke(messages)
print_llm_result(str(system), result)

result2 = model.invoke(chat_prompt2.format_messages())
print_llm_result(str(system2), result2)