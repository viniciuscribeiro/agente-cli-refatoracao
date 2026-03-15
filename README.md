# 🤖 Agente CLI de Refatoração Autónoma

Um mini-agente autónomo construído em Python que utiliza LLMs (Google Gemini) para refatorar, tipar e documentar código fonte de forma automática.

## 🎯 Objetivo
Este projeto foi desenvolvido como um laboratório prático para explorar a **Engenharia de Contexto** e a orquestração de agentes de IA operacionais (IA como desenvolvedor, não apenas como assistente conversacional).

## 🛠️ Como funciona
Através de uma Interface de Linha de Comandos (CLI), o agente lê um arquivo local e utiliza um *System Prompt* rigoroso para garantir que a IA devolva apenas código limpo, sem markdown ou explicações, permitindo que a saída seja salva diretamente no disco.

## 🚀 Como testar

1. Instale as dependências:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

2. Exporte a sua chave de API (Google AI Studio):
   \`\`\`bash
   # Linux/Mac
   export GEMINI_API_KEY="sua_chave_aqui"
   
   # Windows (PowerShell)
   $env:GEMINI_API_KEY="sua_chave_aqui"
   \`\`\`

3. Rode o agente passando um arquivo de código ruim/sem tipagem como alvo:
   \`\`\`bash
   python ai_agent_cli.py meu_codigo_baguncado.js --lang javascript
   \`\`\`
