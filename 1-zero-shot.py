from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from utils import print_llm_result

load_dotenv()
msg1 = "Qual é a capital do Brasil?"

msg2 = """
Encontre a intenção do usuário no seguinte texto:
Estou procurando um restaurante perto de São Paulo com boa avaliação para comida japonesa.
"""

msg3 = "Qual é a capital do Brasil? Responda apenas com o nome da cidade."



llm = ChatOpenAI(model="gpt-3.5-turbo")
response1 = llm.invoke(msg1)
response2 = llm.invoke(msg2)
response3 = llm.invoke(msg3)

print_llm_result(msg1, response1)
print_llm_result(msg2, response2)
print_llm_result(msg3, response3)