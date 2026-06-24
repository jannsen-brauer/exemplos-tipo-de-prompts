# Exemplos de Tipos de Prompts

Exemplos práticos das principais técnicas de prompt engineering utilizando LangChain e a API da OpenAI.

## Pré-requisitos

- Chave de API da OpenAI
- Python 3.10+ **ou** Docker

## Configuração

Crie um arquivo `.env` na raiz do projeto com sua chave:

```bash
OPENAI_API_KEY=sk-...
```

---

## Como executar

### Opção 1 — Python local

Instale as dependências e execute o script desejado:

```bash
pip install -r requirements.txt
python <nome-do-script>.py
```

### Opção 2 — Docker Compose

Sem necessidade de instalar Python ou dependências localmente. Use a variável `SCRIPT` para indicar qual exemplo executar:

```bash
SCRIPT=0-Role-prompting.py docker compose up
```

Para trocar de exemplo, basta alterar o valor de `SCRIPT`:

```bash
SCRIPT=3-CoT.py docker compose up
```

Se `SCRIPT` não for definido, o padrão é `0-Role-prompting.py`.

---

## Exemplos

### 0 — Role Prompting

Demonstra como a definição de papel (persona) no system prompt altera o estilo e o nível técnico da resposta para a mesma pergunta.

```bash
python 0-Role-prompting.py
```

Dois papéis são comparados: professor universitário técnico vs. estudante do ensino médio, ambos respondendo sobre recursão.

---

### 1 — Zero-Shot

Envia perguntas diretas ao modelo sem nenhum exemplo prévio.

```bash
python 1-zero-shot.py
```

Três variações são testadas: pergunta aberta, extração de intenção de texto e pergunta com restrição de formato na resposta.

---

### 2 — One-Shot e Few-Shot

Demonstra como fornecer 1 ou mais exemplos no prompt (in-context learning) influencia a resposta do modelo.

```bash
python 2-one-few-shot.py
```

Quatro variações são testadas, aumentando progressivamente o número de exemplos para a tarefa de classificação de severidade de log (`INFO`, `WARNING`, `ERROR`).

---

### 3 — Chain of Thought (CoT)

Compara respostas diretas com respostas onde o modelo é instruído a raciocinar passo a passo antes de concluir.

```bash
python 3-CoT.py
```

Dois casos de uso: classificação de severidade de log e contagem de letras em uma palavra. O segundo caso demonstra como o raciocínio explícito corrige erros que o modelo comete ao responder diretamente.

---

### 3.1 — CoT com Self-Consistency

Solicita ao modelo que gere múltiplos caminhos de raciocínio independentes para o mesmo problema e escolha a resposta mais consistente entre eles.

```bash
python 3.1-CoT-Self-consistency.py
```

O exemplo usa o problema clássico de N+1 queries em Go para ilustrar como a consistência entre múltiplos raciocínios aumenta a confiança na resposta final.

---

### 4 — Tree of Thought (ToT)

O modelo explora múltiplos ramos de raciocínio em paralelo, avalia cada um e seleciona o melhor.

```bash
python 4-ToT.py
```

Dois cenários: diagnóstico de latência em API e escolha de arquitetura para processamento de imagens em escala. O script executa apenas o segundo cenário por padrão; para ativar o primeiro, descomente as linhas correspondentes em `4-ToT.py`.

---

### 5 — Skeleton of Thought (SoT)

O modelo gera primeiro o esqueleto (estrutura) da resposta e depois expande cada ponto com detalhes.

```bash
python 5-SoT.py
```

Três exemplos: otimização de SQL, produção de um ADR (Architecture Decision Record) sobre PostgreSQL vs. MongoDB, e planejamento de uma API REST em Go.

---

### 6 — ReAct (Reasoning + Acting)

O modelo alterna entre blocos de raciocínio (`Pensamento:`) e ações concretas (`Ação:`), registrando observações a cada passo antes de concluir.

```bash
python 6-ReAct.py
```

O script executa o exemplo de planejamento de viagem por padrão. Para executar o exemplo de debug de API Go, descomente as linhas correspondentes em `6-ReAct.py`.

---

### 7 — Prompt Chaining

Encadeia múltiplos modelos em pipeline: a saída de um prompt se torna a entrada do próximo.

```bash
python 7-Prompt-channing.py
```

Pipeline de três etapas: extração de JSON schema a partir de uma spec de produto → geração de rotas e handlers Go → criação da mensagem de commit convencional. O resultado é salvo em `prompt_chaining_result.md`.

> **Nota:** se o arquivo `prompt_chaining_result.md` já existir com permissão de root, remova-o antes de executar: `sudo rm prompt_chaining_result.md`

---

### 8 — Least-to-Most Prompting

O modelo decompõe o problema em subproblemas do mais simples ao mais complexo, resolve cada um sequencialmente e combina tudo em um design final.

```bash
python 8-Least-to-most.py
```

O exemplo projeta um serviço de encurtador de URL em Go, incluindo geração de códigos curtos, armazenamento em memória thread-safe, validação, handlers HTTP e considerações de escalabilidade.
