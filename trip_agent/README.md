# Travel Architect - Agente planejador de viagens

> Um agente de inteligência artificial autônomo capaz de planejar viagens, consultar calendários reais, pesquisar informações atualizadas na web e lembrar das preferências do usuário.
> 

# Índice
-   [Sobre o Projeto](#sobre-o-projeto)
-   [Funcionalidades](#funcionalidades)
-   [Tecnologias utilizadas](#tecnologias-utilizadas)
-   [Estrutura do projeto](#estrutura-do-projeto)
-   [Instalação e configuração](#instalação-e-configuração)
-   [Como usar](#como-usar)
-   [Como o agente "pensa"](#como-o-agente-pensa)

## Sobre o Projeto

O **Travel Architect** foi projetado com a arquitetura de **Agentes (Agentic AI)** utilizando o ecossistema do Google GenAI.

Diferente de LLMs padrão que sofrem com alucinações de datas e dados desatualizados, este agente segue um fluxo rigoroso:

1. **Validação Temporal:** Usa ferramentas de código para entender o calendário real (dias da semana, datas futuras).
2. **Pesquisa em Tempo Real:** Conecta-se à internet para buscar preços, eventos e horários atualizados.
3. **Memória Persistente:** Usa um banco de dados SQLite para lembrar conversas passadas e preferências do usuário entre diferentes sessões.

## Funcionalidades

- **Planejamento Inteligente:** Cria roteiros detalhados dia a dia.
- **Anti-Alucinação de Datas:** Ferramenta dedicada (`calendar_tool`) que garante a precisão das datas.
- **Pesquisa Web:** Integração via Tavily para buscar atrações reais.
- **Memória de Longo Prazo:** Lembra suas preferências (ex: "gosto de museus", "odeio frutos do mar") e locais já visitados graças ao histórico salvo em banco local.
- **Interface via Terminal:** Interação simples e direta via CLI.

## Tecnologias Utilizadas

-   **Linguagem:** Python 3.14
-   **Cérebro (LLM):** Google Gemini (via `google-genai` SDK)
-   **Banco de Dados:** SQLite (nativo do Python)
-   **Gerenciamento de Ambiente:** `python-dotenv`

## Estrutura do Projeto

```
📁 travel-agent/
├── 📄 agent.py           # O cérebro do agente (Main Loop)
├── 📄 db.py              # Gerenciador de banco de dados (Memória)
├── 📄 search_tool.py     # Ferramenta de busca na Web
├── 📄 calendar_tool.py   # Ferramenta de cálculo de datas
├── 📄 .env               # Chaves de API (Não comitar!)
├── 📄 requirements.txt   # Dependências do projeto
└── 📄 README.md          # Documentação
```

## Instalação e Configuração

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/travel-architect-agent.git
cd travel-architect-agent
```

### 2. Crie um ambiente virtual

```powershell
# Windows
python -m venv .venv
.venv\Scripts\activate
```

```bash
# Linux/Mac
python -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configuração das Chaves (.env)

Crie um arquivo `.env` na raiz do projeto e adicione suas chaves:

```toml
GOOGLE_API_KEY="sua_chave_do_google_aistudio_aqui"
TAVILY_API_KEY="sua_chave_tavily_aqui" 
```

## Como Usar

Execute o agente no terminal:

```bash
python agent.py
```

### Comandos Disponíveis

-   **Conversar:** Digite sua dúvida ou pedido de roteiro.
    -   *Ex:* "Quero um roteiro de 5 dias para o Japão em 01 de março de 2026. Quero conhecer restaurantes e templos." (lembre-se de especificar o dia da viagem, duração e interesses para o agente fazer a busca).
    -   *Ex:* "O que eu gosto de fazer em viagens?" (testa a memória).
-   **`limpar`**: Apaga toda a memória do banco de dados e reinicia o contexto do agente.
-   **`sair`** ou **`exit`**: Salva a conversa atual no banco e encerra o programa.

## Como o Agente "Pensa"

O prompt do sistema (`system_instruction`) foi desenhado para forçar o uso de ferramentas. O fluxo de decisão é:

1. **Usuário:** "Quero viajar dia 20/10."
2. **Agente:** "Preciso validar que dia da semana é esse." → *Chama* `get_trip_calendar`.
3. **Agente:** "Agora preciso saber o que fazer lá." → *Chama* `search_places`.
4. **Agente:** "Já sei o que ele gosta?" → *Consulta histórico interno*.
5. **Resposta:** Entrega o roteiro final formatado em Markdown.

Todo o processo do agente consultando as ferramentas pode ser observado no terminal. A ferramenta utilizada é envolvida por colchetes, ex: [calendar_tool] Calculando dias para: (data) (dias de viagem)