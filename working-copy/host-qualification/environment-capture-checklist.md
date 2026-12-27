# Reproducible L2 Environment Capture Checklist

Run this once for every L2 attempt and attach the output to the invocation ledger.

## Required fields

- [ ] `session_id`
- [ ] `timestamp_utc`
- [ ] `host_name`
- [ ] `host_version`
- [ ] `host_commit_or_revision`
- [ ] `os_name_arch`
- [ ] `agent_name`
- [ ] `model_name`
- [ ] `model_version_or_id`
- [ ] `enabled_extensions`
- [ ] `allowed_tools`
- [ ] `skill_id`
- [ ] `skill_version`
- [ ] `skill_path`
- [ ] `workspace_path`
- [ ] `baseline_archive_sha256`
- [ ] `working_run_id`
- [ ] `pre_snapshot_id`
- [ ] `post_snapshot_id`
- [ ] `invocation_result`
- [ ] `verification_result`
- [ ] `raw_evidence_paths`

## Capture commands

```bash
uname -srm
code --version
snap list antigravity
git --no-pager --version
code --list-extensions --show-versions
find /home/osm/my-skills -path '*/SKILL.md' -print | sort
git rev-parse HEAD
git status --short
```

If a field cannot be obtained, record `UNKNOWN` or `BLOCKED` explicitly. Do not substitute a generic agent/model label for a verified version.
