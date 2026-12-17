#!/usr/bin/env bash
set -euo pipefail
if [ $# -lt 2 ]; then
  echo "Uso: $0 <db_dump_file> <files_tar_gz>"
  exit 1
fi
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
source .env

DB_DUMP="$1"
FILES_TAR="$2"

echo "==> Deteniendo backend y worker"
docker compose stop backend worker

echo "==> Restaurando DB"
docker compose exec -T db pg_restore -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" --clean --if-exists < "$DB_DUMP"

echo "==> Restaurando archivos"
tar -xzf "$FILES_TAR" -C "${STORAGE_ROOT}"

echo "==> Arrancando backend y worker"
docker compose start backend worker
echo "Restauración completa"
