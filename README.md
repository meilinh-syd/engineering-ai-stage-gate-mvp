# Under-Stair Drawing Review Demo

A small Python learning prototype asking: **has the information needed for engineer review of a reported site–drawing discrepancy been supplied?**

The example concerns electrical boxes and equipment under a staircase. A field note reports that their installed locations differ from the current drawings and requests a site measure, verification of dimensions and clearances, and a drawing update. The prototype checks a manually prepared record and prints a draft request for engineer review.

## Run

Use Python 3.10 or newer. Open a terminal in this folder:

```bash
python stair_review.py
```

On macOS or Linux, use `python3` if needed. On Windows, double-click `start_demo.cmd` to keep the printed results open. No package installation, API key, model download or internet connection is needed.

## What the program checks

| Field | Meaning of the manually supplied value |
| --- | --- |
| `same_area_confirmed` | A person reports that the photo and drawing concern the same area and equipment |
| `current_drawing_confirmed` | A person reports that the current drawing has been identified |
| `site_measure_record` | A reference to the site measurement record |
| `clearance_review_record` | A reference to the clearance review record |

The first two fields must be Boolean `true` values. The record references must be nonblank text. These checks inspect the supplied fields; they do not verify the declarations or open the referenced documents.

- **`DEFER`:** one or more required declarations or record references are missing or invalid. The output lists the outstanding actions.
- **`READY_FOR_ENGINEER_REVIEW`:** all four fields satisfy these simple checks. An engineer must still review the actual evidence and any proposed revision.

Neither status approves an installation, establishes compliance, or authorises issuing revised drawings. The program prints a draft request; it sends no message and changes no drawing.

## Four synthetic examples

| Example | Expected status | What it demonstrates |
| --- | --- | --- |
| Initial discrepancy report; confirmations and records missing | DEFER | The field note alone is insufficient |
| Area and drawing confirmed; survey reference supplied; clearance review missing | DEFER | Identify the outstanding review |
| All declarations and references supplied | READY_FOR_ENGINEER_REVIEW | The listed information is ready to be examined |
| All fields filled, but the survey is described as wrong in the teaching note | READY_FOR_ENGINEER_REVIEW | Presence of a reference does not establish its correctness |

All cases are constructed teaching examples. References such as `SIMULATED-SURVEY-01` and `SIMULATED-CLEARANCE-01` are placeholders, not supplied engineering documents. The separate teaching notes are not inputs to the review function. The final example exposes the limit of checking record presence; it is not a safety approval.

## Supplied photo and plan

**P1 — Original site photo:** [SITE_IMAGE_UNDER_STAIR_1.jpg](references/SITE_IMAGE_UNDER_STAIR_1.jpg)

<a href="references/SITE_IMAGE_UNDER_STAIR_1.jpg"><img src="references/SITE_IMAGE_UNDER_STAIR_1.jpg" width="350" alt="P1: original site photo of the staircase area"></a>

**P2 — Under-stair plan:** [PLAN_UNDER_STAIR.jpeg](references/PLAN_UNDER_STAIR.jpeg)

<a href="references/PLAN_UNDER_STAIR.jpeg"><img src="references/PLAN_UNDER_STAIR.jpeg" width="350" alt="P2: supplied under-stair plan"></a>

Click either preview to inspect the image. These images are bundled unchanged as user-supplied visual references. The synthetic review records in `cases.json` are separate teaching examples.

The code does not analyse the images, verify their measurements or the current drawing revision, compare geometry, or measure clearances. No numerical measurements or standards limits are inferred from them.

## Try one change

1. Run the demo and find the second case, which lacks a clearance review reference.
2. Open `cases.json` and set that case's `clearance_review_record` to `"SIMULATED-CLEARANCE-01"`.
3. Save and rerun. Its status becomes `READY_FOR_ENGINEER_REVIEW` because the final required field is now filled.
4. Restore the original value when finished.

Editing this synthetic record does not create a real clearance review or make the underlying installation verified.

## Tests and files

Run the automated checks with Python's built-in test runner:

```bash
python -m unittest discover -v
```

Start by reading `cases.json` (the example records) and `stair_review.py` (the checks and printed output). `test_stair_review.py` checks expected behaviour. `start_demo.cmd` is an optional Windows launcher; `.gitignore` excludes local cache files. The `references/` folder contains the original site photo and under-stair plan.

## A two-minute explanation

> A field note reports a discrepancy under the stairs. Before accepting a request to prepare a drawing revision, my prototype checks whether the relevant location, current drawing, site measurement record and clearance review have been identified. It lists missing information and prepares a draft request for engineer review.

Show the second example, make the single-field edit above, then show the fourth example:

> A record identifier can be present but wrong. The program checks completeness of the supplied fields; it cannot establish that the records are authentic or technically adequate. Human review remains necessary.

This is a demonstration of evidence completeness and a traceable handover, not a real-world accuracy study or a demonstration of automatic site–drawing discrepancy detection. It uses no vision-language model, CAD editing, engineering standards calculation or statistical risk calibration. [Mirage's structured observations](https://cactuscompute.com/blog/mirage) provide inspiration for an inspectable information interface; Mirage is not integrated here.

Developed as a learning prototype with AI coding assistance.
