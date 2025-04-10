import json
import re
from .base import Agent

class ReActAgent(Agent):
    """Agent using ReAct (Reasoning + Acting) pattern."""

    SYSTEM = """You are a helpful AI agent. You solve tasks step by step.
For each step, you MUST use this format:
Thought: <your reasoning>
Action: <tool_name>
Action Input: <json input>

When you have the final answer:
Thought: I now know the answer.
Final Answer: <your answer>

Available tools: {tools}"""

    def run(self, task: str) -> str:
        tools_desc = "\n".join(f"- {t.name}: {t.description}" for t in self.tools)
        messages = [
            {"role": "system", "content": self.SYSTEM.format(tools=tools_desc)},
            {"role": "user", "content": task}
        ]

        for _ in range(self.config.max_iterations):
            response = self._call_llm(messages)
            messages.append({"role": "assistant", "content": response})

            if "Final Answer:" in response:
                return response.split("Final Answer:")[-1].strip()

            action_match = re.search(r'Action: (.+)', response)
            input_match = re.search(r'Action Input: (.+)', response, re.DOTALL)

            if action_match and input_match:
                tool = self._get_tool(action_match.group(1).strip())
                if tool:
                    try:
                        result = tool.execute(json.loads(input_match.group(1).strip()))
                    except Exception as e:
                        result = f"Error: {e}"
                    messages.append({"role": "user", "content": f"Observation: {result}"})
                else:
                    messages.append({"role": "user", "content": f"Observation: Tool not found"})

        return "Max iterations reached."
