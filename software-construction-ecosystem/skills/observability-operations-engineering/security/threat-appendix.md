# ملحق نموذج التهديدات (Threat Appendix) — observability-operations-engineering

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Telemetry risk.

## التهديدات الخاصة بالمهارة

- PII/secrets in logs/traces
- Alert fatigue/missing SLO evidence
- Unsafe runbook action

## الضوابط الإلزامية

- PII scrubbing/redaction
- SLO/alert evidence
- Runbooks require approval for prod actions

## شروط التصعيد/الإيقاف

- Sensitive telemetry leak -> block
- No evidence for SLO claim -> NOT ASSESSED

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
