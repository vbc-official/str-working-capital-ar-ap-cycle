# Shortening Cash Conversion Cycles via AR/AP Terms and Collections (Rút ngắn chu kỳ chuyển đổi tiền mặt qua quản trị công nợ phải thu và phải trả)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-working-capital-ar-ap-cycle` | **License:** MIT

- **EN:** Optimizes Accounts Receivable (AR), Accounts Payable (AP), and inventory timing to shorten the Cash Conversion Cycle (CCC) and unlock trapped working capital without raising external debt or equity.
- **VI:** **Rút ngắn chu kỳ chuyển đổi tiền mặt qua quản trị công nợ phải thu và phải trả** - Tối ưu hóa thời gian thu hồi công nợ (AR), kỳ hạn thanh toán (AP) và vòng quay tồn kho để rút ngắn Chu kỳ chuyển đổi tiền mặt (CCC), giải phóng vốn lưu động mà không cần vay hay gọi vốn.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Shortening Cash Conversion Cycles via AR/AP Terms and Collections** (**Rút ngắn chu kỳ chuyển đổi tiền mặt qua quản trị công nợ phải thu và phải trả**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- A profitable or fast-growing business is experiencing cash crunches due to slow customer payments.
- Auditing B2B invoicing, collections, and vendor payment terms to free up immediate bank liquidity.
- Managing working capital in agencies, wholesalers, hardware, or enterprise SaaS with Net 60/90 customers.

**Sample Prompts (EN / VI):**
- *"Use `str-working-capital-ar-ap-cycle` to execute Shortening Cash Conversion Cycles via AR/AP Terms and Collections for my current project."*
- *"Áp dụng skill `str-working-capital-ar-ap-cycle` (Rút ngắn chu kỳ chuyển đổi tiền mặt qua quản trị công nợ phải thu và phải trả) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Shortening Cash Conversion Cycles via AR/AP Terms and Collections."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Cash trapped in overdue receivables is an interest-free loan to your customers; collect faster than you pay.
- Measure Days Sales Outstanding (DSO), Days Payable Outstanding (DPO), and Days Inventory Outstanding (DIO) monthly.
- Automate invoicing and dunning sequences while reserving custom Net 60/90 terms only for large enterprise deals with compensating pricing.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **AR & AP Aging Reports** | Open invoices and vendor bills bucketed by Current, 1-30, 31-60, 61-90, and 90+ days. |
| **Credit & Payment Terms** | Standard customer payment terms (Due on Receipt, Net 15/30/60) and supplier terms. |
| **Annualized Revenue & COGS** | Trailing 12-month credit sales and COGS for DSO/DPO/DIO calculation. |
| **Billing Workflow** | Current invoice generation, PO/portal submission, and collections follow-up process. |

**Sample JSON Payload (`input.json`):**
```json
{
  "AR & AP Aging Reports": "<Open invoices and vendor bills bucketed by Curre>",
  "Credit & Payment Terms": "<Standard customer payment terms (Due on Receipt,>",
  "Annualized Revenue & COGS": "<Trailing 12-month credit sales and COGS for DSO/>",
  "Billing Workflow": "<Current invoice generation, PO/portal submission>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Compute Baseline Cash Conversion Cycle
  - Calculate DSO = (Average AR / Credit Sales) * 365, DPO = (Average AP / COGS) * 365, and DIO (if physical goods).
  - Compute Cash Conversion Cycle (CCC = DIO + DSO - DPO) to quantify how many days cash is tied up.

### Step 2: Triage Overdue AR Aging Buckets
  - Rank all invoices > 30 days past due by dollar amount and assign an immediate collections owner.
  - Resolve root administrative blockers (missing PO numbers, wrong billing contact, unapproved vendor portal setup).

### Step 3: Accelerate Invoicing and Collections Cadence
  - Eliminate billing lag by issuing invoices immediately on contract signature or milestone completion.
  - Deploy automated reminders (7 days pre-due, due date, +7, +15, +30 days) and offer frictionless ACH/card links.

### Step 4: Restructure Customer and Vendor Terms
  - Shift new SMB/mid-market contracts to upfront annual, credit card auto-pay, or Net 15 terms.
  - Negotiate vendor terms from Due on Receipt to Net 30/45 and schedule AP runs twice monthly instead of paying early.

### Step 5: Quantify Unlocked Cash and Monitor Weekly
  - Calculate exact cash freed from each 5-day reduction in DSO or 5-day increase in DPO.
  - Track % of AR > 60 days as a weekly finance KPI.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- DSO = (Ending or Average Accounts Receivable / Annualized Credit Sales) * 365.
- DPO = (Ending or Average Accounts Payable / Annualized COGS) * 365.
- Cash Conversion Cycle (CCC) = DIO + DSO - DPO. Cash Freed per Day Reduced = Annual Revenue / 365.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Paying vendor bills the day they arrive while waiting 60+ days for customers to pay.
- [!] Failing to register in an enterprise customer's procurement portal until 30 days after the invoice was due.
- [!] Granting Net 60 terms by default to small customers who would happily pay by card on Day 1.

### Verification Checklist
- [ ] Baseline DSO, DPO, DIO, and Cash Conversion Cycle scorecard
- [ ] Prioritized overdue AR collections action list
- [ ] Automated invoicing and 4-step dunning sequence templates
- [ ] Vendor AP term negotiation and twice-monthly payment schedule

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-working-capital-ar-ap-cycle.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-working-capital-ar-ap-cycle` (Windows) or `~/.gemini/config/plugins/str-working-capital-ar-ap-cycle` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-working-capital-ar-ap-cycle/` into `.agents/skills/str-working-capital-ar-ap-cycle` or `.claude/skills/str-working-capital-ar-ap-cycle`.

### Repository Layout / Cấu trúc tệp
```text
str-working-capital-ar-ap-cycle/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-working-capital-ar-ap-cycle/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
