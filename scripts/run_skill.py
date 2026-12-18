#!/usr/bin/env python3
"""Python runner and input validator for pmg-mvp-scope-cutting-razor."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "256",
  "slug": "pmg-mvp-scope-cutting-razor",
  "title": "Cutting MVP Scope Without Losing Core Value Using the Scope Razor",
  "description": "Applies systematic scope-cutting frameworks (MoSCoW, Walking Skeleton, and manual-first concierge tests) to trim bloated v1 builds down to a fast, high-learning Minimum Viable Product.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Proposed v1 Feature List",
      "detail": "Current list of epics or user stories with rough engineering effort estimates."
    },
    {
      "field": "Target Appetite / Deadline",
      "detail": "Fixed timebox or resource budget (e.g., 2 engineers for 4 weeks)."
    },
    {
      "field": "Core Value Hypothesis",
      "detail": "The single primary job or aha-moment the MVP must prove."
    },
    {
      "field": "Quality & Compliance Floor",
      "detail": "Non-negotiable security, data integrity, or legal requirements that cannot be cut."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Isolate the Core Value Loop",
      "actions": [
        "Write down the shortest path from user entry to core value delivery in 3 to 5 steps.",
        "Mark every feature outside this critical path as a candidate for deferral or manual substitution."
      ]
    },
    {
      "stepTitle": "Apply the Four Scope-Cutting Levers",
      "actions": [
        "Replace automated backends with manual concierge/Wizard-of-Oz ops for low-volume v1 tasks (e.g., manual CSV import, email onboarding).",
        "Cut multi-option settings, custom theming, self-serve billing, and bulk edit/export until post-validation."
      ]
    },
    {
      "stepTitle": "Classify Remaining Items with MoSCoW",
      "actions": [
        "Assign Must-Have (breaks core loop if missing), Should-Have (important but workaround exists), Could-Have, and Won't-Have-Now.",
        "Enforce a hard cap so Must-Have items consume <= 70% of the timebox, leaving 30% buffer for integration and bugs."
      ]
    },
    {
      "stepTitle": "Validate the Cut MVP Against Quality Floor",
      "actions": [
        "Confirm the trimmed scope still meets security, privacy, and data-loss prevention standards.",
        "Verify that telemetry is preserved so the team can measure whether the core hypothesis succeeded."
      ]
    },
    {
      "stepTitle": "Communicate Cuts and Fast-Follow Triggers",
      "actions": [
        "Publish a two-column 'In v1 / Deferred to v1.1+' table with explicit trigger conditions for building each deferred item.",
        "Lock the v1 backlog and begin execution."
      ]
    }
  ],
  "rules": [
    "70% Capacity Cap: Must-Have MVP scope must fit within 70% of available sprint capacity to absorb unknowns.",
    "Single-Path Rule: Support one happy path cleanly in v1 (e.g., 1 OAuth provider, 1 export format, 1 default role) before adding variants.",
    "Manual-First Test: If an admin workflow runs fewer than 20 times in month one, do it manually instead of building UI.",
    "Minimum Viable != Broken: Never cut error handling, auth checks, or data backups in the name of MVP."
  ],
  "pitfalls": [
    "Cutting UX clarity and testing instead of cutting features, resulting in a buggy, unusable v1.",
    "Labeling 90% of the backlog as 'Must-Have' during MoSCoW review.",
    "Building full enterprise RBAC, audit logs, and billing portals before proving anyone wants the core workflow.",
    "Failing to document deferred items, causing stakeholders to re-litigate scope every week."
  ],
  "checklist": [
    "Core Value Loop diagram showing the 3 to 5 essential v1 steps.",
    "MoSCoW-classified feature table with Must-Have effort fitting <= 70% of appetite.",
    "Manual/Concierge substitution plan for deferred operational workflows.",
    "v1.1 Fast-Follow backlog with data-driven triggers for when to build each cut item."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
