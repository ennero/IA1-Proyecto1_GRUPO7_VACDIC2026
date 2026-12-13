#!/usr/bin/env bash
set -euo pipefail

root_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$root_dir"

if ! command -v docker >/dev/null 2>&1 || ! docker compose version >/dev/null 2>&1; then
  echo "Se requiere Docker con el complemento Docker Compose v2." >&2
  exit 1
fi

export APP_UID="${APP_UID:-$(id -u)}"
export APP_GID="${APP_GID:-$(id -g)}"
wait_timeout="${BOOTSTRAP_WAIT_TIMEOUT:-90}"

if [[ ! "$wait_timeout" =~ ^[1-9][0-9]*$ ]]; then
  echo "BOOTSTRAP_WAIT_TIMEOUT debe ser un entero positivo (segundos)." >&2
  exit 2
fi

docker compose config --quiet
docker compose up --build --wait --wait-timeout "$wait_timeout"

printf 'Entorno listo: http://127.0.0.1:5000\n'
printf 'Salud: curl --fail http://127.0.0.1:5000/health\n'
printf 'Para detenerlo: ./teardown.sh\n'
