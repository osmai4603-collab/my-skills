# ملحق نموذج التهديدات (Threat Appendix) — domain-modeling-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Domain-model hallucination.

## التهديدات الخاصة بالمهارة

- Invented business rules
- Incorrect bounded-context merge
- Sensitive domain data exposure

## الضوابط الإلزامية

- Evidence/provenance for rules
- Conflict blocks affected decision
- No production data dumps

## شروط التصعيد/الإيقاف

- No evidence for invariant -> NOT ASSESSED/blocked
- Policy conflict -> escalate to domain/legal owner

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
