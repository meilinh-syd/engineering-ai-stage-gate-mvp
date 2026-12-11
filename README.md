# Under-Stair Review Demo

I made this small project with AI coding assistance to practise Python using a familiar engineering problem: electrical boxes and equipment under stairs may be installed in different positions from those shown on a drawing.

The program reads made-up records, checks what information has been provided, and prints a draft request for engineer review.

## What it checks

There are four inputs in each record:

- `same_area_confirmed`: has someone confirmed that the photo and drawing show the same area and equipment?
- `current_drawing_confirmed`: has someone confirmed that the drawing is the current version?
- `site_measure_record`: has a site measurement record been listed?
- `clearance_review_record`: has a clearance review record been listed?

The first two values must be `true`. The last two must contain text.

**DEFER** means information is missing or invalid, so the program lists what is still needed.

**READY_FOR_ENGINEER_REVIEW** means the four inputs are filled in as expected. An engineer still needs to check the actual information. The program does not approve the installation, send messages or change drawings.

## Examples and limits

`cases.json` contains four made-up examples: an initial report, a partly completed record, a completed record, and a record with a wrong survey reference.

The last example still returns READY because the program only checks whether a reference is present. It cannot tell whether that reference is correct. This is one limit I wanted the demo to show.

## Run it

Use Python 3.10 or newer. Open a terminal in this folder and enter:

```bash
python stair_review.py
```

On macOS or Linux, use `python3` if needed. On Windows, you can double-click `start_demo.cmd`. No extra packages or internet connection are needed.

## Photo and plan

**P1 — Original site photo:** [SITE_IMAGE_UNDER_STAIR_1.jpg](references/SITE_IMAGE_UNDER_STAIR_1.jpg)

<a href="references/SITE_IMAGE_UNDER_STAIR_1.jpg"><img src="references/SITE_IMAGE_UNDER_STAIR_1.jpg" width="350" alt="P1: original site photo of the staircase area"></a>

**P2 — Under-stair plan:** [PLAN_UNDER_STAIR.jpeg](references/PLAN_UNDER_STAIR.jpeg)

<a href="references/PLAN_UNDER_STAIR.jpeg"><img src="references/PLAN_UNDER_STAIR.jpeg" width="350" alt="P2: supplied under-stair plan"></a>

These files are included unchanged as visual references. The code does not analyse the images, measure dimensions or check the drawing version. The made-up records are separate from the images.

## Try a small change

In the second example in `cases.json`, change `clearance_review_record` to `"SIMULATED-CLEARANCE-01"`. Save and run again: the status changes from DEFER to READY. Restore the original value afterwards.

This edit fills a demo field; it does not create a real clearance review.

## Run the tests

```bash
python -m unittest discover -v
```

`unittest` comes with Python. The tests check whether known inputs produce the expected results.

[Mirage](https://cactuscompute.com/blog/mirage) inspired the idea of passing structured observations to another program. This demo does not use Mirage.
