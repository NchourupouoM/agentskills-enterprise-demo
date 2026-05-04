import os
import yaml
import subprocess
import streamlit as st
from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.callbacks import StreamlitCallbackHandler
from dotenv import load_dotenv
import ast
from tools import get_skills_catalog, fetch_skill_context, read_skill_resource, execute_python_skill
from prompt import system_prompt

load_dotenv()  # Charge les variables d'environnement depuis un fichier .env

# Configuration Streamlit
st.set_page_config(page_title="AgentSkills Demo", layout="wide")
st.title("🚀 AgentSkills.io - Enterprise Agent Framework")

# TOOLS
tools =[get_skills_catalog, fetch_skill_context, read_skill_resource, execute_python_skill]

# AGENT SETUP
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("placeholder", "{chat_history}"),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# --- UI STREAMLIT ---
user_input = st.chat_input("Enter your request...")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
        
    with st.chat_message("assistant"):
        st_callback = StreamlitCallbackHandler(st.container())
        try:
            response = agent_executor.invoke(
                {"input": user_input},
                {"callbacks":[st_callback]}
            )
            
            # --- NETTOYAGE DU GLITCH GEMINI / LANGCHAIN ---
            final_answer = response["output"]
            
            # Si l'API retourne une liste stringifiée avec des métadonnées brutes
            if isinstance(final_answer, str) and final_answer.startswith("[{'type':"):
                try:
                    # On parse la structure brute
                    parts = ast.literal_eval(final_answer)
                    clean_text = ""
                    for p in parts:
                        if isinstance(p, dict) and 'text' in p:
                            clean_text += p['text']
                        elif isinstance(p, str):
                            clean_text += p
                    final_answer = clean_text
                except Exception:
                    pass # En cas d'erreur de parsing, on garde le texte original
            elif isinstance(final_answer, list):
                # Si c'est une vraie liste
                final_answer = "".join([p.get('text', '') if isinstance(p, dict) else str(p) for p in final_answer])

            # Affichage propre pour l'audience
            st.markdown(final_answer)
            # --- AJOUT : DETECTION ET AFFICHAGE DU GRAPHIQUE ---
            chart_path = "skills/data-visualizer/assets/trend.png"
            if os.path.exists(chart_path):
                st.image(chart_path, caption="Trend Analysis Visualization", width=800)
             
            
        except Exception as e:
            st.error(f"Agent Framework Error: {e}")
