# Repeatable Audit Protocol

## Phase 0 — Define the audit contract

Create a short scope statement before inspecting the implementation.

| Field | Record |
|---|---|
| Project/build | Product, branch/commit, build identifier |
| Platform | Web, Android, iOS, desktop; versions where known |
| Runtime | Browser/OS/device/emulator and relevant settings |
| Languages | Languages and writing systems actually in scope |
| Screens | Routes/views and key component types |
| States | Default, focus/active, expanded, error, empty, loading, long content |
| Target | Declared WCAG version/level or project-specific quality target |
| Tooling | Source inspection, browser devtools, automation, screenshots, device settings |
| Exclusions | Explicitly untested screens/platforms/states |

Do not infer a conformance claim from a project's use of accessibility libraries or a design-system name.

## Phase 1 — Discover and build coverage

1. Enumerate routes/screens from navigation, router definitions, app structure, and available product documentation.
2. Identify shared typography components and variants (body, heading, label, helper, error, badge, table cell, button, navigation, input).
3. Identify content stress cases: longest localized string, long words, URLs, account codes, currency values, validation text, multi-line titles, and dense tables.
4. Select representative screens and states. Prefer risk-based sampling, but list every screen not inspected.
5. Fill one row per screen/state in the coverage matrix. A shared component must be tested in more than one context if its container/layout differs materially.

## Phase 2 — Static and token inventory

Search for:

- Typography tokens and theme definitions.
- Font-family stacks, font files, preload declarations, `@font-face`, variable axes, and fallback handling.
- Font-size, font-weight, line-height, letter-spacing, word-spacing, text-transform, `font-variant-numeric`, max-width/measure.
- Fixed heights, `max-height`, `overflow:hidden`, `text-overflow`, line clamping, single-line constraints, and nowrap behavior on text-containing components.
- Platform scaling APIs and hard-coded sizes that bypass them.

Record source path and line/component for source findings. Where possible, collect runtime-computed styles too. Mark the source inventory incomplete if generated styles or remote themes cannot be inspected.

## Phase 3 — Rendered visual review

For each selected example:

1. Capture screen/route, state, viewport/device, scale setting, locale, and loaded font status.
2. Inspect hierarchy, line density, baseline alignment, text weight, truncation, clipping, fallback, and wrapping.
3. Use realistic representative data, not only short placeholder strings.
4. Compare repeated components for consistent role styling, while allowing justified contextual variants.
5. Check critical text in tables, totals, forms, validation feedback, navigation, dialogs, and action controls.

A screenshot proves only what is visible in that captured state. It does not prove behavior at other scales, on other platforms, or for unshown content.

## Phase 4 — Web accessibility resilience tests

### A. Resize Text — SC 1.4.4

1. Establish the baseline viewport and record the browser and zoom/text-size mechanism.
2. Increase rendered text to 200% using an available text-resize mechanism. If the browser/app does not offer text-only resizing, use the supported mechanism available and disclose it; do not conflate mechanisms.
3. Revisit headings, body copy, form labels, helper/error text, buttons, badges, tabs, tables, dialogs, menus, and sticky areas.
4. Check whether text is lost, clipped, hidden, overlapped, or whether functionality becomes unavailable.
5. Record exceptions such as captions/images of text only where they genuinely apply.

### B. Reflow — SC 1.4.10

1. For vertically scrolling content, test a 320 CSS-pixel-wide viewport equivalent. At 1280 CSS px initial width, 400% browser zoom provides the equivalent width; direct viewport emulation is a practical alternative.
2. For content intended to scroll horizontally, test the equivalent 256 CSS-pixel height.
3. Verify ordinary page content does not require two-dimensional scrolling and no information/functionality is lost.
4. Identify a component-level exception only if its use or meaning genuinely requires two-dimensional layout (for example, a data table or map).
5. Verify surrounding text and individual table-cell content still remain available and usable.
6. Record horizontal overflow source and whether it belongs to an essential 2D component or to ordinary page layout.

### C. Text Spacing — SC 1.4.12

Apply relevant overrides together without changing unrelated style properties:

```css
/* Illustrative test override for applicable text content. */
.audit-text-scope {
  line-height: 1.5 !important;
  margin-block-end: 2em !important;
  letter-spacing: 0.12em !important;
  word-spacing: 0.16em !important;
}
```

This is an illustration, not a universal one-selector implementation. The test harness must target the relevant paragraph/text styles, ensure paragraph spacing is applied after paragraphs, preserve the page's other style properties, and treat script applicability separately. For scripts that do not use one or more properties in written text, document the WCAG exception rationale and test the properties that do apply.

Inspect for lost text, overlap, clipping, cut-off controls, obscured actions, and broken layout. Do not mark the criterion as passed merely because the CSS override was injected; verify the outcome.

## Phase 5 — Native platform checks

### Android

- Verify text uses scalable font units (`sp`) rather than layout units (`dp`) or raw pixels for font sizing.
- Change the system font-size setting to representative larger settings supported by the tested OS and inspect the largest relevant setting.
- Test font scaling separately from display-size/density changes.
- Inspect Compose/View text max-lines, ellipsizing, fixed-height containers, buttons, dialogs, list rows, and dense data components.
- Record OS/API level, device/emulator, font scale, locale, and screenshots.

### iOS/iPadOS

- Verify use of Dynamic Type/system text styles or equivalent scalable custom-font metrics where appropriate.
- Test standard and accessibility text sizes using device Settings or the test harness.
- Inspect truncation, multiline labels, horizontally constrained inline content, tables/columns, navigation, dialogs, and meaningful icons accompanying enlarged text.
- Record OS version, device/simulator, content-size category, locale, and screenshots.

### Desktop/native desktop

- Identify the platform's user text scaling and zoom controls; do not assume web `rem` behavior applies.
- Test the largest supported user text setting and relevant display scaling.
- Record the application framework and actual setting used.

## Phase 6 — Arabic/RTL and localization stress tests

Use the scenario bank in `arabic-rtl-guide.md`. Test the same component with Arabic-only, English-only, and mixed-direction content where applicable. Verify font availability and visual shaping in the actual platform/browser. Do not rely on source inspection alone for glyph shape or punctuation placement.

## Phase 7 — Validate and report findings

1. Assign each issue a stable ID (`TRA-001`, `TRA-002`, ...).
2. State whether it is a confirmed rendered failure, source-supported risk, heuristic improvement, or external dependency.
3. Map to a WCAG criterion only where applicable and evidence supports the outcome.
4. Include exact route, state, component, environment, reproduction steps, observed/expected result, and evidence.
5. Assign severity and priority using `severity-and-priority.md`.
6. Add a fix and a retest procedure.
7. Reconcile test results with the coverage matrix and limitations.

## Exit conditions

An audit is complete only when the report states what was covered, what was not covered, which tests ran, their results, and the evidence quality. If runtime testing was unavailable, report a source-only review and use `Insufficient evidence` or `Ready with conditions` as appropriate; never imply a full rendered audit.
