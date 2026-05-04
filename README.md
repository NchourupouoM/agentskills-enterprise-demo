# 🚀 AgentSkills.io - Enterprise Market Intelligence Agent

[![Framework: AgentSkills](https://img.shields.io/badge/Framework-AgentSkills.io-blueviolet)](https://agentskills.io)
[![Model: Gemini 1.5 Flash](https://img.shields.io/badge/Model-Gemini%201.5%20Flash-blue)](https://deepmind.google/technologies/gemini/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project demonstrates a **modular agentic framework** built on the [AgentSkills.io](https://agentskills.io) standard. Designed for enterprise-grade market intelligence, this agent doesn't just "chat"—it discovers, learns, and executes specialized skills in a sandboxed environment to provide verified, compliant, and visualized business insights.

## 🌟 Key Features

- **Dynamic Skill Discovery**: The agent starts with zero knowledge of its capabilities and scans a local registry to discover tools at runtime.
- **Progressive Disclosure**: Only necessary instructions and resources are loaded into the LLM's context, drastically reducing token costs and noise.
- **Process Sandboxing**: Python scripts (calculations, web crawling) are executed as isolated subprocesses, ensuring the core agent remains stable and secure.
- **Multi-Modal Output**: Generates professional Markdown reports and dynamic trend charts (Matplotlib) based on real-time data.
- **Enterprise Governance**: Integrated "Legal Guard" skill to ensure AI outputs comply with regional regulations (EU AI Act, GDPR).

## 🏗️ Architecture

The system follows a strict decoupling between the **Reasoning Engine** (Gemini) and the **Operational Skills**.

```text
/
├── main.py                 # Streamlit UI & Orchestration Logic
|-- tools.py                # tools use by the agent
|-- Prompt.py               # The systeme prompt
├── skills/                 # Dynamic Skill Registry
│   ├── market-researcher/  # Web Intelligence (Tavily AI)
│   ├── trend-analyst/      # Mathematical Verification (CAGR)
│   ├── legal-guard/        # Compliance & Ethics
│   ├── data-visualizer/    # Matplotlib Graph Generation
│   └── report-generator/   # Executive Templating (Assets)
```

## 🛠️ Tech Stack

- **Orchestration**: [LangChain](https://www.langchain.com/)
- **LLM**: Google Gemini 3.1 Flash
- **Web Search**: [Tavily AI](https://tavily.com/) (Optimized for LLMs)
- **UI**: [Streamlit](https://streamlit.io/)
- **Visualization**: Matplotlib

## 🚀 Getting Started

### 1. Clone the repository
```bash
https://github.com/NchourupouoM/agentskills-enterprise-demo.git
cd agentskills-enterprise-demo
```

### 2. Install dependencies
```bash
pip install streamlit langchain-google-genai langchain-tavily matplotlib pyyaml
```

### 3. Configure API Keys
Create a `.env` file or export your keys:
```bash
export GOOGLE_API_KEY="your_gemini_key"
export TAVILY_API_KEY="your_tavily_key"
```

### 4. Run the Agent
```bash
streamlit run main.py
```

## 📈 Example Query

> *"Analyze the European Cloud Computing market. Research 2024 data, calculate the growth since 2022, draw a trend chart, and format the output using our official executive template."*

The agent will:
1. **Discover** the `market-researcher` and `trend-analyst` skills.
2. **Search** live data via Tavily.
3. **Execute** a Python script to calculate the CAGR.
4. **Generate** a `trend.png` visualization.
5. **Apply** legal filters and branding templates.

## 🛡️ Security & Design Philosophy

This implementation adheres to the **Principle of Least Privilege**. The LLM never has direct access to the underlying OS; it interacts with a restricted set of tools that manage file I/O and process execution. By using the **AgentSkills standard**, developers can version-control individual capabilities without ever touching the main agent logic.

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.