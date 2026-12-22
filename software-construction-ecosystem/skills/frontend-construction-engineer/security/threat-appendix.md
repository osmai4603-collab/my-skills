# ملحق نموذج التهديدات (Threat Appendix) — frontend-construction-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

UI security/privacy risk.

## التهديدات الخاصة بالمهارة

- XSS-prone patterns
- PII leakage in telemetry/UI
- Unapproved dependency/use

## الضوابط الإلزامية

- Safe rendering/a11y/privacy notes
- No secrets in client
- Evidence for claims

## شروط التصعيد/الإيقاف

- Sensitive data in UI/log -> block
- Untrusted script/tooling -> escalate

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
