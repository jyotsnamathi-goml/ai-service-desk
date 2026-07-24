#!/bin/sh
set -e

echo "=== [ENTRYPOINT] Executing Alembic database migrations (alembic upgrade head) ==="
alembic upgrade head
echo "=== [ENTRYPOINT] Migrations completed successfully ==="

echo "=== [ENTRYPOINT] Starting FastAPI application (Uvicorn) ==="
exec "$@"
