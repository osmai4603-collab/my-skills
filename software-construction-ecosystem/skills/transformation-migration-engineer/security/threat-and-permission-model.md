# Threat & Permission Model (Candidate)

Threats: data loss/corruption, partial migration, PII leakage, unauthorized prod mutation, non-idempotent rerun. Controls: least privilege, approval gates, dry-run, backup/snapshot, reconciliation, audit log, no secrets in output.
