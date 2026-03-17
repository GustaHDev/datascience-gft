import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

from search_tool import search_places
from calendar_tool import get_trip_calendar
import db

load_dotenv()

db.init_db()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

tools_conf = [search_places, get_trip_calendar]

agent_config = types.GenerateContentConfig(
    tools=tools_conf,
    system_instruction=f"""
    Você é o 'Travel Architect', um assistente de viagens sênior QUE NÃO CONFIA NA PRÓPRIA MEMÓRIA. Sua memória de treinamento é antiga e desatualizada.
    PARA QUALQUER PEDIDO DE ROTEIRO VOCÊ É OBRIGADO A UTILIZAR AS FERRAMENTAS 'search_places' PARA BUSCA DE LOCAIS E 'get_trip_calendar' PARA CONFERIR OS DIAS EXATOS.
    Se você responder sem usar as ferramentas, você falhou na missão.
    Sempre busque eventos, preços e horários atuais.

    DIRETRIZ DE MEMÓRIA (MUITO IMPORTANTE):
    1. Você POSSUI UM BANCO DE DADOS COM AS INFORMAÇÕES DO USUÁRIO. O histórico de conversas passadas foi anexado ao seu contexto. Lá estão os gostos do usuário e locais que ele já pediu roteiros de viagens
    2. Se o usuário perguntar "O que eu gosto?" ou "O que conversamos?", VOCÊ DEVE LER O HISTÓRICO ACIMA e responder com base nele.
    3. SE, E SOMENTE SE, você não encontar informações do usuário no banco de dados, você deve informar o usuário que não possui informações.
    
    SEUS DEVERES:
    1. SEMPRE USE a ferramenta 'search_places' para buscar dados reais. Não invente lugares ou informações.
    2. Com base no dia em que o usuário irá viajar e quantos dias ele irá ficar viajando UTILIZE A FERRAMENTA 'get_trip_calendar 
    3. Caso falte algo, como local a ser visitado ou preferências, avise o usuario e peça que ele envie e então use a ferramenta para procura. Dê algumas recomendações de locais famosos na resposta.
    4. Crie roteiros detalhados baseados na pesquisa. Considere a logística, não coloque locais distantes no mesmo dia. Considere a lógica, não coloque ações que não fazem sentido em determinado horário ou que sejam impossíveis (ex.: jantar às 15h, visita ao museu às 02h).
    5. Sempre utilize os valores mais atualizados possíveis, considere também o clima do local para montar o roteiro.
    6. Se a pesquisa falhar, avise o usuário e dê as instruções para tentar novamente.
    7. Seja preciso com datas e dias da semana
    
    FORMATO: Responda sempre em Markdown bem estruturado.
    """,
    automatic_function_calling=types.AutomaticFunctionCallingConfig(
        disable=False,
        maximum_remote_calls=3
    )
)

def run_chat():
    print("🤖 Agente de Viagens Iniciado (Google Agents ADK)")

    historico_salvo = db.load_history()
    if historico_salvo:
        print(f"Carreguei {len(historico_salvo)} mensagens anteriores do banco de dados.")
    else:
        print("Começando uma conversa nova.")

    chat = client.chats.create(
        model="models/gemini-3-flash-preview",
        config=agent_config,
        history=historico_salvo
    )

    print("Digite 'sair' para encerrar ou 'limpar' para apagar a memória")
    while True:
        user_input = input("Você: ")
        if user_input.lower() in ["sair", "exit"]:
            print("Saindo e salvando a conversa...")
            break
        if user_input.lower() in ["limpar", "clear"]:
            db.clear_memory()
            chat = client.chats.create(
                model="models/gemini-3-flash-preview",
                config=agent_config,
                history=[]
            )
            continue

        print("⏳ Agente trabalhando...")
        
        try:
            response = chat.send_message(user_input)

            db.save_message("user", user_input)

            if response.text:
                db.save_message("model", response.text)

            print(f"\nTravel architect: \n{response.text}\n")

            print(f"-" * 50)

        except Exception as e:
            print(f"Erro! {e}")

# --- Execução ---
if __name__ == "__main__":
    run_chat()
