# Task 1 – Multi‑Agent Company Intelligence System (Offline)

This folder contains the solution for **Task 1 – Multi‑Agent System** for the Soulpage GenAI assignment.  
The goal is to build a small agentic system with two collaborating agents and a controller that together generate a simple **company report**.


## 1. What this system does

- You enter a **company name** (for example, `OpenAI` or `Tesla`).
- The system runs two agents in sequence:
  - **Data Collector Agent** – gathers basic data about the company (dummy news + stock info) from an in‑code dictionary.
  - **Analyst Agent** – reads that data and creates a simple report:
    - Basic summary line.
    - A few “insights” based on price movement.
    - Some simple “risk factors”.
- A small **orchestrator function** controls the order:
  1. Start a message history with the user’s request.
  2. Call the Data Collector agent and append its output to the history.
  3. Call the Analyst agent with the updated history.
  4. Return the Analyst’s final text as the system’s answer.

No external services are needed to run this demo.


## 2. Files in this folder


task1_multi_agent/
 - dummy_data.py         &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# In-code “database” of company news and stock info
 -  agents.py     &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Data Collector and Analyst agent implementations
 -  orchestrator.py      &nbsp;&nbsp;&nbsp;&nbsp;# Controller that runs the two agents in order
 -  main.py       &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;  # Command-line entry point
 -   README.md         &nbsp; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;  # This is description file


## 3. Design and architecture
### 3.1 Dummy data source
The project uses a simple Python dictionary in dummy_data.py:

 - Keys are company names such as "OpenAI" and "Tesla".

 - Each entry contains:

    - news: a list of short news strings.

   - stock: a dictionary with fields like ticker, price, change_percent, and volume.

If the user enters a company that is not in the dictionary, the Data Collector agent generates a generic “synthetic” record with placeholder values.

### 3.2 Agents
Both agents operate on a list of chat‑style messages, similar to a conversation history.

**Data Collector Agent**

Defined in agents.py:

 - Input: the current list of messages. The last user message’s content is interpreted as the company name.

 - Logic:

   - Looks up the company name in DUMMY_COMPANY_DATA (from dummy_data.py).

   - If present, returns that news + stock data.

   - If not present, builds a simple synthetic entry.

 - Output:

   - Produces an AI‑style message whose additional_kwargs["raw_data"] field holds the collected company data.

This agent’s responsibility is only to fetch and package raw data.

**Analyst Agent (offline)**
Also defined in agents.py:

 - Input: the full list of messages, including the Data Collector’s AI message.

 - Logic:

   - Finds the most recent AI message (the Data Collector’s output).

   - Reads raw_data from additional_kwargs.

   - Extracts:

     - company name.

     - News list.

     Stock fields (ticker, price, change_percent, volume).

   - Constructs a text report using simple Python string building:

     - Shows the company and ticker.

     - Shows current price, change, and volume.

     - Lists the recent news.

     - Adds a few “insights” based on whether change_percent is positive, negative, or zero.

     - Lists a few generic “risk factors” (e.g., data is limited, markets change).

 - Output:

    -Returns this report as the content of an AI‑style message.

This version of the Analyst agent does not call any external LLM or paid API.
It is a rule‑based “fake analyst” that still demonstrates the agent pattern.

### 3.3 Orchestrator / controller

The orchestrator lives in *orchestrator.py* and provides a single function:


    def run_orchestrator(company_name: str) -> str:
    ...

**Behavior:**

1. Creates an initial message list with one user message containing the company_name.

2. Calls the Data Collector agent with that message list and appends the result.

3. Calls the Analyst agent with the new message list and appends the result.

4. Returns the content of the last message (the Analyst’s report) as a plain string.

This function acts as the controller for the two agents and is the main entry point used by main.py.

### 3.4 Memory / context handling
The “memory” is implemented as a simple Python list of message objects:

 - Each agent receives the full history (all previous messages).

 - Each agent appends its own message to the history before passing it on.

 - This shows how context can be preserved and shared between agents across multiple steps.

In this assignment, a single run is just one user query → two agent steps → one final answer, but the same pattern can be extended to more agents and more complex workflows.

## 4. Setup and installation

### 4.1 Prerequisites
 - Python 3.11 or 3.12 installed on your system.

### 4.2 Create and activate a virtual environment

From the repository root:

**cd GenAI_assignment**

- **create venv (only once)**

      python -m venv venv

- **Windows PowerShell**

      .\venv\Scripts\Activate.ps1

You should see (venv) at the start of your command prompt.

### 4.3 Install dependencies
With the virtual environment active:

    pip install -r requirements.txt

The Task 1 implementation does not strictly require any paid APIs because the Analyst agent is offline.

## 5. How to run Task 1 (command line)
After activating the virtual environment:

    cd GenAI_assignment

    .\venv\Scripts\Activate.ps1        # if not already active

    cd task1_multi_agent

    python main.py

You should see something like:

**=== Company Intelligence Multi-Agent System ===**

Enter a company name (e.g., OpenAI, Tesla):

**Example:**

Enter a company name (e.g., OpenAI, Tesla): OpenAI

=== Final Analysis ===

Company: OpenAI (OPENAI)
Current price: 210.5, daily change: 2.3%, volume: 1530000

Recent news:
 - OpenAI announced a new GPT model focused on enterprise productivity.
 - OpenAI partnered with a major cloud provider to expand global deployment.

Key insights (simple heuristic):
- This is a dummy analysis generated without an external AI model.
- The stock has moved up recently, which may indicate positive sentiment.

Potential risks (simple heuristic):
- This analysis is based on limited dummy data and may miss important information.
- Market conditions and company performance can change quickly.
- Always cross-check with real financial sources before making decisions.
(Exact wording may differ slightly depending on your implementation.)

If you type a company not present in dummy_data.py, you will see a synthetic placeholder report.

## 6. Optional: Streamlit UI 
If you also created a Streamlit interface for Task 1 (for example, app_streamlit.py), you can run it like this:


    cd GenAI_assignment

    .\venv\Scripts\Activate.ps1

    cd task1_multi_agent

    python -m streamlit run app_streamlit.py

A local URL (typically http://localhost:8501) will open a simple web page where you can enter the company name in a text box and see the generated report.

## 7. Possible extensions
If you want to evolve this basic system into something more realistic, here are some ideas:

 - Replace the dummy data in dummy_data.py with real data from:

   - News APIs.

   - Stock market APIs.

 - Re‑introduce a real LLM for the Analyst agent when you have access to an API key.

 - Add more specialized agents:

   - A sentiment agent that scores how positive or negative the news is.

   - A risk scoring agent that outputs a numeric risk level.

 - Add logging to inspect how each agent step updates the message history.

Even in this offline form, the project demonstrates:

 - Multiple agents with clear, separate responsibilities.

 - A simple orchestrator that coordinates the agents.

 - Memory passed between agents via a shared message history.