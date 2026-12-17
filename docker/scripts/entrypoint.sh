#!/usr/bin/env bash
set -euo pipefail
mkdir -p "${STORAGE_ROOT}/uploads" "${STORAGE_ROOT}/quarantine/pending" \
         "${STORAGE_ROOT}/quarantine/rejected" "${STORAGE_ROOT}/thumbnails" \
         "${STORAGE_ROOT}/backups/db" "${STORAGE_ROOT}/backups/files"
exec "$@"
