#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
