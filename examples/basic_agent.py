from src.agents import ReActAgent
from src.agents.base import AgentConfig
from src.tools import CalculatorTool, WebSearchTool

agent = ReActAgent(
    config=AgentConfig(model="gpt-4-turbo", temperature=0.3),
    tools=[CalculatorTool(), WebSearchTool()]
)

result = agent.run("What is the square root of 144 plus 25?")
print(f"Result: {result}")
