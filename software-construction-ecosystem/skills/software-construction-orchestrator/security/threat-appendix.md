# ملحق نموذج التهديدات (Threat Appendix) — software-construction-orchestrator

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Orchestration abuse.

## التهديدات الخاصة بالمهارة

- Prompt injection via artifacts
- Unauthorized skill enablement
- Cross-scope action

## الضوابط الإلزامية

- Registry disabled by default
- Profile/contract validation before dispatch
- No QG verdict authority

## شروط التصعيد/الإيقاف

- Unresolved profile conflict -> block
- Attempted auto-enable -> refuse

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
