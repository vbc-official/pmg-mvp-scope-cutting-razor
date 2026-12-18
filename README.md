# Cutting MVP Scope Without Losing Core Value Using the Scope Razor (Cắt gọn phạm vi MVP không mất giá trị cốt lõi bằng Scope Razor)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-mvp-scope-cutting-razor` | **License:** MIT

- **EN:** Applies systematic scope-cutting frameworks (MoSCoW, Walking Skeleton, and manual-first concierge tests) to trim bloated v1 builds down to a fast, high-learning Minimum Viable Product.
- **VI:** **Cắt gọn phạm vi MVP không mất giá trị cốt lõi bằng Scope Razor** - Áp dụng các khung tinh gọn phạm vi như MoSCoW, Walking Skeleton và thử nghiệm concierge thủ công để cắt giảm bản v1 cồng kềnh thành MVP gọn nhẹ, ra mắt nhanh và học hỏi tối đa.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Cutting MVP Scope Without Losing Core Value Using the Scope Razor** (**Cắt gọn phạm vi MVP không mất giá trị cốt lõi bằng Scope Razor**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Engineering estimates for a proposed v1 exceed the target launch window or appetite by 2x or more.
- A team is debating which 'must-have' settings, integrations, or edge-case workflows can be deferred.
- Launching a risky new product bet where validating core user value matters more than polished automation.
- Running a pre-sprint scope-razor session to protect a fixed-time, variable-scope release.

**Sample Prompts (EN / VI):**
- *"Use `pmg-mvp-scope-cutting-razor` to execute Cutting MVP Scope Without Losing Core Value Using the Scope Razor for my current project."*
- *"Áp dụng skill `pmg-mvp-scope-cutting-razor` (Cắt gọn phạm vi MVP không mất giá trị cốt lõi bằng Scope Razor) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Cutting MVP Scope Without Losing Core Value Using the Scope Razor."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Fix the timebox and flex the scope: never cut quality or reliability to hit a date; cut breadth instead.
- Ship a Walking Skeleton that completes the core end-to-end value loop, even if secondary steps are manual.
- Defer configuration, bulk actions, and admin dashboards until at least 10 real users hit the limitation.
- Every cut feature goes into a visible 'v1.1 Fast-Follow' bucket so stakeholders feel heard without bloating v1.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Proposed v1 Feature List** | Current list of epics or user stories with rough engineering effort estimates. |
| **Target Appetite / Deadline** | Fixed timebox or resource budget (e.g., 2 engineers for 4 weeks). |
| **Core Value Hypothesis** | The single primary job or aha-moment the MVP must prove. |
| **Quality & Compliance Floor** | Non-negotiable security, data integrity, or legal requirements that cannot be cut. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Proposed v1 Feature List": "<Current list of epics or user stories with rough>",
  "Target Appetite / Deadline": "<Fixed timebox or resource budget (e.g., 2 engine>",
  "Core Value Hypothesis": "<The single primary job or aha-moment the MVP mus>",
  "Quality & Compliance Floor": "<Non-negotiable security, data integrity, or lega>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Isolate the Core Value Loop
  - Write down the shortest path from user entry to core value delivery in 3 to 5 steps.
  - Mark every feature outside this critical path as a candidate for deferral or manual substitution.

### Step 2: Apply the Four Scope-Cutting Levers
  - Replace automated backends with manual concierge/Wizard-of-Oz ops for low-volume v1 tasks (e.g., manual CSV import, email onboarding).
  - Cut multi-option settings, custom theming, self-serve billing, and bulk edit/export until post-validation.

### Step 3: Classify Remaining Items with MoSCoW
  - Assign Must-Have (breaks core loop if missing), Should-Have (important but workaround exists), Could-Have, and Won't-Have-Now.
  - Enforce a hard cap so Must-Have items consume <= 70% of the timebox, leaving 30% buffer for integration and bugs.

### Step 4: Validate the Cut MVP Against Quality Floor
  - Confirm the trimmed scope still meets security, privacy, and data-loss prevention standards.
  - Verify that telemetry is preserved so the team can measure whether the core hypothesis succeeded.

### Step 5: Communicate Cuts and Fast-Follow Triggers
  - Publish a two-column 'In v1 / Deferred to v1.1+' table with explicit trigger conditions for building each deferred item.
  - Lock the v1 backlog and begin execution.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 70% Capacity Cap: Must-Have MVP scope must fit within 70% of available sprint capacity to absorb unknowns.
- Single-Path Rule: Support one happy path cleanly in v1 (e.g., 1 OAuth provider, 1 export format, 1 default role) before adding variants.
- Manual-First Test: If an admin workflow runs fewer than 20 times in month one, do it manually instead of building UI.
- Minimum Viable != Broken: Never cut error handling, auth checks, or data backups in the name of MVP.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Cutting UX clarity and testing instead of cutting features, resulting in a buggy, unusable v1.
- [!] Labeling 90% of the backlog as 'Must-Have' during MoSCoW review.
- [!] Building full enterprise RBAC, audit logs, and billing portals before proving anyone wants the core workflow.
- [!] Failing to document deferred items, causing stakeholders to re-litigate scope every week.

### Verification Checklist
- [ ] Core Value Loop diagram showing the 3 to 5 essential v1 steps.
- [ ] MoSCoW-classified feature table with Must-Have effort fitting <= 70% of appetite.
- [ ] Manual/Concierge substitution plan for deferred operational workflows.
- [ ] v1.1 Fast-Follow backlog with data-driven triggers for when to build each cut item.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-mvp-scope-cutting-razor.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-mvp-scope-cutting-razor` (Windows) or `~/.gemini/config/plugins/pmg-mvp-scope-cutting-razor` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-mvp-scope-cutting-razor/` into `.agents/skills/pmg-mvp-scope-cutting-razor` or `.claude/skills/pmg-mvp-scope-cutting-razor`.

### Repository Layout / Cấu trúc tệp
```text
pmg-mvp-scope-cutting-razor/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-mvp-scope-cutting-razor/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
