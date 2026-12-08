
import pytest

from ai_qa_assistant.qa_rules import SUPPORTED_CATEGORIES
from ai_qa_assistant.test_case_generator import generate_test_cases


def test_generates_positive_test_case():
    requirement = {
        "feature": "Health potion purchase",
        "preconditions": "Player has at least 100 coins",
        "action": "Buy one health potion for 100 coins",
        "expected_result": (
            "100 coins deducted and one health potion "
            "added to inventory"
        ),
    }

    result = generate_test_cases(requirement, category="purchase")

    assert len(result["test_cases"]) == 1
    assert result["test_cases"][0]["type"] == "positive"
    assert result["test_cases"][0]["preconditions"] == requirement["preconditions"]
    assert result["test_cases"][0]["steps"] == [requirement["action"]]
    assert result["test_cases"][0]["expected_result"] == requirement["expected_result"]
    assert result["test_cases"][0]["source"] == "requirement_based"
    assert result["test_cases"][0]["status"] == "needs_clarification"


def test_rejects_requirement_with_missing_fields():
    requirement = {
        "feature": "Health potion purchase",
        "preconditions": "Player has at least 100 coins",
        "action": "Buy one health potion for 100 coins",
    }

    with pytest.raises(ValueError):
        result = generate_test_cases(requirement, category="purchase")


def test_rejects_empty_expected_result():
    requirement = {
        "feature": "Health potion purchase",
        "preconditions": "Player has at least 100 coins",
        "action": "Buy one health potion for 100 coins",
        "expected_result": "",
    }

    with pytest.raises(ValueError):
        result = generate_test_cases(requirement, category="purchase")

def test_rejects_unsupported_category():
    requirement = {
        "feature": "Health potion purchase",
        "preconditions": "Player has at least 100 coins",
        "action": "Buy one health potion for 100 coins",
        "expected_result": "Potion added to inventory",
    }

    with pytest.raises(
        ValueError,
        match="^Unsupported category: crafting$",
    ):
        generate_test_cases(requirement, category="crafting")


def test_category_validation_precedes_requirement_validation():
    with pytest.raises(ValueError, match="Unsupported category: crafting"):
        generate_test_cases({}, category="crafting")

def test_rejects_missing_category():
    requirement = {
        "feature": "Health potion purchase",
        "preconditions": "Player has at least 100 coins",
        "action": "Buy one health potion for 100 coins",
        "expected_result": "Potion added to inventory",
    }

    with pytest.raises(ValueError, match="^Category is required$"):
        generate_test_cases(requirement, category="")


def test_rejects_omitted_category():
    requirement = {
        "feature": "Health potion purchase",
        "preconditions": "Player has at least 100 coins",
        "action": "Buy one health potion for 100 coins",
        "expected_result": "Potion added to inventory",
    }

    with pytest.raises(ValueError, match="^Category is required$"):
        generate_test_cases(requirement)

def test_generates_test_cases_and_suggestions():
    requirement = {
        "feature": "Health potion purchase",
        "preconditions": "Player has at least 100 coins",
        "action": "Buy one health potion for 100 coins",
        "expected_result": "Potion added to inventory",
    }

    result = generate_test_cases(requirement, category="purchase")

    assert len(result["test_cases"]) == 1
    assert len(result["suggestions"]) == 4

    assert result["test_cases"][0]["source"] == "requirement_based"
    assert result["suggestions"][0]["source"] == "rule_based_suggestion"

@pytest.mark.parametrize(
    "category",
    [category for category in SUPPORTED_CATEGORIES if category != "purchase"],
)
def test_generates_test_case_without_suggestions_for_unimplemented_category(category):
    requirement = {
        "feature": "Inventory inspection",
        "preconditions": "Player has an inventory",
        "action": "Open inventory",
        "expected_result": "Inventory items are displayed",
    }

    result = generate_test_cases(requirement, category=category)

    assert len(result["test_cases"]) == 1
    assert result["suggestions"] == []

