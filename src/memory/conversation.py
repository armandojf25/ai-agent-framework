from collections import deque

class ConversationMemory:
    def __init__(self, max_messages: int = 50):
        self.messages: deque[dict] = deque(maxlen=max_messages)

    def add(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})

    def get_messages(self) -> list[dict]:
        return list(self.messages)

    def clear(self): self.messages.clear()

    def summarize(self, client) -> str:
        """Use LLM to summarize conversation history."""
        if not self.messages: return ""
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": f"Summarize this conversation:\n{self.get_messages()}"}],
            max_tokens=200
        )
        return response.choices[0].message.content or ""
