# ملحق نموذج التهديدات (Threat Appendix) — system-integration-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Integration replay/injection.

## التهديدات الخاصة بالمهارة

- Replay/duplicate side effects
- Untrusted payload mapping
- Credential leakage

## الضوابط الإلزامية

- Idempotency keys/retry rules
- Validate payloads/contracts
- Secrets via approved vault only

## شروط التصعيد/الإيقاف

- No idempotency for side effects -> block
- Credential exposure -> rotate/block

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
