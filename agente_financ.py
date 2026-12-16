import os
import socket
from datetime import date
from dotenv import load_dotenv
from groq import BadRequestError
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo 
from phi.tools.yfinance import YFinanceTools

# Verificacao antes de carregar variaveis de ambiente:
if os.path.exists('.env'):
    load_dotenv()
    print("Variáveis de ambiente carregadas")
else:
    print("Arquivo .env não encontrado")

# Funcao para verificar conexao com a internet:
def verifica_conexao():
        try:
            socket.create_connection(("www.google.com", 80), timeout=5)
            print("Conexão com a internet verificada")
            return True
        except OSError:
            print("Sem conexão com a internet")
            return False

MODELO = "openai/gpt-oss-120b"
IDIOMA = "Português do Brasil"

# Funcao para criar agentes reaproveitando modelo e idioma padrao:
def cria_modelo(nome=None, tools=None, instrucoes=None, **kwargs):
    return Agent(name=nome,
                 model=Groq(id=MODELO),
                 tools=tools or [],
                 show_tool_calls=True,
                 markdown=True,
                 instructions=(instrucoes or []) + [f"Gere os resultados com o idioma {IDIOMA}"],
                 **kwargs)

def main():
    # Executa a funcao
    conexao_estabelecida = verifica_conexao()

    # Criando Agentes de IA
    print("Inicializando agentes...")

    # Define o Agente Financeiro
    agente_financ = cria_modelo(
        nome="Agente Financeiro",
        tools=[YFinanceTools(stock_price=True,
                             analyst_recommendations=True,
                             stock_fundamentals=True)] if conexao_estabelecida else [],
        instrucoes=["Crie tabelas para comparações"])

    # Define o Agente de Pesquisa
    agente_pesquisa = cria_modelo(
        nome="Pesquisador Web",
        tools=[DuckDuckGo(fixed_max_results=3)] if conexao_estabelecida else [],
        instrucoes=["Inclua sempre as fontes das informações que você coleta",
                    "Use fontes confiáveis, você é um Analista de Pesquisa Sênior",
                    "Use somente as ferramentas duckduckgo_search e duckduckgo_news. "
                    "Não existe ferramenta para abrir páginas: responda com os resumos da busca",
                    "Faça no máximo 3 buscas"])

    # Define o Time de Agentes
    time_agentes = cria_modelo(
        team=[agente_financ, agente_pesquisa],
        instrucoes=["Inclua sempre a fonte das informações coletadas",
                    "Crie tabelas para comparações",
                    "Seja objetivo e responda com o máximo de 200 palavras"],
        debug_mode=True)

    print("Agentes prontos para Análise.")

    acao = input("Qual ação você gostaria de ter recomendações? ")

    # Data atual (AAAA-MM-DD), usada para registrar o dia da análise de cada ação
    data_hoje = date.today().isoformat()

    print(f"Obtendo recomendações e informações sobre {acao}")

    pergunta = f"Resumir as recomendações dos analistas sobre investimentos e compartilhar as informações mais recentes sobre a {acao}"

    # O modelo às vezes chama uma ferramenta inexistente e a Groq devolve erro 400; nesse caso, tenta de novo
    resposta = ""
    for tentativa in range(1, 4):
        try:
            resposta = time_agentes.run(pergunta).content or ""
            break
        except BadRequestError as erro:
            if "tool_use_failed" not in str(erro):
                raise
            print(f"O modelo chamou uma ferramenta inválida (tentativa {tentativa} de 3)")

    # Verifica se há conteúdo valido antes de salvar
    if resposta.strip():
        print(resposta)
        with open(f"resultados_{acao}_{data_hoje}.md", "w", encoding="utf-8") as arquivo:
            arquivo.write("=== RELATÓRIO DE INTELIGÊNCIA DE MERCADO ===\n\n")
            arquivo.write(resposta)
        print(f"Resultados salvos com sucesso em 'resultados_{acao}_{data_hoje}.md'")
    else:
        print("Não foi possível obter uma resposta dos agentes")

if __name__ == "__main__":
    main()