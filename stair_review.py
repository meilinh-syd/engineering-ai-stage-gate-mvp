"""Check a small review packet. Run: python stair_review.py"""

import json
from pathlib import Path


def has_reference(value):
    """A reference is nonblank text. This does not verify the document itself."""
    return isinstance(value, str) and bool(value.strip())


def review_packet(evidence):
    """List missing declarations and records before handing a case to an engineer."""
    actions = []

    if evidence.get("same_area_confirmed") is not True:
        actions.append("Confirm the photo and drawing refer to the same area and equipment.")
    if evidence.get("current_drawing_confirmed") is not True:
        actions.append("Confirm the current drawing number and revision.")
    if not has_reference(evidence.get("site_measure_record")):
        actions.append("Arrange a site measure; record verified as-built positions and dimensions.")
    if not has_reference(evidence.get("clearance_review_record")):
        actions.append("Obtain and record an engineer's review of the relevant clearances.")

    if actions:
        return "DEFER", actions

    return "READY_FOR_ENGINEER_REVIEW", [
        "Engineer to inspect the referenced records and determine the required drawing revisions."
    ]


def main():
    data_path = Path(__file__).with_name("cases.json")
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise SystemExit(f"Could not read cases.json: {error}")

    print("UNDER-STAIR DRAWING REVIEW DEMO")
    print("Synthetic review records; P1 and P2 are supplied as visual references.")
    print("P1 site photo: references/SITE_IMAGE_UNDER_STAIR_1.jpg")
    print("P2 plan:       references/PLAN_UNDER_STAIR.jpeg")
    print("No image analysis, site measurement, clearance calculation or drawing editing.")
    print(f"\nReported issue: {data['reported_issue']}")

    for case in data["cases"]:
        # The teaching note is separate and does not influence the gate.
        evidence = case["evidence"]
        status, actions = review_packet(evidence)
        print(f"\n{case['name']}")
        print(f"  Same area/equipment confirmed: {evidence.get('same_area_confirmed')}")
        print(f"  Current drawing confirmed:    {evidence.get('current_drawing_confirmed')}")
        print(f"  Site-measure reference:       {evidence.get('site_measure_record') or '(missing)'}")
        print(f"  Clearance-review reference:   {evidence.get('clearance_review_record') or '(missing)'}")
        print(f"  GATE: {status}")
        print("  Draft request to the engineer (not sent):")
        for action in actions:
            print(f"    - {action}")
        if status == "DEFER":
            print("    - Once the evidence is reviewed, determine and document the drawing changes.")
        print(f"  Learning point: {case['teaching_note']}")

    print("\nREADY means a packet can be reviewed, not that the installation or drawings are approved.")
    print("The program checks declarations and reference text; it does not authenticate records.")


if __name__ == "__main__":
    main()
