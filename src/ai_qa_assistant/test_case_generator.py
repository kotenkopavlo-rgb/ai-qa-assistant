
from ai_qa_assistant.qa_rules import get_qa_suggestions


def generate_test_cases(requirement, category=None):
    required_fields = [
        "feature",
        "preconditions",
        "action",
        "expected_result",
    ]

    suggestions = get_qa_suggestions(category)

    for field in required_fields:
        if field not in requirement or not requirement[field]:
            raise ValueError(
                f"Missing or empty required field: {field}"
            )

    test_case = {
        "type": "positive",
        "feature": requirement["feature"],
        "preconditions": requirement["preconditions"],
        "steps": [requirement["action"]],
        "expected_result": requirement["expected_result"],
        "source": "requirement_based",
        "status": "needs_clarification",
    }

    return {
        "test_cases": [test_case],
        "suggestions": suggestions,
    }

