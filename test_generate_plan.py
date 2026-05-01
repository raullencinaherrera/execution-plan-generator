import json
from pathlib import Path

from generator.decision_to_plan import decision_to_execution_plan


DECISION_PATH = "examples/engine_decision_auth_issue.json"
PLAN_PATH = "examples/execution_plan_auth_issue.json"


with open(DECISION_PATH, "r", encoding="utf-8") as file:
    decision = json.load(file)

plan = decision_to_execution_plan(decision)

Path(PLAN_PATH).write_text(
    json.dumps(plan, indent=2),
    encoding="utf-8",
)

print("Execution plan generated:")
print(PLAN_PATH)
print("---")
print("Pipeline:", plan["name"])
print("Requires approval:", plan["requires_approval"])
print("Steps:")

for step in plan["steps"]:
    print(f'- {step["order"]}. {step["name"]} -> {step["script"]}')