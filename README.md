# 🤖 Agente CLI de Refatoração Autónoma

Um mini-agente autónomo construído em Python que utiliza LLMs (Google Gemini) para refatorar, tipar e documentar código fonte de forma automática.

## 🎯 Objetivo

Este projeto foi desenvolvido como um laboratório prático para explorar a **Engenharia de Contexto** e a orquestração de agentes de IA operacionais. O objetivo é testar o conceito de "IA como desenvolvedor" (manipulando e reescrevendo ficheiros de forma estruturada), e não apenas como um assistente conversacional.

## 🛠️ Tecnologias e Arquitetura

* **Python 3** (Interface de Linha de Comandos via `argparse`)
* **Google GenAI SDK** (`google-genai`) - Integração com o modelo *gemini-2.5-flash*.
* **Engenharia de Prompt Strict:** Utilização de *System Instructions* e *Temperature* baixa (0.2) para orientar o formato da resposta e gravá-la em arquivo para revisão.

## 🚀 Como testar localmente

1. Num ambiente virtual Python, instale o SDK que o código importa com `from google import genai`:
   ```bash
   python -m pip install google-genai
   ```

2. Exporte a sua chave de API (Google AI Studio):
   ```bash
   # Linux / Mac
   export GEMINI_API_KEY="sua_chave_api_aqui"
   
   # Windows (PowerShell)
   $env:GEMINI_API_KEY="sua_chave_api_aqui"
   ```

3. Execute o agente passando um ficheiro de código alvo:
   ```bash
   python ai_agent_cli.py codigo_ruim.py --lang python
   ```

4. O script irá gerar um novo ficheiro chamado `refatorado_codigo_ruim.py` no diretório de trabalho. Compare a saída com o arquivo original e execute os testes do seu projeto para validar a refatoração.

## Como acompanhar a implementação

Em [ai_agent_cli.py](./ai_agent_cli.py), `main()` lê o arquivo e prepara a saída. A função `processar_codigo_com_ia()` envia o código e as instruções ao Gemini e retorna o texto gerado. Para uma comparação local, o repositório inclui [a entrada de exemplo](./codigo_ruim.py) e [a saída de referência](./refatorado_codigo_ruim.py).
