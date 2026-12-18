# Standards and Design Guidance

## 1. Normative requirements versus heuristics

Use the project's declared conformance target. The following are distinct categories:

- **Normative:** WCAG success criteria and applicable platform requirements when the product claims that target.
- **Platform guidance:** official recommendations for implementing text scaling and native typography.
- **Design heuristics:** useful defaults for readability, hierarchy, measure, and numerical alignment. They are not automatic WCAG failures.
- **Project policy:** a design-system rule that may be stricter than a general recommendation. Identify it as project policy.

Do not transform a heuristic into a compliance finding.

## 2. WCAG 2.2 criteria relevant to this skill

### SC 1.4.4 — Resize Text (Level AA)

Except for captions and images of text, text can be resized without assistive technology up to 200% without loss of content or functionality.

Audit implications:

- Test text resizing to 200% and inspect text in controls, labels, navigation, dialogs, errors, and data views.
- Check clipping, overlap, obscured text, inaccessible controls, lost labels, and content that becomes unavailable.
- Record the exact resizing mechanism. A full-page browser zoom test is useful, but do not describe it as a text-only resize test.
- Do not treat a fixed pixel font declaration as an automatic failure; test the actual result.

### SC 1.4.10 — Reflow (Level AA)

Content must be presentable without loss of information or functionality and without requiring two-dimensional scrolling for:

- Vertically scrolling content at a width equivalent to 320 CSS pixels.
- Horizontally scrolling content at a height equivalent to 256 CSS pixels.

Exception: portions of content that require two-dimensional layout for use or meaning. Examples in W3C guidance include maps, diagrams, video, games, presentations, data tables (not individual cells), and interfaces where a toolbar must remain visible while manipulating content.

Audit implications:

- A 1280 CSS-pixel viewport at 400% zoom is equivalent to 320 CSS pixels; direct viewport emulation at 320 CSS pixels is also useful.
- Evaluate the page around a table or other exempt content. Do not mark the entire page exempt because one component is two-dimensional.
- Even inside a two-dimensional data table, inspect individual cell content for clipping and usability.
- Record exceptions and justify why two-dimensional layout is essential to the meaning or use of that component.

### SC 1.4.12 — Text Spacing (Level AA)

For content implemented using markup languages that support the relevant properties, no loss of content or functionality may occur when the following are set, without changing other style properties:

| Property | Test value |
|---|---:|
| Line height | At least 1.5 times font size |
| Spacing following paragraphs | At least 2 times font size |
| Letter spacing | At least 0.12 times font size |
| Word spacing | At least 0.16 times font size |

The criterion includes an exception for human languages and scripts that do not use one or more of these properties in written text. Apply script/language applicability carefully and record the rationale. Do not apply a Latin tracking override indiscriminately to connected Arabic text.

Audit implications:

- Apply the relevant overrides together; do not simultaneously change unrelated layout properties as part of the conformance test.
- Check for clipped/overlapping text, hidden text, broken controls, unavailable actions, and loss of content.
- Evaluate relevant languages and scripts separately where the applicable properties differ.
- A design using compact default spacing is not automatically a failure; the question is whether content/functionality survives the user override.

## 3. Typography heuristics — not compliance thresholds

### Base font size

There is no single universal WCAG minimum body size such as 12px, 14px, or 16px. Assess actual rendered legibility, purpose, font design, viewing conditions, device, user settings, and platform-specific design guidance. Flag unusually small text as a contextual usability concern only when evidence supports it.

### Line measure

The U.S. Web Design System describes 45–90 characters per line as a useful range for most lines and about 66 characters as a target for long text. Treat this as editorial/design guidance, not a WCAG threshold. Short labels, captions, dense data, large text, Arabic content, and narrow layouts may need different measures.

`ch` is a CSS font-relative unit based on the advance measure of the “0” glyph. `60ch` is not guaranteed to equal 60 visible characters, especially across fonts and scripts. Prefer measuring representative rendered content when reporting line length.

### Line height and hierarchy

A paragraph line-height around 1.4–1.6 and tighter heading line-height can be reasonable starting points, but context and actual rendered behavior matter. Do not fail solely for being outside these ranges. Confirm readability, overlap, density, and user-spacing resilience.

### Numeric alignment

`font-variant-numeric: tabular-nums` (or platform equivalent) can improve scanning of columns of amounts, quantities, dates, counters, and balances. It is a design recommendation, not a WCAG requirement. Confirm that the chosen font supports the feature and preserves localized numeral forms.

### Font families and weights

Minimize unnecessary font families and avoid weights that become faint at the actual rendered size. Confirm font files load, glyph coverage is adequate, and fallback fonts do not cause line-wrap shifts, missing characters, or broken shaping. Do not infer poor legibility from a font name alone.

## 4. Reference sources

Prefer the normative and official documentation below. Re-check links and current platform guidance when performing a later audit.

- W3C, WCAG 2.2 Recommendation: <https://www.w3.org/TR/WCAG22/>
- W3C WAI, Understanding SC 1.4.4 Resize Text: <https://www.w3.org/WAI/WCAG22/Understanding/resize-text>
- W3C WAI, Understanding SC 1.4.10 Reflow: <https://www.w3.org/WAI/WCAG22/Understanding/reflow>
- W3C WAI, Understanding SC 1.4.12 Text Spacing: <https://www.w3.org/WAI/WCAG22/Understanding/text-spacing>
- W3C, CSS Text Module Level 3: <https://www.w3.org/TR/css-text-3/>
- U.S. Web Design System, Typography: <https://designsystem.digital.gov/components/typography/>
- Android Developers, Grids and units: <https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units>
- Apple Human Interface Guidelines, Typography: <https://developer.apple.com/design/human-interface-guidelines/typography>
- Material Design 3, Typography: <https://m3.material.io/styles/typography>
- Nielsen Norman Group, Typography topic: <https://www.nngroup.com/topic/typography/>
