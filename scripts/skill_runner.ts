import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
