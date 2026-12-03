import os
import socket
import argparse
from dotenv import load_dotenv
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

def main():
    # Executa a funcao
    conexao_estabelecida = verifica_conexao()

    # Criando Agentes de IA
    print("Inicializando agentes...")

    # Define o Agente Financeiro
    agente_financ = Agent(name="Agente Financeiro",
                        model=Groq(id="openai/gpt-oss-120b"),
                        tools=[YFinanceTools(stock_price=True,
                                            analyst_recommendations=True,
                                            stock_fundamentals=True)] if conexao_estabelecida else [],
                        show_tool_calls=True,
                        markdown=True,
                        instructions=["Crie tabelas para comparações",
                                        "Gere os resultados com o idioma Português do Brasil"])

    # Define o Agente de Pesquisa
    agente_pesquisa = Agent(name="Pesquisador Web",
                            model=Groq(id="openai/gpt-oss-120b"),
                            tools=[DuckDuckGo()] if conexao_estabelecida else [],
                            show_tool_calls=True,
                            markdown=True,
                            instructions=["Inclua sempre as fontes das informações que você coleta",
                                        "Gere os resultados com o idioma Português do Brasil",
                                        "Use fontes confiáveis, você é um Analista de Pesquisa Sênior"])

    # Define o Time de Agentes
    time_agentes = Agent(team=[agente_financ, agente_pesquisa],
                        model=Groq(id="openai/gpt-oss-120b"),
                        show_tool_class=True,
                        markdown=True,
                        instructions=["Inclua sempre a fonte das informações coletadas",
                                    "Gere os resultados com o idioma Português do Brasil",
                                    "Crie tabelas para comparações"],
                        debug_mode=True)

    print("Agentes prontos para Análise.")

    acao = str(input("Qual ação você gostaria de ter recomendações?"))

    print(f"Obtendo recomendações e informações sobre {acao}")

    time_agentes.print_response(f"Resumir as recomendações dos analistas sobre investimentos e compartilhas as informação mais recentes sobre {acao}")


if __name__ == "__main__":
    main()