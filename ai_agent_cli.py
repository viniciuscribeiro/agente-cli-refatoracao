import argparse
import os
import google.generativeai as genai
from typing import Optional

# ==============================================================================
# CLI AGENT: AutoRefactor IA
# Um mini-agente autónomo que lê código fonte local, aplica engenharia de contexto
# e utiliza LLMs para refatorar, tipar e documentar o código de forma autónoma.
# ==============================================================================

def setup_ia_client() -> None:
    """Configura o cliente da API. Requer a variável de ambiente GEMINI_API_KEY."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("❌ ERRO: A variável de ambiente GEMINI_API_KEY não está configurada.")
        print("Obtenha uma chave gratuita em: https://aistudio.google.com/")
        exit(1)
    genai.configure(api_key=api_key)

def processar_codigo_com_ia(codigo_original: str, linguagem: str) -> Optional[str]:
    """
    Envia o código para o LLM com um System Prompt focado em Engenharia de Software.
    """
    # ENGENHARIA DE CONTEXTO (System Prompting)
    prompt_sistema = f"""
    És um Engenheiro de Software Sénior autónomo. A tua tarefa é receber código em {linguagem} 
    e devolver uma versão melhorada.
    
    Regras estritas:
    1. Adiciona tipagem estática (Type Hints/TypeScript) sempre que possível.
    2. Adiciona documentação concisa nas funções (Docstrings/JSDoc).
    3. Otimiza a complexidade ciclomática se vires oportunidade.
    4. DEVOLVE APENAS O CÓDIGO FONTE FINAL. Não adiciones saudações, nem explicações, 
       nem formatação markdown (sem ```python). Apenas o código puro, para que eu possa 
       guardá-lo diretamente num ficheiro.
    """

    prompt_usuario = f"Aqui está o código original para refatorar:\n\n{codigo_original}"

    try:
        print("🤖 A invocar o Agente de IA para análise e refatoração...")
        # Utiliza o modelo flash, ideal para tarefas rápidas de código
        modelo = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=prompt_sistema
        )
        resposta = modelo.generate_content(prompt_usuario)
        
        # Limpa possível formatação markdown residual que o LLM possa enviar
        codigo_limpo = resposta.text.strip()
        if codigo_limpo.startswith("```"):
            codigo_limpo = "\n".join(codigo_limpo.split("\n")[1:-1])
            
        return codigo_limpo
    except Exception as e:
        print(f"❌ Erro ao comunicar com a IA: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="Agente autónomo de refatoração de código via IA.")
    parser.add_argument("ficheiro", help="Caminho para o ficheiro de código a refatorar")
    parser.add_argument("--lang", default="python", help="Linguagem do código (ex: python, javascript, typescript)")
    args = parser.parse_args()

    caminho_ficheiro = args.ficheiro

    if not os.path.exists(caminho_ficheiro):
        print(f"❌ Ficheiro não encontrado: {caminho_ficheiro}")
        return

    setup_ia_client()

    print(f"📂 A ler o ficheiro: {caminho_ficheiro}")
    with open(caminho_ficheiro, "r", encoding="utf-8") as f:
        codigo_original = f.read()

    codigo_refatorado = processar_codigo_com_ia(codigo_original, args.lang)

    if codigo_refatorado:
        caminho_saida = f"refatorado_{os.path.basename(caminho_ficheiro)}"
        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write(codigo_refatorado)
        print(f"✅ Sucesso! O Agente IA guardou o código refatorado em: {caminho_saida}")

if __name__ == "__main__":
    main()