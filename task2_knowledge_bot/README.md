# Task 2 – Conversational Knowledge Bot (Offline + Tools + Memory)

This folder contains the solution for **Task 2 – Conversational Knowledge Bot** for the Soulpage GenAI assignment.  

The goal is to build a small chatbot that can:

- Answer factual questions using free public sources (Wikipedia + web search).
- Remember what was said earlier in the chat.
- Use that memory to answer follow‑up questions like “Where did he study?”.




## 1. What this bot can do

- **Factual Q&A**  
  You can ask questions such as:
  - “Who is the CEO of OpenAI?”
  - “What is the capital of France?”
  - “Tell me about Virat Kohli.”

  The bot tries to fetch a short summary from **Wikipedia** first. If that fails, it falls back to a simple **web search**.

- **Contextual follow‑ups**  
  The bot keeps a record of past messages. This lets you ask things like:
  - First: “Who is Sundar Pichai?”
  - Then: “Where did he study?”

  The bot looks at the previous answer, tries to guess the person’s name, and then searches specifically for that person’s education details.

- **Two ways to talk to it**
  - As a **command‑line chat loop** (in the terminal).
  - As a simple **Streamlit chat web UI** in your browser.


## 2. Files in this folder

task2_knowledge_bot/
- tools.py   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp; &nbsp;&nbsp; &nbsp;&nbsp; &nbsp;&nbsp; &nbsp;&nbsp; &nbsp;&nbsp;          # Functions to query Wikipedia and DuckDuckGo
- memory_config.py   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp; # SimpleConversationMemory class to store chat history
- main.py          &nbsp;&nbsp; &nbsp;&nbsp;&nbsp; &nbsp; &nbsp;&nbsp; &nbsp;&nbsp; &nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;   # Command-line chat loop (CLI bot)
- app_streamlit.py   &nbsp;&nbsp; &nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; # Optional Streamlit web chat UI


## 3. Design and architecture
### 3.1 Tools (external information)
The bot uses plain Python functions to fetch information:

- **wikipedia_search(query: str) -> str (in tools.py)**

 - Uses the wikipedia library to get a 2–3 sentence summary for the query.

 - If nothing is found, returns a clear error message.

       duckduckgo_search(query: str) -> str (in tools.py)

 - Uses duckduckgo_search to fetch a few text results.

 - Combines the titles and snippets into a short text response.

 - Used when Wikipedia does not give a useful result.

These functions act like “tools” that the bot calls for factual knowledge.

### 3.2 Conversation memory

Instead of using any remote service, this project uses a **simple in‑memory history**:

- SimpleConversationMemory (in memory_config.py):

  - Stores messages as a list of dictionaries:

     - {"role": "user", "content": "..."}

     -  {"role": "bot", "content": "..."}

- **Methods:**

 - add_user_message(text)

 - add_bot_message(text)

 - get_history_text() – returns the whole chat so far as readable text.

This satisfies the requirement that the bot must “remember previous conversations”. The memory is kept in Python objects only.

### 3.3 Core answer logic
The main behavior lives in build_answer(user_input, memory) inside main.py:

1. **Read history**
It can access past chat using memory.get_history_text().

2. **Special handling for follow‑ups like “Where did he study?”**

 - When the user types something like “Where did he study?” or “Where did she study?”:

     - The bot looks at the last bot message in the history.

      -It uses a small helper extract_last_person_name(text) to guess a person’s name from that answer.

     -If a name is found, it asks Wikipedia about "name education" and returns that.

     - If it cannot guess the person, it asks the user to clarify.

3. **General factual questions**
For all other questions:

 - First, call wikipedia_search(user_input).

     -If a good summary is returned, show it.

 - Else, call duckduckgo_search(user_input) and show short web search snippets.

This is a simple rule‑based reasoning layer. No external LLM is used, which keeps the project free to run.

## 4. Command-line chat loop (CLI)
The easiest way to run the bot is in the terminal.

### 4.1 Prerequisites
- Python 3.11 or 3.12 installed.

- The project’s virtual environment set up (shared with Task 1).

### 4.2 Set up the environment (only once per machine)
From the project root:

**cd GenAI_assignment**

    python -m venv venv

**Windows PowerShell**

     .\venv\Scripts\Activate.ps1

Install dependencies

    pip install -r requirements.txt

    pip install wikipedia duckduckgo-search streamlit

### 4.3 Run the CLI bot
Every time you want to chat (after activating venv):

    cd GenAI_assignment

    .\venv\Scripts\Activate.ps1

    cd task2_knowledge_bot

    python main.py


**Example session:**

=== Conversational Knowledge Bot (Offline + Wikipedia) ===
Type 'exit' to quit.

You: Who is the CEO of OpenAI?
Bot: Here is what I found on Wikipedia:

[short summary about Sam Altman]

You: Where did he study?
Bot: You asked about the education of Sam Altman.

[education-related summary from Wikipedia]

You: exit
Bot: Goodbye!

## 5. Streamlit web chat UI 

You can also interact with the bot through a simple web interface built with Streamlit.

### 5.1 Run the Streamlit app
With the virtual environment active:

    cd GenAI_assignment

    .\venv\Scripts\Activate.ps1

    cd task2_knowledge_bot

    python -m streamlit run app_streamlit.py

- This will start a local web server and print a URL (usually http://localhost:8501).

- Open that URL in your browser.

### 5.2 How the UI works

- The app uses st.chat_message and st.chat_input to create a chat interface.

- It stores:

 - The full message list (user and bot).

 - The SimpleConversationMemory instance.

- On each user message:

 - It appends the message to the memory.

 - Calls build_answer() to get a response.

 - Displays the bot’s answer and saves it back into memory.

The Streamlit UI and the CLI both use the same core logic, so behavior is consistent.

## 6. How this satisfies the assignment requirements

From the original Task 2 description:

- **“Remember previous conversations”**

 - Achieved through SimpleConversationMemory which stores all previous turns and lets the bot use them in build_answer().

- “Search external data (Wikipedia or any free API)”

 - Achieved with wikipedia library and DuckDuckGo search in tools.py.

- **“Give contextual and factual answers”**

 - Factual: via Wikipedia and web search.

 - Contextual: follow‑up questions like “Where did he study?” use previous answers to infer the person’s name and then query about their education.

- **“Deploy it locally as a Streamlit chat UI or command-line chat loop”**

 - Command-line loop: python main.py.

 - Streamlit UI: python -m streamlit run app_streamlit.py.

## 7. Possible extensions
If you want to improve this bot further, here are a few ideas:

- Use a small local or free LLM to generate more natural responses, while still keeping Wikipedia as a factual source.

- Add more “patterns” for follow-up questions (e.g., “Where was he born?”, “What does she do now?”).

- Log chat sessions to a file for later analysis.

- Add simple safeguards (e.g., if a question is unclear, ask the user to rephrase).