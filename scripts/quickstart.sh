#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="398"
SKILL_SLUG="str-working-capital-ar-ap-cycle"
REPO_URL="https://github.com/vbc-official/str-working-capital-ar-ap-cycle.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "AR & AP Aging Reports" "Open invoices and vendor bills bucketed by Current, 1-30, 31-60, 61-90, and 90+ days."
  printf '  - %s: %s\n' "Credit & Payment Terms" "Standard customer payment terms (Due on Receipt, Net 15/30/60) and supplier terms."
  printf '  - %s: %s\n' "Annualized Revenue & COGS" "Trailing 12-month credit sales and COGS for DSO/DPO/DIO calculation."
  printf '  - %s: %s\n' "Billing Workflow" "Current invoice generation, PO/portal submission, and collections follow-up process."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Baseline DSO, DPO, DIO, and Cash Conversion Cycle scorecard"
  printf '%s\n' "2. [ ] Prioritized overdue AR collections action list"
  printf '%s\n' "3. [ ] Automated invoicing and 4-step dunning sequence templates"
  printf '%s\n' "4. [ ] Vendor AP term negotiation and twice-monthly payment schedule"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
