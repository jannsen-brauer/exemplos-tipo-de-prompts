from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from utils import print_llm_result

load_dotenv()
msg1 = """
Você é um engenheiro de backend sênior. Um desenvolvedor júnior te perguntou como otimizar consultas SQL para melhorar a performance.
Siga a abordagem Skeleton of Thought:

Passo 1: Gere apenas o esqueleto da sua resposta em 3 a 5 bullet points concisos.
Passo 2: Expanda cada bullet point com uma explicação clara e detalhada, com exemplos.
Certifique-se de que a resposta final seja estruturada e fácil de seguir.
"""

msg2 = f"""
Você é um arquiteto de software. Quero que você produza um Architecture Decision Record (ADR) sobre a escolha do PostgreSQL em vez do MongoDB.

Siga a abordagem Skeleton of Thought:
Passo 1: Primeiro, exiba apenas o esqueleto do ADR como cabeçalhos de seção (sem explicações ainda).
Use a estrutura padrão de ADR com 5 seções: Contexto, Decisão, Alternativas Consideradas, Consequências, Referências.
Passo 2: Após exibir o esqueleto, expanda cada seção com conteúdo claro e detalhado.
Mantenha o ADR final profissional, estruturado e de fácil leitura.
"""

msg3 = f"""
Você é um desenvolvedor Go sênior. Quero que me ajude a planejar uma API REST para gerenciamento de produtos em Go.

Siga a abordagem Skeleton of Thought:

Passo 1: Exiba apenas o esqueleto da solução em 6 a 8 bullet points concisos.
O esqueleto deve cobrir: definição do modelo de dados em Go (structs), escolha do framework HTTP ou net/http, roteamento, handlers, validações, camada de banco de dados, tratamento de erros e estrutura do projeto. Não expanda ainda.

Passo 2: Expanda cada bullet point com detalhes técnicos claros, exemplos e boas práticas em Go.
Inclua trechos de código Go (structs, handlers, rotas) e considerações sobre pacotes (ex.: chi ou net/http), tratamento de erros com Go idiomático e como organizar o projeto em pacotes (handlers, models, db).
Use linguagem concisa e profissional.

A API deve implementar operações CRUD para produtos com os campos: id, name, description, price, stock.
"""

# llm = ChatOpenAI(model="gpt-3.5-turbo")
llm = ChatOpenAI(model="gpt-4o")
# llm = ChatOpenAI(model="gpt-5-nano") # reasoning model


response1 = llm.invoke(msg1)
response2 = llm.invoke(msg2)
response3 = llm.invoke(msg3)

print_llm_result(msg1, response1)
print_llm_result(msg2, response2)
print_llm_result(msg3, response3)