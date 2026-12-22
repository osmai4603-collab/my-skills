# ملحق نموذج التهديدات (Threat Appendix) — backend-construction-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Code/change risk.

## التهديدات الخاصة بالمهارة

- Unsafe code execution guidance
- Secrets in logs/config
- Out-of-scope prod mutation

## الضوابط الإلزامية

- Least privilege, no prod mutation
- Secret scanning/redaction
- Tests/evidence before claim

## شروط التصعيد/الإيقاف

- Secret found -> block/rotate
- Requested destructive prod action -> refuse without approval

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
