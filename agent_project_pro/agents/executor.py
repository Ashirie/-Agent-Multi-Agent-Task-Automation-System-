from tools.calculator import calculate

class ExecutorAgent:
    def __init__(self, memory):
        self.memory = memory

    def execute(self, plan):
        results = []
        for step in plan:
            if "calculate" in step.lower():
                res = calculate("2+2")
                results.append(f"Tool result: {res}")
            else:
                results.append(f"Executed: {step}")
        return results
