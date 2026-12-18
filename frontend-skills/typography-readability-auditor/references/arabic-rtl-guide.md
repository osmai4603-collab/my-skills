# Arabic and RTL Typography Audit Guide

## 1. Core principle

Arabic text must be evaluated as shaped text, not as isolated Unicode characters. Inspect the actual renderer, font, browser/OS, and content. Do not assume that a style declaration always produces the same visual outcome across engines.

## 2. Shaping and font coverage

Check:

- Initial, medial, final, and isolated contextual forms.
- Connected and non-connecting letter sequences.
- Lam-alef and other font-supported shaping/ligature behavior.
- Harakat/diacritics above and below letters, including clipping at line/container boundaries.
- Arabic punctuation and punctuation adjacent to Latin/digit runs.
- Correct glyph coverage in the primary font and fallback chain.
- Differences before and after webfont loading or when a font file is blocked.

A missing glyph, fallback mismatch, disconnected join, misplaced mark, or clipped diacritic is a finding only when actually observed or otherwise strongly evidenced.

## 3. Letter spacing and justification

- Do not apply a blanket rule that every positive `letter-spacing` on Arabic is forbidden.
- W3C CSS Text guidance explains that cursive scripts such as Arabic need special handling: ordinary gaps between joined typographic letter units can break connections; a user agent may use typographically appropriate elongation where supported, or suppress inter-letter spacing where it cannot preserve joins.
- Inspect the browser/engine's actual behavior and the selected font. If joins are broken, word boundaries distorted, or Arabic text visually damaged, report the reproduced result.
- Do not assume that `text-align: justify` is always invalid for Arabic. Inspect whether justification introduces gaps between joined letter units, whether word spacing becomes excessive, and whether line composition remains readable. Word-level distribution may be acceptable when shaping is preserved.
- Do not add tatweel characters mechanically to force line lengths. Their use is context-, font-, and typography-dependent.

## 4. Direction and mixed-direction strings

Test realistic examples such as:

- Arabic sentence with a Latin product name.
- Arabic sentence containing an email address or URL.
- Arabic sentence containing a phone number and extension.
- Account/reference IDs such as `INV-2026-0042`.
- Monetary amounts with currency codes/symbols and localized digits.
- Parentheses, brackets, percent signs, decimal separators, and punctuation adjacent to opposite-direction runs.

Inspect:

- Direction inheritance and explicit `dir`/equivalent declarations.
- Appropriate isolation of embedded opposite-direction text (for example semantic `bdi`/`dir` handling on web when suitable).
- Visual order of punctuation and digits.
- Cursor/input behavior in editable fields if it affects reading/entry.
- Wrapping at spaces, hyphens, slashes, and long unbreakable identifiers.

Do not recommend a single global direction for every component. Direction should match the content and interaction context.

## 5. Alignment and layout

- Prefer logical alignment (`start`/`end`) where a component must adapt to both directions.
- Verify icons, disclosure indicators, chevrons, and inline adornments do not create misleading reading order; icon mirroring may be a layout/icon concern and should be referred when outside typography scope.
- Test long Arabic labels and validation messages in narrow controls, buttons, badges, navigation, and tables.
- Do not force one line where wrapping improves readability; conversely, do not wrap identifiers in a way that changes their meaning.

## 6. Script-aware text-spacing test

SC 1.4.12 includes an exception for scripts/languages that do not use one or more text-spacing properties in written text. Make an explicit applicability decision for Arabic content. Do not mechanically force Latin-style letter tracking across connected Arabic text. Test line spacing, paragraph spacing, and word spacing where applicable; document the treatment of letter spacing based on the writing system and actual implementation.

## 7. Reporting Arabic findings

Every finding should include:

- Exact Arabic sample string or representative content (redact sensitive real data).
- Font family/file and fallback observed.
- Browser/OS/device and locale.
- Component, route, and state.
- Screenshot or reproduction steps showing the defect.
- Whether the issue is shaping, glyph coverage, bidi order, spacing, clipping, or wrapping.
- Whether it occurs in Arabic-only, mixed RTL/LTR, or both.
