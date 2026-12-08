#!/usr/bin/env bash
set -euo pipefail

bucket=$1
revision=$2
checksum=$3
public_url=${4%/}

[[ "$bucket" =~ ^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$ ]]
[[ "$revision" =~ ^[0-9a-f]{40}$ ]]
[[ "$checksum" =~ ^[0-9a-f]{64}$ ]]
[[ "$public_url" == https://* ]]

root=/opt/logic-detective
config=/etc/logic-detective/production.env
data_mount=/srv/logic-detective

if ! mountpoint -q "$data_mount" || [[ ! -d "$data_mount/data" || ! -r "$config" ]]; then
  echo "Falta el volumen EBS de datos o el archivo $config." >&2
  exit 1
fi

install -d -m 0755 "$root/releases"
exec 9>"$root/deploy.lock"
flock --timeout 30 9

next_release=$(mktemp -d "$root/releases/$revision.XXXXXX")
archive="$next_release/release.tar.gz"
trap 'rm -f "$archive" "$next_release/image.tar"' EXIT

aws s3 cp --only-show-errors "s3://$bucket/releases/$revision/$checksum.tar.gz" "$archive"
printf '%s  %s\n' "$checksum" "$archive" | sha256sum --check
tar --no-same-owner --no-same-permissions -xzf "$archive" -C "$next_release" image.tar compose.yml Caddyfile
docker load --input "$next_release/image.tar"
printf '%s\n' "$revision" > "$next_release/revision"

compose() {
  local release=$1
  shift
  APP_IMAGE="logic-detective:$(cat "$release/revision")" \
    docker compose --env-file "$config" -f "$release/compose.yml" "$@"
}

health() {
  curl --fail --silent --show-error --max-time 8 \
    --retry 8 --retry-all-errors --retry-delay 4 "$public_url/health" \
    | python3 -c 'import json, sys; sys.exit(json.load(sys.stdin) != {"status": "ok"})'
}

previous_release=$(readlink "$root/current" || true)

if compose "$next_release" config --quiet \
  && compose "$next_release" up -d --wait --wait-timeout 90 \
  && health; then
  ln -sfn "$next_release" "$root/current.next"
  mv -Tf "$root/current.next" "$root/current"
  if [[ -n "$previous_release" ]]; then
    ln -sfn "$previous_release" "$root/previous"
  fi
  printf 'Versión %s desplegada en %s\n' "$revision" "$public_url"
  exit 0
fi

echo "Falló la verificación de la versión $revision." >&2
if [[ -n "$previous_release" ]]; then
  compose "$previous_release" up -d --wait --wait-timeout 90 && health \
    || echo "Falló la recuperación de la versión anterior." >&2
else
  compose "$next_release" down || true
fi
exit 1
