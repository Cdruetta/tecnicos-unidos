#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
source .env

STAMP=$(date +%F_%H%M%S)
BACKUP_DIR="${STORAGE_ROOT}/backups"
mkdir -p "$BACKUP_DIR/db" "$BACKUP_DIR/files"

echo "==> Backup DB"
docker compose exec -T db pg_dump -U "${POSTGRES_USER}" -Fc "${POSTGRES_DB}" \
  > "${BACKUP_DIR}/db/${POSTGRES_DB}_${STAMP}.dump"

echo "==> Backup files"
tar -czf "${BACKUP_DIR}/files/files_${STAMP}.tar.gz" \
  -C "${STORAGE_ROOT}" uploads thumbnails

echo "==> Limpieza > ${BACKUP_RETENTION_DAYS} días"
find "${BACKUP_DIR}/db"    -type f -mtime +${BACKUP_RETENTION_DAYS} -delete
find "${BACKUP_DIR}/files" -type f -mtime +${BACKUP_RETENTION_DAYS} -delete
echo "Backup OK: ${STAMP}"
