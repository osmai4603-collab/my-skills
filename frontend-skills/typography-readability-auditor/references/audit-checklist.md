# Typography & Readability Audit Checklist

Use this checklist with the protocol. Mark every item `PASS`, `FAIL`, `PARTIAL`, `N/A` (reason), or `NOT TESTED`.

## A. Scope and coverage

- [ ] Platforms, versions, browsers, viewports, languages/scripts, and WCAG/project target are recorded.
- [ ] Routes/screens and representative states are listed.
- [ ] Forms, tables, dialogs, errors, empty/loading states, and long-content cases are sampled where present.
- [ ] Untested screens, components, locales, and states are explicitly listed.

## B. Typography inventory

- [ ] Font families, files, fallback stack, weights, styles, and variable axes are recorded.
- [ ] Actual computed/rendered values are distinguished from token declarations.
- [ ] Type roles and hierarchy are coherent and traceable to a design system where one exists.
- [ ] Font loading failures and required glyph coverage are checked.
- [ ] Fixed heights, clipping, ellipsis, line clamps, nowrap, and overflow constraints are inspected.

## C. Readability and hierarchy

- [ ] Headings, body text, labels, helper/error text, controls, badges, tables, and amounts are reviewed.
- [ ] Small/light/condensed text is evaluated in its actual context rather than against an invented global minimum.
- [ ] Line measure is appropriate to content type, font, language, and viewport.
- [ ] Line height and paragraph spacing support reading and survive applicable user overrides.
- [ ] Long words, identifiers, URLs, localized strings, and error text wrap or remain accessible.
- [ ] Visual hierarchy does not depend on color alone (refer contrast/color semantics when needed).
- [ ] Numeric columns are reviewed for alignment; `tabular-nums` is treated as an optional contextual aid.

## D. WCAG 2.2 web checks (where applicable)

- [ ] SC 1.4.4: text resized to 200%; no content/functionality loss; mechanism recorded.
- [ ] SC 1.4.10: vertical content tested at 320 CSS px equivalent; no unnecessary two-dimensional scrolling or loss.
- [ ] SC 1.4.10: horizontal-scrolling content tested at 256 CSS px equivalent where applicable.
- [ ] SC 1.4.10 exceptions are component-specific and justified; surrounding page and table cells are still checked.
- [ ] SC 1.4.12: line-height 1.5, paragraph spacing 2×, letter spacing 0.12×, and word spacing 0.16× tested where applicable.
- [ ] SC 1.4.12 overrides were applied together without unrelated style changes.
- [ ] Language/script applicability decisions are documented; Arabic tracking is not blindly overridden.
- [ ] Every criterion has a separate result and evidence.

## E. Arabic/RTL and localization

- [ ] Arabic joining forms and ligatures render correctly.
- [ ] Diacritics are not clipped or detached.
- [ ] Primary and fallback fonts contain all required glyphs.
- [ ] Arabic + Latin, URLs, email, phone, IDs, amounts, punctuation, and brackets are tested.
- [ ] Direction and isolation preserve visual order of opposite-direction runs.
- [ ] Logical start/end alignment is used where direction must adapt.
- [ ] `letter-spacing` and justification are evaluated by rendered result, not blanket rule.
- [ ] Long Arabic labels/messages wrap without clipping or breaking identifiers.

## F. Platform scaling

- [ ] Web text resizing and reflow are tested independently.
- [ ] Android font sizes use `sp` or equivalent scalable platform behavior and larger system text is tested.
- [ ] iOS uses Dynamic Type or equivalent scaling where appropriate and accessibility sizes are tested.
- [ ] Desktop text scaling/zoom is identified and tested for the declared platform.
- [ ] Settings, versions, and device/environment details are recorded.

## G. Evidence and report quality

- [ ] Every finding has a unique ID, type, severity, priority, and confidence.
- [ ] Every finding has an exact screen/state/component and reproduction steps.
- [ ] Evidence references are traceable and redact sensitive data.
- [ ] Code-only risks are not described as confirmed rendered failures.
- [ ] WCAG failures are based on tested outcomes, not CSS pattern matching.
- [ ] PASS, FAIL, PARTIAL, N/A, and NOT TESTED are used correctly.
- [ ] N/A and NOT TESTED are not counted as passes.
- [ ] Remediation and retest acceptance conditions are actionable.
- [ ] Final conclusion is limited to the tested scope.
