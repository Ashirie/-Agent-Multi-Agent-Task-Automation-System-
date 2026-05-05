from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.reporter import ReporterAgent
from memory.store import MemoryStore

def main():
    user_task = input("Enter your task: ")

    memory = MemoryStore()
    planner = PlannerAgent(memory)
    executor = ExecutorAgent(memory)
    reporter = ReporterAgent(memory)

    print("\n[1] Planning...")
    plan = planner.create_plan(user_task)
    print("Plan:", plan)

    print("\n[2] Executing...")
    results = executor.execute(plan)
    print("Results:", results)

    print("\n[3] Reporting...")
    report = reporter.generate_report(user_task, plan, results)
    print("\nFinal Report:\n", report)

    memory.save_interaction(user_task, report)

if __name__ == "__main__":
    main()
