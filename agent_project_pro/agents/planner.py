class PlannerAgent:
    def __init__(self, memory):
        self.memory = memory

    def create_plan(self, task):
        # Simulated LLM planning (replace with real API if needed)
        steps = [
            f"Understand task: {task}",
            "Search memory for similar tasks",
            "Break into subtasks",
            "Call tools if needed",
            "Aggregate results"
        ]
        return steps
