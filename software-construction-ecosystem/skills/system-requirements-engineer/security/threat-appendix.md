# ملحق نموذج التهديدات (Threat Appendix) — system-requirements-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Requirements injection/ambiguity.

## التهديدات الخاصة بالمهارة

- Accepting untraceable requirements
- Invented stakeholders/approvals
- Sensitive requirement leakage

## الضوابط الإلزامية

- REQ traceability required
- Label assumptions/unknowns
- No secrets/PII in examples; redact

## شروط التصعيد/الإيقاف

- Missing source -> block baseline
- PII in requirement artifact -> redact and escalate

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
