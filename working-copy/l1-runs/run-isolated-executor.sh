#!/usr/bin/env bash
set -euo pipefail

# Launches an isolated Docker container that mounts ONLY the non-reviewer
# isolated-executor-workspace and the AC-003 verification script.
# /home/osm/sce-v240-fq-001-baseline/ is NOT mounted at all.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ISOLATED_WS="${SCRIPT_DIR}/isolated-executor-workspace"
VERIFY_SCRIPT="${SCRIPT_DIR}/verify-ac003-isolation.sh"
IMAGE="${EXECUTOR_IMAGE:-ubuntu:24.04}"

if [ ! -d "${ISOLATED_WS}" ]; then
  echo "ERROR: Missing isolated workspace at ${ISOLATED_WS}" >&2
  exit 1
fi

if ! command -v docker >/dev/null 2>&1; then
  echo "ERROR: docker is not installed or not in PATH." >&2
  exit 1
fi

echo "Starting isolated container (${IMAGE})..."
echo "Mounted ONLY:"
echo "  - ${ISOLATED_WS} -> /workspace (rw)"
echo "  - ${VERIFY_SCRIPT} -> /usr/local/bin/verify-ac003-isolation.sh (ro)"
echo

exec docker run --rm -it \
  --name ac003-isolated-executor \
  --user "$(id -u):$(id -g)" \
  --mount "type=bind,source=${ISOLATED_WS},target=/workspace" \
  --mount "type=bind,source=${VERIFY_SCRIPT},target=/usr/local/bin/verify-ac003-isolation.sh,readonly" \
  -w /workspace \
  "${IMAGE}" \
  bash -c '/usr/local/bin/verify-ac003-isolation.sh /workspace; exec bash'
