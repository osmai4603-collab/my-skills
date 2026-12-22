# ملحق نموذج التهديدات (Threat Appendix) — solution-architecture-engineer

## السياسة المشتركة

Inherits ecosystem shared policy: `../../standards/SHARED-THREAT-AND-PERMISSION-POLICY.md`.
This appendix is skill-specific and does not weaken shared controls.

## مجال التركيز

Architecture hallucination/drift.

## التهديدات الخاصة بالمهارة

- Invented components/NFRs
- Boundary leakage into implementation
- Unvetted security assumptions

## الضوابط الإلزامية

- Traceable ADR/QAS + source register
- Ownership boundaries enforced
- Security handoff only, no verdict

## شروط التصعيد/الإيقاف

- Missing source for key decision -> block
- Out-of-scope implementation request -> refuse

## الأدلة

- Record rule/profile/contract refs used.
- Record approval for T2/T3 actions.
- Mark unknowns as `NOT ASSESSED`.

## الحالة

مسودة / NOT ASSESSED (P1-06 deepened baseline; requires P4 evaluation evidence).
