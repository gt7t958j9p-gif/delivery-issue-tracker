"""Illustrate review routing after extraction using synthetic records."""


def route(issue, outcome):
    if not issue or outcome not in {"Delivered", "Returned"}:
        return "Needs review"
    return "Log report"


if __name__ == "__main__":
    examples = [
        ("Locked gate", "Delivered", "Log report"),
        ("Locked gate", None, "Needs review"),
        ("Business closed", "Unknown", "Needs review"),
    ]
    for issue, outcome, expected in examples:
        decision = route(issue, outcome)
        assert decision == expected
        print(issue, outcome, decision, sep=" | ")
