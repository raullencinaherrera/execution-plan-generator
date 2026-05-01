from typing import Dict, List

from catalog.actions import ACTION_CATALOG


def validate_decision(decision: Dict) -> None:
    if not decision.get("intent"):
        raise ValueError("Decision must include an intent.")

    actions = decision.get("actions")

    if not actions or not isinstance(actions, list):
        raise ValueError("Decision must include a non-empty actions list.")

    for action in actions:
        if action not in ACTION_CATALOG:
            raise ValueError(f"Unsupported action: {action}")

        if not ACTION_CATALOG[action].get("safe", False):
            raise ValueError(f"Unsafe action is not allowed: {action}")


def validate_execution_plan(plan: Dict) -> None:
    if not plan.get("pipeline_id"):
        raise ValueError("Execution plan must include pipeline_id.")

    steps = plan.get("steps", [])

    if not steps:
        raise ValueError("Execution plan must include at least one step.")

    seen_orders: List[int] = []

    for step in steps:
        if "order" not in step:
            raise ValueError("Each step must include an order.")

        if step["order"] in seen_orders:
            raise ValueError(f"Duplicated step order: {step['order']}")

        seen_orders.append(step["order"])

        if step.get("id") not in ACTION_CATALOG:
            raise ValueError(f"Step references unsupported action: {step.get('id')}")