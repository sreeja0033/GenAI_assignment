# Soulpage GenAI Assignment – Multi-Agent Systems

**Name:** Sai Sreeja Nusullapalli   
**Date:** February 2026

This repository contains solutions for the **Soulpage GenAI Assignment** with **two tasks**:

 **[Task 1]** Multi-Agent Company Intelligence System (2 agents + orchestrator)  
 **[Task 2]** Conversational Knowledge Bot (memory + tools + chat UI)

Both tasks run **completely offline**.


## Project Structure

**GenAI_assignments/**

├── README.md  
├── requirements.txt # All Python dependencies    
├── venv/ # Virtual environment (gitignored)   
├── task1_multi_agent/   # Task 1: Company report generator   
│          ├── main.py  
│ ├── orchestrator.py  
│ ├── agents.py   
│ ├── dummy_data.py  
│ └── README.md  
└── task2_knowledge_bot/ # Task 2: Wikipedia knowledge bot  
├── main.py # CLI chat  
├── app_streamlit.py # Web chat UI  
├── tools.py  
├── memory_config.py  
└── README.md


### 1. Clone or download

git clone  https://github.com/sreeja0033/GenAI_assignment.git  

    cd GenAI_assignments

### 2. Set up Python environment

    # Create virtual environment
    python -m venv venv

    # Windows PowerShell
    .\venv\Scripts\Activate.ps1 

    # macOS/Linux
    source venv/bin/activate


### 3. Install

    pip install -r requirements.txt

### 4. Run task:

**Task 1 (Multi-Agent System using LangGraph or 
LangChain Agents ):**

    cd task1_multi_agent
    python main.py

Type OpenAI or Tesla → Get company report

**Task 2 (Conversational Knowledge Bot ):**


    cd task2_knowledge_bot
    python -m streamlit run app_streamlit.py

Opens browser chat at http://localhost:8501

### Features  
**Task 1: Multi-Agent Company Intelligence**
 -  2 specialized agents: Data Collector + Analyst

 -  Orchestrator/controller: Coordinates agent sequence

 -  Message passing: Context shared between agents

 -  Offline: No paid APIs, uses dummy data + rule-based analysis

**Task 2: Conversational Knowledge Bot**
 -  Memory: Remembers conversation history

 -  Tools: Wikipedia summaries + DuckDuckGo search

 -  Contextual replies: "Where did he study?" uses prior context

 -  Dual UI: CLI + Streamlit web chat

 -  100% free: No paid APIs needed

### Requirements

See requirements.txt for exact versions. Key packages:


langchain-core     &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;   # Message passing between agents  
langchain-openai     &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; # (Not used - offline implementation)  
wikipedia           &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;  # Task 2 fact lookup  
duckduckgo-search    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; # Task 2 web search    
streamlit            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; # Task 2 web UI   
python-dotenv       &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;  # Environment config  

### Learning Outcomes Demonstrated

- Multi-agent systems with clear agent roles and coordination

- Message passing and shared context between components

- Tool integration (Wikipedia, search APIs)

- Conversation memory for contextual responses

- Dual deployment (CLI + web UI)

- Offline operation using rule-based logic + free data sources

### Acknowledgments

- Soulpage GenAI Assignment guidelines

- LangChain documentation for agent patterns

- Wikipedia and DuckDuckGo for free knowledge APIs

- Streamlit for easy web UIs