#!/usr/bin/env python3
"""Python runner and input validator for str-working-capital-ar-ap-cycle."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "398",
  "slug": "str-working-capital-ar-ap-cycle",
  "title": "Shortening Cash Conversion Cycles via AR/AP Terms and Collections",
  "description": "Optimizes Accounts Receivable (AR), Accounts Payable (AP), and inventory timing to shorten the Cash Conversion Cycle (CCC) and unlock trapped working capital without raising external debt or equity.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "AR & AP Aging Reports",
      "detail": "Open invoices and vendor bills bucketed by Current, 1-30, 31-60, 61-90, and 90+ days."
    },
    {
      "field": "Credit & Payment Terms",
      "detail": "Standard customer payment terms (Due on Receipt, Net 15/30/60) and supplier terms."
    },
    {
      "field": "Annualized Revenue & COGS",
      "detail": "Trailing 12-month credit sales and COGS for DSO/DPO/DIO calculation."
    },
    {
      "field": "Billing Workflow",
      "detail": "Current invoice generation, PO/portal submission, and collections follow-up process."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Compute Baseline Cash Conversion Cycle",
      "actions": [
        "Calculate DSO = (Average AR / Credit Sales) * 365, DPO = (Average AP / COGS) * 365, and DIO (if physical goods).",
        "Compute Cash Conversion Cycle (CCC = DIO + DSO - DPO) to quantify how many days cash is tied up."
      ]
    },
    {
      "stepTitle": "Triage Overdue AR Aging Buckets",
      "actions": [
        "Rank all invoices > 30 days past due by dollar amount and assign an immediate collections owner.",
        "Resolve root administrative blockers (missing PO numbers, wrong billing contact, unapproved vendor portal setup)."
      ]
    },
    {
      "stepTitle": "Accelerate Invoicing and Collections Cadence",
      "actions": [
        "Eliminate billing lag by issuing invoices immediately on contract signature or milestone completion.",
        "Deploy automated reminders (7 days pre-due, due date, +7, +15, +30 days) and offer frictionless ACH/card links."
      ]
    },
    {
      "stepTitle": "Restructure Customer and Vendor Terms",
      "actions": [
        "Shift new SMB/mid-market contracts to upfront annual, credit card auto-pay, or Net 15 terms.",
        "Negotiate vendor terms from Due on Receipt to Net 30/45 and schedule AP runs twice monthly instead of paying early."
      ]
    },
    {
      "stepTitle": "Quantify Unlocked Cash and Monitor Weekly",
      "actions": [
        "Calculate exact cash freed from each 5-day reduction in DSO or 5-day increase in DPO.",
        "Track % of AR > 60 days as a weekly finance KPI."
      ]
    }
  ],
  "rules": [
    "DSO = (Ending or Average Accounts Receivable / Annualized Credit Sales) * 365.",
    "DPO = (Ending or Average Accounts Payable / Annualized COGS) * 365.",
    "Cash Conversion Cycle (CCC) = DIO + DSO - DPO. Cash Freed per Day Reduced = Annual Revenue / 365."
  ],
  "pitfalls": [
    "Paying vendor bills the day they arrive while waiting 60+ days for customers to pay.",
    "Failing to register in an enterprise customer's procurement portal until 30 days after the invoice was due.",
    "Granting Net 60 terms by default to small customers who would happily pay by card on Day 1."
  ],
  "checklist": [
    "Baseline DSO, DPO, DIO, and Cash Conversion Cycle scorecard",
    "Prioritized overdue AR collections action list",
    "Automated invoicing and 4-step dunning sequence templates",
    "Vendor AP term negotiation and twice-monthly payment schedule"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
