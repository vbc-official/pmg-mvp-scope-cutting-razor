#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="256"
SKILL_SLUG="pmg-mvp-scope-cutting-razor"
REPO_URL="https://github.com/vbc-official/pmg-mvp-scope-cutting-razor.git"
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
  printf '  - %s: %s\n' "Proposed v1 Feature List" "Current list of epics or user stories with rough engineering effort estimates."
  printf '  - %s: %s\n' "Target Appetite / Deadline" "Fixed timebox or resource budget (e.g., 2 engineers for 4 weeks)."
  printf '  - %s: %s\n' "Core Value Hypothesis" "The single primary job or aha-moment the MVP must prove."
  printf '  - %s: %s\n' "Quality & Compliance Floor" "Non-negotiable security, data integrity, or legal requirements that cannot be cut."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Core Value Loop diagram showing the 3 to 5 essential v1 steps."
  printf '%s\n' "2. [ ] MoSCoW-classified feature table with Must-Have effort fitting <= 70% of appetite."
  printf '%s\n' "3. [ ] Manual/Concierge substitution plan for deferred operational workflows."
  printf '%s\n' "4. [ ] v1.1 Fast-Follow backlog with data-driven triggers for when to build each cut item."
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
