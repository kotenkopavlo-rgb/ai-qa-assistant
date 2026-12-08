
SUPPORTED_CATEGORIES = (
    "purchase",
    "payment",
    "inventory",
    "reward",
    "authentication",
)


def validate_category(category=None):
    if not category:
        raise ValueError("Category is required")

    if category not in SUPPORTED_CATEGORIES:
        raise ValueError(f"Unsupported category: {category}")

    return category


def get_qa_suggestions(category=None):
    validate_category(category)

    qa_rules = {
        "purchase": [
            {
                "id": "PUR-001",
                "title": "Double click",
                "description": (
                    "Check whether double-clicking the purchase "
                    "button causes duplicate purchases."
                ),
                "source": "rule_based_suggestion",
                "status": "needs_clarification",
            },
            {
                "id": "PUR-002",
                "title": "Duplicate API request",
                "description": (
                    "Check whether repeating the same purchase "
                    "API request causes duplicate charges."
                ),
                "source": "rule_based_suggestion",
                "status": "needs_clarification",
            },
            {
                "id": "PUR-003",
                "title": "Concurrent API requests",
                "description": (
                    "Check how the system handles two simultaneous "
                    "purchase requests."
                ),
                "source": "rule_based_suggestion",
                "status": "needs_clarification",
            },
            {
                "id": "PUR-004",
                "title": "Insufficient balance",
                "description": (
                    "Check whether a purchase is rejected when "
                    "the player has insufficient funds."
                ),
                "source": "rule_based_suggestion",
                "status": "needs_clarification",
            },
        ]
    }

    if category not in qa_rules:
        return []

    return qa_rules[category]
