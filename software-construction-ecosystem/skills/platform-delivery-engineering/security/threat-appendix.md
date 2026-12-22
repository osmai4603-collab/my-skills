# ملحق نموذج التهديدات (Threat Appendix) — platform-delivery-engineering

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Supply-chain/deploy risk.

## التهديدات الخاصة بالمهارة

- Unreviewed deploy action
- Secret leakage in CI/CD
- No rollback

## الضوابط الإلزامية

- Approval gates, least privilege
- Pinned deps/artifacts
- Rollback/runbook required

## شروط التصعيد/الإيقاف

- No rollback plan -> block
- Secret leak -> rotate/block

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
