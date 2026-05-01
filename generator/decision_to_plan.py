from typing import Dict, List

from catalog.actions import ACTION_CATALOG
from validators.plan_validator import validate_decision, validate_execution_plan


def decision_to_execution_plan(decision: Dict) -> Dict:
    validate_decision(decision)

    intent = decision["intent"]
    actions = decision["actions"]

    steps: List[Dict] = []

    for index, action_id in enumerate(actions, start=1):
        action_definition = ACTION_CATALOG[action_id]

        steps.append(
            {
                "order": index,
                "id": action_id,
                "name": action_definition["name"],
                "description": action_definition["description"],
                "type": action_definition["type"],
                "script": action_definition["script"],
            }
        )

    plan = {
        "pipeline_id": intent,
        "name": intent.replace("_", " ").title(),
        "description": f"Generated execution plan for intent: {intent}",
        "requires_approval": decision.get("requires_approval", True),
        "steps": steps,
    }

    validate_execution_plan(plan)

    return plan