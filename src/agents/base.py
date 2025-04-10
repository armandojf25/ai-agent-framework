from abc import ABC, abstractmethod
from typing import Any
from openai import OpenAI
from pydantic import BaseModel

class AgentConfig(BaseModel):
    model: str = "gpt-4-turbo"
    max_tokens: int = 4096
    temperature: float = 0.7
    max_iterations: int = 10

class Agent(ABC):
    def __init__(self, config: AgentConfig | None = None, tools: list | None = None):
        self.config = config or AgentConfig()
        self.client = OpenAI()
        self.tools = tools or []
        self.memory: list[dict] = []

    @abstractmethod
    def run(self, task: str) -> str:
        ...

    def _call_llm(self, messages: list[dict]) -> str:
        response = self.client.chat.completions.create(
            model=self.config.model, messages=messages,
            max_tokens=self.config.max_tokens, temperature=self.config.temperature
        )
        return response.choices[0].message.content or ""

    def _get_tool(self, name: str):
        return next((t for t in self.tools if t.name == name), None)
