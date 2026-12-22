# ملحق نموذج التهديدات (Threat Appendix) — security-engineering

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Security control gap.

## التهديدات الخاصة بالمهارة

- Missed threat surface
- Weak control claim without evidence
- Secret exposure in reports

## الضوابط الإلزامية

- Threat model + control mapping
- Evidence-backed findings
- Redact secrets/PII

## شروط التصعيد/الإيقاف

- Critical unresolved threat -> block
- Secret in artifact -> escalate

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
