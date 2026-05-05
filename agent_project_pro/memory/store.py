import json, os

class MemoryStore:
    def __init__(self):
        self.path = "memory/data.json"
        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump([], f)

    def save_interaction(self, task, report):
        with open(self.path, "r") as f:
            data = json.load(f)
        data.append({"task": task, "report": report})
        with open(self.path, "w") as f:
            json.dump(data, f, indent=2)

    def search(self, query):
        with open(self.path, "r") as f:
            data = json.load(f)
        return [d for d in data if query.lower() in d["task"].lower()]
