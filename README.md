# Delivery Issue Tracker

**Bao Do · TripleTen AI Automation capstone**

A locked gate explains why a driver stopped. It doesn’t tell a dispatcher whether the driver delivered the package. I built this workflow after encountering access problems on delivery routes.

## [Watch the 35-second walkthrough on LinkedIn](https://www.linkedin.com/feed/update/urn:li:activity:7541364942025801741/)

This illustrated example compares two reports about a locked gate. One confirms a return. The other leaves the package outcome unclear and triggers a review.

## From email to review

1. I start the UiPath workflow manually. It reads driver reports from Gmail.
2. Gemini extracts the issue and package outcome into separate JSON fields.
3. UiPath records the result in Google Sheets so a person can review unresolved reports.

## Inside UiPath

The prompt treats the report as data and uses Unknown when the driver leaves out the outcome.

![UiPath prompt separating the issue category from the reported package outcome](https://github.com/user-attachments/assets/b2e7d506-6d6d-41b2-b202-20279fc6054e)

## UiPath test results

| Report | What the driver reported | Observed result |
| --- | --- | --- |
| 001 | A gate blocked access and the driver returned the package | Logged as returned |
| 002 | The school was closed. The report omitted the package outcome. | Flagged for review |
| 003 | Both the issue and the package outcome were unclear | Flagged for review |

The first run added **3 rows and raised 2 alerts**. Both flagged reports remained visible in Google Sheets for follow-up.

- **Repeat run** — I processed the same reports again and found no duplicate rows.
- **Error handling** — I simulated a failure. UiPath logged the failed message ID and continued with the next email.

These three reports demonstrate the routing behavior. They are too small a sample to estimate classification accuracy or time saved.

## Try the review rule in Python

Compare “The gate was locked, but I delivered to the customer at the entrance” with “The gate was locked.” Both describe access problems. Only the first confirms delivery. The second should remain unresolved until someone checks.

Download [demo.py](demo.py) and run `python demo.py` from its folder with Python 3 to see the decision using synthetic, already extracted fields. The demo illustrates the review rule independently of Gemini and UiPath. It does not access Gmail or reproduce the original workflow.

The demo checks three synthetic cases. A locked gate with a confirmed delivery produces `Log report`. The same issue with a missing outcome and a closed business with an unknown outcome each produce `Needs review`.

## Next test

Feed the workflow malformed JSON and check that it logs the affected message ID, avoids writing an incomplete row and continues with the next report.
