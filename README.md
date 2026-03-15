# 🤖 Agente CLI de Refatoração Autónoma

Um mini-agente autónomo construído em Python que utiliza LLMs (Google Gemini) para refatorar, tipar e documentar código fonte de forma automática.

## 🎯 Objetivo

Este projeto foi desenvolvido como um laboratório prático para explorar a **Engenharia de Contexto** e a orquestração de agentes de IA operacionais. O objetivo é testar o conceito de "IA como desenvolvedor" (manipulando e reescrevendo ficheiros de forma estruturada), e não apenas como um assistente conversacional.

## 🛠️ Tecnologias e Arquitetura

* **Python 3** (Interface de Linha de Comandos via `argparse`)
* **Google GenAI SDK** (`google-genai`) - Integração com o modelo *gemini-2.5-flash*.
* **Engenharia de Prompt Strict:** Utilização de *System Instructions* e *Temperature* baixa (0.2) para garantir que a IA devolva estritamente código limpo, sem markdown ou alucinações de texto, permitindo o *I/O* direto em disco.

## 🚀 Como testar localmente

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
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

4. O script irá gerar um novo ficheiro chamado `refatorado_codigo_ruim.py` na mesma diretoria, contendo o código tipado e documentado!