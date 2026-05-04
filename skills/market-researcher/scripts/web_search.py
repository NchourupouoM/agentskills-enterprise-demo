import sys
import os
from langchain_community.tools import TavilySearchResults

def perform_tavily_search(query):
    # Sécurité : Vérifier que la clé API est bien configurée
    if "TAVILY_API_KEY" not in os.environ:
        print("Error: TAVILY_API_KEY is missing in the environment variables.")
        return

    try:
        # Initialisation du nouvel outil dédié langchain-tavily
        # max_results=3 est idéal pour garder le contexte du LLM pertinent et réduire les coûts
        search_tool = TavilySearchResults(max_results=3)
        
        # Exécution de la recherche
        results = search_tool.invoke({"query": query})
        
        if not results:
            print(f"No results found on Tavily for query: '{query}'")
            return

        # Formatage de la réponse (capturée par subprocess dans main.py)
        print("WEB SEARCH RESULTS (Via Tavily AI):\n" + "="*30)
        for i, res in enumerate(results):
            url = res.get('url', 'Unknown URL')
            content = res.get('content', 'No content available.')
            
            print(f"Source {i+1} URL: {url}")
            print(f"Content: {content}\n" + "-"*30)
            
    except Exception as e:
        print(f"Tavily Search System Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # sys.argv[1] contient la requête envoyée par l'agent LangChain
        query = sys.argv[1].strip()
        perform_tavily_search(query)
    else:
        print("Error: No search query provided by the agent.")