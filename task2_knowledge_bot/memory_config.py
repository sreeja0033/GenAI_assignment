from typing import List, Dict


class SimpleConversationMemory:
    """
    Very simple memory: stores a list of {'role': 'user'/'bot', 'content': str}.
    """

    def __init__(self):
        self.history: List[Dict[str, str]] = []

    def add_user_message(self, content: str):
        self.history.append({"role": "user", "content": content})

    def add_bot_message(self, content: str):
        self.history.append({"role": "bot", "content": content})

    def get_history_text(self) -> str:
        """
        Return the conversation so far as a text block that we can use for context.
        """
        lines = []
        for msg in self.history:
            prefix = "User" if msg["role"] == "user" else "Bot"
            lines.append(f"{prefix}: {msg['content']}")
        return "\n".join(lines)
