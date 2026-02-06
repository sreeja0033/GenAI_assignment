# task2_knowledge_bot/main.py

from typing import Optional

from tools import wikipedia_search, duckduckgo_search
from memory_config import SimpleConversationMemory


def extract_last_person_name(text: str) -> Optional[str]:
    """
    Very naive helper to guess a name from the last bot answer.
    For the assignment, this is enough to handle follow-ups like 'Where did he study?'.
    """
    # Simple heuristic: look for ' is ' or ' was ' pattern before first sentence ends
    # You can improve this, but keep it simple.
    parts = text.split(".")[0].split(" is ")
    if len(parts) == 2:
        # e.g. "Sam Altman" is before " is "
        return parts[0].strip()
    parts = text.split(".")[0].split(" was ")
    if len(parts) == 2:
        return parts[0].strip()
    return None


def build_answer(user_input: str, memory: SimpleConversationMemory) -> str:
    """
    Core "bot" logic: uses history + tools to answer questions.
    No paid LLMs; just simple rules + Wikipedia + DuckDuckGo.
    """

    history_text = memory.get_history_text()

    # Example of contextual follow-up:
    # If user asks "Where did he study?" and previous answer mentioned a person,
    # try to reuse that name.
    lowered = user_input.lower().strip()
    if "where did he study" in lowered or "where did she study" in lowered:
        # look at last bot message to guess the person
        last_bot_msgs = [m for m in memory.history if m["role"] == "bot"]
        if last_bot_msgs:
            last_answer = last_bot_msgs[-1]["content"]
            name = extract_last_person_name(last_answer)
            if name:
                info = wikipedia_search(f"{name} education")
                return f"You asked about the education of {name}.\n\n{info}"
        # fallback if we cannot guess
        return "I'm not sure who you are referring to. Please mention the person's name."

    # For general factual questions, try Wikipedia first
    wiki_info = wikipedia_search(user_input)
    if "could not find" not in wiki_info.lower():
        return f"Here is what I found on Wikipedia:\n\n{wiki_info}"

    # If Wikipedia is not clear, try DuckDuckGo
    ddg_info = duckduckgo_search(user_input)
    return f"Here is what I found on the web:\n\n{ddg_info}"


def chat_cli():
    """
    Simple command-line chat loop for Task 2.
    """
    memory = SimpleConversationMemory()
    print("=== Conversational Knowledge Bot (Offline + Wikipedia) ===")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("Bot: Goodbye!")
            break

        memory.add_user_message(user_input)
        answer = build_answer(user_input, memory)
        memory.add_bot_message(answer)

        print(f"Bot: {answer}\n")


if __name__ == "__main__":
    chat_cli()
