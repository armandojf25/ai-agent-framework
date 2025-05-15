# AI Agent Framework

Minimal framework for building LLM-powered agents with tool use.

## Features
- ReAct (Reasoning + Acting) agent pattern
- Pluggable tool system
- Conversation memory with summarization
- Streaming support
- Token counting

## Quick Start
```python
from src.agents import ReActAgent
from src.tools import CalculatorTool

agent = ReActAgent(tools=[CalculatorTool()])
result = agent.run("What is 42 * 17?")
```

## Stack
- Python 3.11+
- OpenAI SDK 1.12
- Pydantic 2.5
- rich (TUI)
- tiktoken (token counting)

```bash
pip install -e .
python examples/basic_agent.py
```
