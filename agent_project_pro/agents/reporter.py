class ReporterAgent:
    def __init__(self, memory):
        self.memory = memory

    def generate_report(self, task, plan, results):
        report = f"Task: {task}\n\nPlan:\n"
        for p in plan:
            report += f"- {p}\n"
        report += "\nResults:\n"
        for r in results:
            report += f"- {r}\n"

        report += "\nInsights:\n- Multi-agent collaboration completed successfully."
        return report
