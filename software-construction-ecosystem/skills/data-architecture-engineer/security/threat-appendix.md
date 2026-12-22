# ملحق نموذج التهديدات (Threat Appendix) — data-architecture-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Data loss/unsafe migration design.

## التهديدات الخاصة بالمهارة

- Destructive schema change without rollback
- PII exposure in models
- Cross-boundary data ownership drift

## الضوابط الإلزامية

- No destructive prod action without approval
- Classify sensitive fields
- Migration/rollback plan required

## شروط التصعيد/الإيقاف

- Missing rollback -> block
- Unclassified PII -> block release

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
