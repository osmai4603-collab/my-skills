# Typography & Readability Auditor — 2.0.0

An evidence-based agent skill for reviewing typography systems and text readability across web, Android, iOS, and declared desktop platforms, with explicit Arabic/RTL and mixed-direction coverage.

## What's included

- `SKILL.md` — role, scope, workflow, non-negotiable rules, and required deliverables.
- `references/` — normative standards, repeatable procedure, platform guidance, Arabic/RTL guidance, evidence model, severity model, and detailed checklist.
- `assets/templates/` — ready-to-copy audit report, coverage matrix, and test matrix.
- `tests/acceptance-suite.md` — behavioral test cases for evaluating the skill itself.
- `CHANGELOG.md` — release notes.

## Use

Place the `typography-readability-auditor` folder in the agent's supported skills directory. Invoke it for a typography/readability review and provide the project files or workspace access. The skill does not require a particular framework or browser automation product; it must disclose when a check cannot be run.

## Scope boundary

This skill does not replace color-contrast, general responsive-layout, screen-reader, keyboard, or full accessibility audits. It does not modify project files unless explicitly instructed.

## Version

2.0.0 — substantive methodology revision. See `CHANGELOG.md`.
