---
name: pmg-mvp-scope-cutting-razor
description: >-
  Use when: Engineering estimates for a proposed v1 exceed the target launch window or appetite by 2x or more. Applies systematic scope-cutting frameworks (MoSCoW, Walking Skeleton, and manual-first concierge tests) to trim bloated v1 builds down to a fast, high-learning Minimum Viable Product. Produces: Core Value Loop diagram showing the 3 to 5 essential v1 steps. | Kích hoạt khi cần: Cắt gọn phạm vi MVP không mất giá trị cốt lõi bằng Scope Razor - Áp dụng các khung tinh gọn phạm vi như MoSCoW, Walking Skeleton và thử nghiệm concierge thủ công để cắt giảm bản v1 cồng kềnh thành MVP gọn nhẹ, ra mắt nhanh và học hỏi tối đa..
---

# Cutting MVP Scope Without Losing Core Value Using the Scope Razor (Cắt gọn phạm vi MVP không mất giá trị cốt lõi bằng Scope Razor)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-mvp-scope-cutting-razor`
> **VI Summary:** Áp dụng các khung tinh gọn phạm vi như MoSCoW, Walking Skeleton và thử nghiệm concierge thủ công để cắt giảm bản v1 cồng kềnh thành MVP gọn nhẹ, ra mắt nhanh và học hỏi tối đa.

## 1. When to Use / Khi nào kích hoạt
- Engineering estimates for a proposed v1 exceed the target launch window or appetite by 2x or more.
- A team is debating which 'must-have' settings, integrations, or edge-case workflows can be deferred.
- Launching a risky new product bet where validating core user value matters more than polished automation.
- Running a pre-sprint scope-razor session to protect a fixed-time, variable-scope release.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Fix the timebox and flex the scope: never cut quality or reliability to hit a date; cut breadth instead.
- Ship a Walking Skeleton that completes the core end-to-end value loop, even if secondary steps are manual.
- Defer configuration, bulk actions, and admin dashboards until at least 10 real users hit the limitation.
- Every cut feature goes into a visible 'v1.1 Fast-Follow' bucket so stakeholders feel heard without bloating v1.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Proposed v1 Feature List** | Current list of epics or user stories with rough engineering effort estimates. |
| **Target Appetite / Deadline** | Fixed timebox or resource budget (e.g., 2 engineers for 4 weeks). |
| **Core Value Hypothesis** | The single primary job or aha-moment the MVP must prove. |
| **Quality & Compliance Floor** | Non-negotiable security, data integrity, or legal requirements that cannot be cut. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- 70% Capacity Cap: Must-Have MVP scope must fit within 70% of available sprint capacity to absorb unknowns.
- Single-Path Rule: Support one happy path cleanly in v1 (e.g., 1 OAuth provider, 1 export format, 1 default role) before adding variants.
- Manual-First Test: If an admin workflow runs fewer than 20 times in month one, do it manually instead of building UI.
- Minimum Viable != Broken: Never cut error handling, auth checks, or data backups in the name of MVP.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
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
