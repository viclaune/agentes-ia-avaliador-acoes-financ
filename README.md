# Agente de IA Avaliador de Ações Financeiras

Time de agentes de IA que reúne **dados de mercado** e **notícias recentes** sobre uma ação e gera um resumo das recomendações de analistas, em português do Brasil, com tabelas comparativas e as fontes citadas.

O projeto usa o framework [phidata](https://github.com/phidatahq/phidata), com o modelo `openai/gpt-oss-120b` servido pela [Groq](https://groq.com/).

## Como funciona

O script `agente_financ_v1.py` monta um time com dois agentes especializados, coordenados por um agente líder:

| Agente | Ferramentas | Papel |
|---|---|---|
| **Agente Financeiro** | `YFinanceTools` (Yahoo Finance) | Cotação, fundamentos e recomendações de analistas |
| **Pesquisador Web** | `DuckDuckGo` | Notícias e informações recentes, sempre com as fontes |
| **Time de Agentes** (líder) | os dois agentes acima | Distribui as tarefas e consolida a resposta final |

Fluxo de execução:

1. Carrega as variáveis de ambiente do arquivo `.env`, se existir.
2. Verifica a conexão com a internet. Sem conexão, os agentes são criados **sem ferramentas** e respondem apenas com o conhecimento do modelo.
3. Pergunta no terminal qual ação deve ser analisada (ex.: `PETR4.SA`, `AAPL`).
4. O time de agentes pesquisa e exibe no terminal um relatório em Markdown.

### Sobre `duckduckgo_search.py`

O `phidata` importa o pacote antigo `duckduckgo_search`, que foi substituído pelo `ddgs`. Este arquivo local é uma camada de compatibilidade: expõe a classe `DDGS` com a interface antiga, mas usando o `ddgs` por baixo, e ajusta parâmetros que não existem mais (como `backend="api"` e `region="wt-wt"`). Ele precisa ficar na mesma pasta do script principal.

## Requisitos

- Python 3.12
- Uma chave de API da Groq ([console.groq.com](https://console.groq.com/keys))
- Conexão com a internet (para usar as ferramentas de dados e pesquisa)

## Instalação

```bash
# Clone o repositório e entre na pasta
git clone <url-do-repositorio>
cd agentes-ia-avaliador-acoes-financ

# Crie e ative um ambiente virtual
python3 -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows

# Instale as dependências
pip install -r requirements.txt
```

## Configuração

Crie um arquivo `.env` na raiz do projeto com a sua chave da Groq:

```env
GROQ_API_KEY=sua_chave_aqui
```

O `.env` já está no `.gitignore` e não deve ser versionado.

## Uso

```bash
python agente_financ_v1.py
```

Exemplo de sessão:

```text
Variáveis de ambiente carregadas
Conexão com a internet verificada
Inicializando agentes...
Agentes prontos para Análise.
Qual ação você gostaria de ter recomendações? PETR4.SA
Obtendo recomendações e informações sobre PETR4.SA
```

Em seguida, o relatório é exibido no terminal. Como `debug_mode=True` está ativo no time de agentes, as chamadas de ferramentas e as mensagens trocadas entre os agentes também aparecem.

> **Dica:** para ações da B3, use o sufixo `.SA` no ticker (ex.: `VALE3.SA`, `ITUB4.SA`), que é o formato do Yahoo Finance.

## Estrutura do projeto

```text
.
├── agente_financ_v1.py    # Script principal: define os agentes e executa a análise
├── duckduckgo_search.py   # Camada de compatibilidade entre phidata e ddgs
├── requirements.txt       # Dependências fixadas
├── .env                   # Chave da API (não versionado)
└── .gitignore
```

## Principais dependências

- [`phidata`](https://pypi.org/project/phidata/): framework de agentes
- [`groq`](https://pypi.org/project/groq/): cliente da API da Groq
- [`yfinance`](https://pypi.org/project/yfinance/): dados do Yahoo Finance
- [`ddgs`](https://pypi.org/project/ddgs/): buscas no DuckDuckGo
- [`python-dotenv`](https://pypi.org/project/python-dotenv/): leitura do `.env`

## Aviso

Este projeto tem fins **educacionais**. As respostas são geradas por modelos de linguagem e podem conter erros ou informações desatualizadas. **Nada aqui é recomendação de investimento.** Confira sempre as fontes e consulte um profissional antes de tomar decisões financeiras.
