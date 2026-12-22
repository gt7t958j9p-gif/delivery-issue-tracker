# Delivery Issue Tracker

**Bao Do · TripleTen AI Automation capstone**

A locked gate explains why a driver stopped. It doesn’t tell a dispatcher whether the driver delivered the package. I built this workflow after encountering access problems on delivery routes.

## How the workflow works

1. I start the UiPath workflow manually. It reads driver reports from Gmail.
2. Gemini extracts the issue and package outcome into separate JSON fields.
3. UiPath records the result in Google Sheets so a person can review unresolved reports.

## Inside UiPath

The prompt treats the report as data and uses Unknown when the driver leaves out the outcome.

![UiPath prompt separating the issue category from the reported package outcome](https://github.com/user-attachments/assets/b2e7d506-6d6d-41b2-b202-20279fc6054e)

## Original test results

| Report | Observed result |
| --- | --- |
| 001 | Logged |
| 002 | Needs review |
| 003 | Needs review |

Three reports demonstrate the routing behavior. They are too small a sample to estimate classification accuracy or time saved.

## Example for a reviewer

Compare “The gate was locked, but I delivered to the customer at the entrance” with “The gate was locked.” Both describe access problems. Only the first confirms delivery. The second should remain unresolved until someone checks.

Download [demo.py](demo.py) and run `python demo.py` from its folder with Python 3 to see the decision using synthetic, already extracted fields. The demo illustrates the review rule independently of Gemini and UiPath. It does not access Gmail or reproduce the original workflow.

## Next test

Process the same email twice and check whether its message ID prevents duplicate rows. Also test malformed JSON before using the workflow with live reports.

