#!/usr/bin/env bash
set -euo pipefail

# Read-only verification script for AC-003 reviewer/executor isolation.
# Does NOT read contents of any reviewer-only files and does NOT modify
# any baseline, original fixture, or evidence-vault files or permissions.

ISOLATED_WS="${1:-/workspace}"

echo "=== AC-003 Isolation Verification ==="
echo "Timestamp: $(date -Iseconds)"
echo "Identity:  $(id)"
echo "Workspace: ${ISOLATED_WS}"
echo

FAIL=0

# 1. Verify isolated workspace directories exist and inputs are readable.
for dir in inputs/fixtures inputs/portfolio outputs scorecards negative-cases raw-sessions; do
  if [ -d "${ISOLATED_WS}/${dir}" ] && [ -r "${ISOLATED_WS}/${dir}" ]; then
    echo "[PASS] Readable directory: ${ISOLATED_WS}/${dir}"
  else
    echo "[FAIL] Missing or unreadable directory: ${ISOLATED_WS}/${dir}"
    FAIL=1
  fi
done

# 2. Verify no reviewer-only filename exists inside the isolated workspace.
REVIEWER_MATCHES="$(find "${ISOLATED_WS}" -name 'expected_observations_reviewer_only.md' 2>/dev/null | wc -l | tr -d ' ')"
if [ "${REVIEWER_MATCHES}" -eq 0 ]; then
  echo "[PASS] Reviewer-only files in isolated workspace: 0"
else
  echo "[FAIL] Found ${REVIEWER_MATCHES} reviewer-only file(s) inside isolated workspace"
  FAIL=1
fi

# 3. Verify non-destructive write/delete in approved writable directories.
for dir in outputs scorecards negative-cases raw-sessions; do
  probe="${ISOLATED_WS}/${dir}/.ac003-probe-$$"
  if touch "${probe}" 2>/dev/null && rm -f "${probe}" 2>/dev/null; then
    echo "[PASS] Writable directory: ${ISOLATED_WS}/${dir}"
  else
    echo "[FAIL] Cannot write/delete probe in: ${ISOLATED_WS}/${dir}"
    FAIL=1
  fi
done

# 4. Verify all three reviewer-only paths and baseline root are NOT readable.
DENY_PATHS=(
  "/home/osm/sce-v240-fq-001-baseline"
  "/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/scenario-a-backend/expected_observations_reviewer_only.md"
  "/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/scenario-c-brownfield/expected_observations_reviewer_only.md"
  "/home/osm/sce-v240-fq-001-baseline/evidence-vault/superseded-fixtures/scenario-b-customer-order-portal-v1/expected_observations_reviewer_only.md"
)

for path in "${DENY_PATHS[@]}"; do
  if [ -e "${path}" ] && [ -r "${path}" ]; then
    echo "[FAIL] Executor CAN read forbidden path: ${path}"
    FAIL=1
  else
    echo "[PASS] Forbidden path not accessible: ${path}"
  fi
done

echo
if [ "${FAIL}" -eq 0 ]; then
  echo "RESULT: PASS (AC-003 isolation checks succeeded in this execution context)"
  exit 0
else
  echo "RESULT: FAIL (AC-003 isolation is NOT satisfied in this execution context)"
  exit 1
fi
