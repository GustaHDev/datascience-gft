import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search_places(city: str, preferences: str) -> str:
        """
        Realiza uma busca na web para encontrar locais e atrações turísticas.
        
        Args:
            city: A cidade ou região para pesquisar (ex: "Tokyo", "Paris").
            preferences: Interesses do usuário (ex: "tecnologia, comida, história").
            
        Returns:
            Uma string contendo o resumo dos melhores lugares encontrados.
        """
        query = f"best tourist attractions in {city} for someone interested in {preferences}. Include opening hours and location details if possible."
        
        print(f"[SearchTool] Pesquisando por: {query}...")
        
        try:
            response = tavily_client.search(
                query=query, 
                search_depth="advanced", 
                max_results=5
            )
            
            context = [f"- {r['title']}: {r['content']}" for r in response.get('results', [])]
            return "\n".join(context)
            
        except Exception as e:
            return f"Erro na busca: {str(e)}"