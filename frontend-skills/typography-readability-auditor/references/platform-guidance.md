# Platform Typography Guidance

## Web

- Prefer scalable typography tokens and relative sizing where they support user preferences; do not assume that using `rem` alone guarantees resize or reflow success.
- Inspect the computed size, font, line height, spacing, and actual container behavior.
- Avoid fixed heights on content containers unless overflow behavior intentionally preserves access to all content.
- Test line clamps, ellipses, nowrap, `overflow:hidden`, and nested flex/grid containers with realistic long text.
- Verify fallback font behavior after a font load failure and with every required script.
- Test browser zoom, text-only resizing where available, narrow viewport, and text-spacing overrides as separate conditions.
- For mixed-direction content, use semantic direction and isolation mechanisms where appropriate; inspect rendered punctuation and wrapping.

## Android

- Android documentation recommends `sp` (scalable pixels) for font sizes because it accounts for device and user font preferences; use `dp` for layout dimensions, not text size.
- Check both font-size preference and display-size settings; they are distinct user settings.
- Verify scaling at real runtime sizes. Do not assume one hard-coded scale factor accurately represents every OS version or device configuration.
- Inspect TextView/Compose text constraints, max lines, ellipsizing, line height, font padding, baseline alignment, and containers sized for the default font only.
- Record OS version, device density, font setting, display size, locale, and font family.

## iOS and iPadOS

- Prefer Dynamic Type/system text styles or custom fonts scaled through platform-supported metrics.
- Test standard and accessibility content-size categories, including the largest setting relevant to the product.
- Check whether layouts adapt: inline labels may need stacking, columns may need reduction, and truncation may need to be avoided or replaced with an accessible detail view.
- Inspect icons that carry meaning alongside enlarged text; they may need to scale as well.
- Record OS version, device, content-size category, locale, and font.

## Desktop applications

- First identify the declared desktop OS and UI framework. Find its documented text scaling/zoom mechanism and test that mechanism.
- Do not assume browser-specific WCAG viewport emulation applies to native desktop controls.
- Check user-configured font scaling, OS display scaling, text clipping in fixed-size dialogs, table rows, menus, and status areas.

## Cross-platform cautions

- Pixel, point, `dp`, and `sp` values are not interchangeable.
- A typography token does not prove a component respects that token; inspect overrides and final computed/rendered values.
- Different fonts and scripts have different glyph metrics. Re-check wrapping and line height when a fallback font is used.
- Do not prescribe a universal minimum font size. Base findings on actual legibility, user preference behavior, platform guidance, and context.
