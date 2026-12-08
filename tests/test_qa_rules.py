import pytest

from ai_qa_assistant.qa_rules import (
    SUPPORTED_CATEGORIES,
    get_qa_suggestions,
    validate_category,
)


def test_returns_purchase_suggestions():
    result = get_qa_suggestions("purchase")

    assert len(result) == 4

    assert result[0]["id"] == "PUR-001"

    for suggestion in result:
        assert suggestion["source"] == "rule_based_suggestion"
        assert suggestion["status"] == "needs_clarification"
        assert suggestion["title"]
        assert suggestion["description"]

    ids = [suggestion["id"] for suggestion in result]

    assert len(ids) == len(set(ids))

@pytest.mark.parametrize(
    "category",
    [category for category in SUPPORTED_CATEGORIES if category != "purchase"],
)
def test_returns_empty_list_for_supported_category_without_rules(category):
    result = get_qa_suggestions(category)

    assert result == []


@pytest.mark.parametrize("category", ["", None])
def test_rejects_missing_category(category):
    with pytest.raises(ValueError, match="^Category is required$"):
        validate_category(category)


def test_rejects_omitted_category():
    with pytest.raises(ValueError, match="^Category is required$"):
        get_qa_suggestions()


def test_rejects_unsupported_category():
    with pytest.raises(
        ValueError,
        match="^Unsupported category: crafting$",
    ):
        validate_category("crafting")


def test_supported_categories_are_immutable():
    assert isinstance(SUPPORTED_CATEGORIES, tuple)
