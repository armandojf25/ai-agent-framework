from .base import Tool

class CalculatorTool(Tool):
    name = "calculator"
    description = "Perform math calculations. Input: {'expression': '2 + 2'}"

    def execute(self, input: dict) -> str:
        try:
            result = eval(input.get("expression", "0"), {"__builtins__": {}})
            return str(result)
        except Exception as e:
            return f"Error: {e}"
