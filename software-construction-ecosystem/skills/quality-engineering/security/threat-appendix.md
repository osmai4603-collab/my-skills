# ملحق نموذج التهديدات (Threat Appendix) — quality-engineering

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

False confidence.

## التهديدات الخاصة بالمهارة

- Fabricated test evidence
- Unsafe test data
- Flaky/non-deterministic gates

## الضوابط الإلزامية

- Evidence-linked test results
- Synthetic/approved test data
- Deterministic reruns

## شروط التصعيد/الإيقاف

- Missing evidence -> NOT VERIFIED
- Prod data in tests -> block

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
