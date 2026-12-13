#!/usr/bin/env bash
set -euo pipefail

root_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$root_dir"

usage() {
  cat <<'USAGE'
Uso: ./teardown.sh [--volumes]

Detiene y elimina los contenedores y la red local de Docker Compose.
Por defecto conserva la base de datos PostgreSQL.

  --volumes  También elimina el volumen de PostgreSQL y sus datos.
  -h, --help Muestra esta ayuda.
USAGE
}

remove_volumes=false
case "${1:-}" in
  "") ;;
  --volumes) remove_volumes=true ;;
  -h|--help)
    usage
    exit 0
    ;;
  *)
    usage >&2
    exit 2
    ;;
esac

if (( $# > 1 )); then
  usage >&2
  exit 2
fi

if ! command -v docker >/dev/null 2>&1 || ! docker compose version >/dev/null 2>&1; then
  echo "Se requiere Docker con el complemento Docker Compose v2." >&2
  exit 1
fi

if [[ "$remove_volumes" == true ]]; then
  echo "Eliminando contenedores, red y volumen de PostgreSQL local."
  docker compose down --remove-orphans --volumes
else
  echo "Eliminando contenedores y red; los datos de PostgreSQL se conservarán."
  docker compose down --remove-orphans
fi
