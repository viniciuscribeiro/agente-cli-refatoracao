import argparse
import os
from google import genai
from google.genai import types
from typing import Optional

# ==============================================================================
# CLI AGENT: AutoRefactor IA (Versão Atualizada 2026 - google-genai)
# ==============================================================================

def setup_ia_client() -> genai.Client:
    """Configura o cliente da API usando o novo SDK oficial."""
    api_key = os.environ.get("GEMINI_API_KEY")
    # Tenta obter a chave que criámos com o $env
    if not api_key:
        # Fallback caso a variável de ambiente falhe no PowerShell
        api_key = "SUA_CHAVE_AQUI" # Se continuar com erro, pode colar a sua chave diretamente aqui (NÃO RECOMENDADO para o GitHub, mas útil para testar)
        if api_key == "SUA_CHAVE_AQUI":
            print("❌ ERRO: Chave API não encontrada.")
            exit(1)
            
    return genai.Client(api_key=api_key)

def processar_codigo_com_ia(cliente: genai.Client, codigo_original: str, linguagem: str) -> Optional[str]:
    prompt_sistema = f"""
    És um Engenheiro de Software Sénior autónomo. A tua tarefa é receber código em {linguagem} 
    e devolver uma versão melhorada.
    
    Regras estritas:
    1. Adiciona tipagem estática sempre que possível.
    2. Adiciona documentação concisa nas funções.
    3. DEVOLVE APENAS O CÓDIGO FONTE FINAL. Não adiciones formatação markdown (sem ```).
    """

    try:
        print("🤖 A invocar o Agente de IA para análise e refatoração...")
        resposta = cliente.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"Aqui está o código original para refatorar:\n\n{codigo_original}",
            config=types.GenerateContentConfig(
                system_instruction=prompt_sistema,
                temperature=0.2
            )
        )
        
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
    parser.add_argument("--lang", default="python", help="Linguagem do código")
    args = parser.parse_args()

    caminho_ficheiro = args.ficheiro

    if not os.path.exists(caminho_ficheiro):
        print(f"❌ Ficheiro não encontrado: {caminho_ficheiro}")
        print("💡 DICA: Tem a certeza que criou este ficheiro na mesma pasta?")
        return

    cliente = setup_ia_client()

    print(f"📂 A ler o ficheiro: {caminho_ficheiro}")
    with open(caminho_ficheiro, "r", encoding="utf-8") as f:
        codigo_original = f.read()

    codigo_refatorado = processar_codigo_com_ia(cliente, codigo_original, args.lang)

    if codigo_refatorado:
        caminho_saida = f"refatorado_{os.path.basename(caminho_ficheiro)}"
        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write(codigo_refatorado)
        print(f"✅ Sucesso! O Agente IA guardou o código refatorado em: {caminho_saida}")

if __name__ == "__main__":
    main()