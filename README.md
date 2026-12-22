# Delivery Issue Tracker

**Bao Do · TripleTen AI Automation capstone**

A locked gate explains why a driver stopped. It doesn’t tell a dispatcher whether the driver delivered the package. I built this workflow after encountering access problems on delivery routes.

## How the workflow works

1. I start the UiPath workflow manually. It reads driver reports from Gmail.
2. Gemini extracts the issue and package outcome into separate JSON fields.
3. UiPath records the result in Google Sheets so a person can review unresolved reports.

## Original test results

| Report | Observed result |
| --- | --- |
| 001 | Logged |
| 002 | Needs review |
| 003 | Needs review |

Three reports demonstrate the routing behavior. They are too small a sample to estimate classification accuracy or time saved.

## Example for a reviewer

Compare “The gate was locked, but I delivered to the customer at the entrance” with “The gate was locked.” Both describe access problems. Only the first confirms delivery. The second should remain unresolved until someone checks.

Save the example below as `demo.py` and run `python demo.py` with Python 3 to see the decision using synthetic, already extracted fields. The demo illustrates the review rule independently of Gemini and UiPath. It does not access Gmail or reproduce the original workflow.

## Next test

Process the same email twice and check whether its message ID prevents duplicate rows. Also test malformed JSON before using the workflow with live reports.

## Standalone Python example

```python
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
```
