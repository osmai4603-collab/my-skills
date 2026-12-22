# ملحق نموذج التهديدات (Threat Appendix) — transformation-migration-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Migration harm.

## التهديدات الخاصة بالمهارة

- Data loss/corruption
- Non-idempotent rerun
- Unauthorized prod mutation

## الضوابط الإلزامية

- Backup/snapshot + rollback
- Idempotent steps + reconciliation
- Explicit approval gate

## شروط التصعيد/الإيقاف

- No rollback/approval -> block
- Reconciliation mismatch -> stop/escalate

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
