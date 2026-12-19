# Frontend Skills Shared Contracts (v1.0.1)

This document defines shared governance contracts for `frontend-skills/*`. It does **not** replace domain criteria.
Domain criteria remain owned by each skill's source-of-truth references.

## 1) Canonical Finding Contract (minimum fields)

- `finding_id` (unique, skill-prefixed)
- `primary_skill` (single owner)
- `related_skills[]`
- `criterion_id` (from skill criteria source-of-truth) or `criterion_ref` when triage/related observation
- `title`
- `verification_status` (canonical): `Verified | Partially Verified | Needs Verification | Not Assessed | Not Applicable | Blocked | No Finding`
- `lifecycle_status` (local workflow state, optional): e.g. `Open | In Progress | Fixed | Accepted Risk | Retest Needed | Closed` (skill-local; do not confuse with verification)
- `severity` (canonical impact): `Critical | High | Medium | Low`
- `priority` (canonical fix order): `P0 | P1 | P2 | P3`
- `confidence` (canonical evidence strength): `High | Medium | Low`
- `applicability`: `Applicable | Not Applicable (reason)`
- `scope_ref` (screen/route/component/state/theme)
- `evidence[]` (source, location, measurement/observation, tool/version/env when relevant)
- `reproduction_steps[]`
- `observed_result` / `expected_result`
- `impact`
- `recommendation`
- `verification_after_fix`
- `referral` (optional): `{target_skill, reason, evidence_refs, status}`

### 1.1 Status model (decision)

- **Separate fields:** `verification_status` + `lifecycle_status`.
- `verification_status` uses the canonical enum above and is required for verdict/reporting.
- `lifecycle_status` is local to the skill workflow/template and MUST NOT replace verification_status.
- A finding may be `lifecycle_status=Fixed` but `verification_status=Needs Verification` until retested.

### 1.2 Canonical enums + local mapping

- Canonical reporting values MUST be used in final reports/aggregations.
- Skills may keep local labels, but must map them: e.g. `S0-S4 -> Critical..Low` (document mapping), `Confirmed/Probable/Unverified -> High/Medium/Low` confidence (or explicit mapping), token-severity `INFO` -> local-only/non-finding unless mapped.
- Do not compare/aggregate totals across skills before canonical mapping.

## 2) Referral / Deduplication

- One **Primary Owner** per finding. Other skills may add `Related` observations but must not duplicate the same verdict in totals.
- Referral statuses: `requested | accepted | not_applicable | blocked | completed`.
- Do not report referred result as confirmed until completed with evidence.
- `No Finding` only after scoped verification. `Not Assessed/Blocked/Needs Verification` are not Pass. `N/A` excluded from pass totals.

## 3) Ownership Matrix (summary)

- **UI Design Principles**: visual hierarchy/layout aesthetics/consistency/affordance (visual composition). Refers numeric contrast to Color Contrast.
- **Usability Heuristics**: task/flow learnability, feedback, user control, error prevention/recovery, efficiency.
- **Design System Tokens**: token definition/naming/alias/reference/theme architecture/adoption/hardcoded-token policy.
- **Responsive Layout**: spatial layout, breakpoints, reflow, overflow, container/viewport adaptation, safe areas.
- **Typography Readability**: font/type scale/readability/text spacing/resize/reflow-text behavior/RTL-bidi shaping.
- **Color Contrast**: color ratio measurement and WCAG contrast/use-of-color verdicts.
- **Forms UX**: form fields/labels/validation/submission/recovery/form-specific a11y & interaction.
- **Motion Microinteractions**: animation/transition/timing/reduced-motion/motion-trigger behavior.
- **Frontend Security**: XSS/DOM sinks, CSP/security headers, auth/token storage, CSRF/CORS, SRI, client secrets, and npm/lockfile SCA.
- **Frontend Architecture & Engineering**: modular layers, server/client state architecture, ADRs, functional state completeness, TypeScript/ESLint strictness, testing pyramid, semantic DOM/WAI-ARIA, externalized config, and Core Web Vitals/bundling.
- **Frontend Operations & Reliability**: Error Boundaries, RUM/OpenTelemetry browser instrumentation, Source Maps management, Web Vitals SLOs/Error Budgets, rollback/cache versioning, and CI/CD DORA/DevEx metrics.

## 4) Metrics rules

- Do not convert `Not Assessed`/`Blocked` to Pass. `N/A` is excluded from pass totals.
- Coverage/Readiness must state scope and denominator. No global "compliant/10-10" claim without declared scope + evidence.

## 5) Boundary Routing Matrix (authoritative, by root cause)

Use this when a case touches multiple skills. **Primary owner = root-cause owner**. Others use Related Observation + Referral (no duplicate primary verdict totals).

| Boundary case | Primary Owner (root cause) | Secondary / Related roles | Routing rule |
|---|---|---|---|
| Visual emphasis weak + numeric color-contrast failure (same element) | **Color Contrast Auditor** for ratio/compliance verdict (WCAG 1.4.3/1.4.6/1.4.11/1.4.1 as applicable) | UI Design Principles may add Related Observation for non-numeric visual emphasis only | No duplicate contrast verdict. UI MUST NOT guess/report numeric ratio. Name numeric issue "Color Contrast Ratio/Compliance"; non-numeric issue "Visual Emphasis Contrast (non-numeric)". |
| Hardcoded value causing visual inconsistency; root cause is token policy/architecture/adoption | **Design System Tokens Auditor** | UI Design Principles records Related Observation for visual impact only | One primary finding owned by Tokens. UI does not issue token-policy verdict; may reference visual symptom and referral. |
| WCAG 1.4.4 Resize Text / 1.4.10 Reflow / 1.4.12 Text Spacing | **Root-cause owner:** Responsive Layout for spatial/container/viewport overflow-reflow; Typography for text resize/spacing/text reflow behavior | UI Design Principles = triage only | UI triage uses Related Observation + Referral (not primary finding). No final UI-owned verdict for these criteria when owned by Responsive/Typography. |
| Target Size / Focus Visibility / Focus Not Obscured (2.5.8/2.4.7/2.4.11) | **Root-cause owner:** Responsive Layout for spatial hit-area/obscured-by-layout/viewport placement; Forms for form-control-specific interaction cause; Usability for task-flow impact cause | UI Design Principles = triage/related visual observation only | One primary finding by root cause. Others add Related Observation/Referral; no duplicate totals. |
| RTL/LTR issue (same location may include bidi text + layout mirror + form field behavior) | **Root-cause owner:** Typography for shaping/bidi/mixed-direction/text direction; Responsive for layout mirroring/alignment/overflow; Forms for form-field/input localization behavior | UI Design Principles = visual consistency triage/related only | Split by root cause only when causes/impacts differ; otherwise one primary finding + referrals. |
| UI state issue (Loading/Empty/Error/Focus/Disabled/Success etc.) | **Root-cause owner by defect type:** UI Design (visual consistency/hierarchy/affordance), Usability (task understanding/control/recovery), Forms (field validation/submission/recovery), Motion (animation/reduced-motion feedback), Frontend Architecture & Engineering (missing async/data-fetching state handling), Frontend Operations & Reliability (missing Error Boundary / production fallback) | Other relevant skills as Related only | Choose one primary owner based on root cause and user impact. Do not create parallel primary findings for same cause. |
| Form input validation / sanitization / security (XSS vs UX) | **Root-cause owner:** Frontend Security for XSS/DOM injection, CSRF, token/session exposure; Forms UX for validation feedback, inline errors, submission UX | Other skill adds Related Observation + Referral | Security owns vulnerability verdict; Forms UX owns usability/accessibility of error presentation. |
| Performance / Web Vitals (LCP, INP, CLS) in code vs production RUM | **Root-cause owner:** Frontend Architecture & Engineering for bundle splitting, image/font loading, render-blocking code; Frontend Operations & Reliability for RUM instrumentation, OTel `browser.web_vital`, and SLO burn-rate | Other skill adds Related Observation + Referral | Architecture & Engineering owns static code/build optimization; Operations & Reliability owns production telemetry and SLOs. |

## 6) Related Observation Record (for triage / non-owner findings)

Use when a skill detects an issue outside its primary ownership (e.g., UI Design WCAG triage) or when contributing context only.

Required minimum fields:

- `observation_id` (unique, skill-prefixed, e.g. `UIP-OBS-001`)
- `observed_by_skill`
- `suspected_primary_owner`
- `boundary_case` (from matrix) / `criterion_ref`
- `scope_ref`
- `evidence[]`
- `status` (verification): `Needs Verification | Blocked | Not Assessed | Partially Verified` (not a confirmed primary verdict)
- `referral`: `{target_skill, reason, evidence_refs, status}` (required when outside ownership)
- `counted_in_primary_totals`: `false`
- `note`: short context/impact

Rules:

- Related Observation is **not** a primary Finding and MUST NOT be counted in primary finding totals.
- Promote to primary Finding only by the primary owner after verification.

## 7) Naming rule (contrast)

- Use **"Color Contrast Ratio/Compliance"** for numeric WCAG contrast measurement/verdict (Color Contrast Auditor).
- Use **"Visual Emphasis Contrast (non-numeric)"** for visual distinction/affordance emphasis observations (UI Design Principles) when not making numeric WCAG contrast claims.
- Avoid ambiguous label "contrast" alone in cross-skill reports.

## 8) Compatibility audit status (this pass)

- This pass confirmed ownership sections + reference-loading sections exist in all 8 frontend skills.
- Detailed template/field compatibility gaps are listed in the audit report delivered with this change (not auto-fixed in skill templates in this pass).
