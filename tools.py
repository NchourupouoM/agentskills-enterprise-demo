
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

@tool
def get_skills_catalog() -> str:
    """
    Step 1: Scans the local filesystem to discover available skills.
    Returns a list of Skill IDs and their descriptions.
    """
    skills_root = Path("skills")
    if not skills_root.exists():
        return "Error: Skills directory not found."
    
    catalog =[]
    for skill_id in os.listdir(skills_root):
        skill_path = skills_root / skill_id
        manifest_path = skill_path / "SKILL.md"
        
        if skill_path.is_dir() and manifest_path.exists():
            content = manifest_path.read_text(encoding="utf-8")
            if "---" in content:
                try:
                    metadata = yaml.safe_load(content.split("---")[1])
                    description = metadata.get("description", "No description")
                    catalog.append(f"- SKILL_ID: {skill_id} | DESC: {description}")
                except Exception:
                    pass
    return "\n".join(catalog) if catalog else "No skills discovered."

@tool
def fetch_skill_context(skill_id: str) -> str:
    """
    Step 2: Loads the full instructions of a specific skill (SKILL.md).
    """
    path = Path(f"skills/{skill_id}/SKILL.md")
    return path.read_text(encoding="utf-8") if path.exists() else f"Error: Skill '{skill_id}' not found."

@tool
def read_skill_resource(skill_id: str, category: str, filename: str) -> str:
    """
    Reads a reference or asset file from a skill.
    Category must be 'references' or 'assets'.
    """
    file_path = Path(f"skills/{skill_id}/{category}/{filename}")
    return file_path.read_text(encoding="utf-8") if file_path.exists() else f"Error: File {filename} not found."

@tool
def execute_python_skill(skill_id: str, script_name: str, arguments: str) -> str:
    """
    Executes a Python script dynamically as an isolated process.
    Args:
        skill_id: e.g., 'market-researcher'
        script_name: e.g., 'web_search.py'
        arguments: A single string containing the required arguments.
    """
    script_path = Path(f"skills/{skill_id}/scripts/{script_name}")
    if not script_path.exists():
        return f"Error: Script {script_path} not found."

    try:
        # Lancement du script en mode "Sandboxed" (Processus séparé)
        result = subprocess.run(["python", str(script_path), arguments],
            capture_output=True,
            text=True,
            check=False
        )
        if result.returncode == 0:
            return result.stdout.strip()
        else:
            return f"Script Error:\n{result.stderr.strip()}"
    except Exception as e:
        return f"Execution Failed: {str(e)}"
