# ملحق نموذج التهديدات (Threat Appendix) — api-integration-contract-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Contract drift/injection.

## التهديدات الخاصة بالمهارة

- Breaking API change without versioning
- Leaking secrets in examples
- Untrusted spec/input injection

## الضوابط الإلزامية

- Versioned contracts + compatibility notes
- No secrets in specs/examples
- Validate untrusted inputs

## شروط التصعيد/الإيقاف

- Breaking change without migration plan -> block
- Secret detected -> redact/rotate/escalate

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
