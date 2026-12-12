#!/usr/bin/env bash
set -euo pipefail

: "${HEROKU_APP_NAME:?Define HEROKU_APP_NAME}"
: "${HEROKU_API_KEY:?Define HEROKU_API_KEY}"
: "${GITHUB_SHA:?}"
[[ "$HEROKU_APP_NAME" =~ ^[a-z][a-z0-9-]{1,28}[a-z0-9]$ ]]

archive=$1
current_main=$(git ls-remote origin refs/heads/main | cut -f1)
if [[ "$current_main" != "$GITHUB_SHA" ]]; then
  echo "main avanzó. Se publicará desde la ejecución del commit más reciente."
  exit 0
fi

app_api="https://api.heroku.com/apps/$HEROKU_APP_NAME"
registry=registry.heroku.com
destination="docker://$registry/$HEROKU_APP_NAME/web"
source="docker-archive:$archive"
auth_dir=$(mktemp -d)
trap 'rm -rf "$auth_dir"' EXIT
auth_file="$auth_dir/auth.json"

api() {
  local media_type=$1
  shift
  curl --fail --silent --show-error --max-time 20 \
    --header "Authorization: Bearer $HEROKU_API_KEY" \
    --header "Accept: application/vnd.heroku+json; version=$media_type" "$@"
}

releases() {
  api 3 --header 'Range: version ..; order=desc,max=20;' "$app_api/releases"
}

health() {
  curl --fail --silent --show-error --max-time 8 "$public_url/health" \
    | jq -e '.status == "ok"' >/dev/null &&
  curl --fail --silent --show-error --max-time 8 "$public_url/api/casos" \
    | jq -e '.ok == true and (.data | type == "array" and length > 0)' >/dev/null &&
  curl --fail --silent --show-error --max-time 8 "$public_url/api/consultas" \
    | jq -e '.ok == true and (.data | type == "array")' >/dev/null
}

registrar_url() {
  if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
    printf 'public_url=%s\n' "$public_url" >> "$GITHUB_OUTPUT"
  fi
}

public_url=$(api 3 "$app_api" | jq -er '.web_url | select(startswith("https://")) | rtrimstr("/")')
before=$(releases)
previous_version=$(jq -er 'map(.version) | max // 0' <<< "$before")
previous_id=$(jq -r '[.[] | select(.current and .status == "succeeded" and .eligible_for_rollback)][0].id // empty' <<< "$before")
if [[ -n "$previous_id" ]] && ! health; then
  previous_id=
fi

config=$(skopeo inspect --raw --config "$source")
jq -e '.os == "linux" and .architecture == "amd64"' <<< "$config" >/dev/null
expected_image=$(skopeo inspect --raw "$source" \
  | jq -er '.config.digest | strings | select(test("^sha256:[0-9a-f]{64}$"))')
printf '%s' "$HEROKU_API_KEY" | skopeo login --authfile "$auth_file" --username=_ --password-stdin "$registry" >/dev/null
skopeo copy --retry-times 3 --format v2s2 --dest-authfile "$auth_file" "$source" "$destination"
published_image=$(skopeo inspect --authfile "$auth_file" --raw "$destination" \
  | jq -er 'select(.mediaType == "application/vnd.docker.distribution.manifest.v2+json") | .config.digest')
if [[ "$published_image" != "$expected_image" ]]; then
  echo "La imagen del registro difiere de la imagen probada." >&2
  exit 1
fi

deployed_image_id=$(api 3.docker-releases "$app_api/formation" \
  | jq -r '.[] | select(.type == "web") | .docker_image.id // empty')
updates=$(jq -cn --arg image "$published_image" '{updates: [{type: "web", docker_image: $image}]}')
requested_image_id=$(api 3.docker-releases --request PATCH --header 'Content-Type: application/json' \
  --data "$updates" "$app_api/formation" \
  | jq -er '.[] | select(.type == "web") | .docker_image.id')

# Heroku conserva la versión actual al publicar la misma imagen.
if [[ "$requested_image_id" == "$deployed_image_id" ]]; then
  if health; then
    registrar_url
    printf 'La imagen ya está activa en %s\n' "$public_url"
    exit 0
  fi
  echo "La imagen ya está publicada, pero la aplicación no responde a los chequeos." >&2
  exit 1
fi

id=
for ((attempt = 0; attempt < 24; attempt++)); do
  if versions=$(releases); then
    release=$(jq -c --argjson previous "$previous_version" \
      '[.[] | select(.version > $previous)] | min_by(.version) // {}' <<< "$versions")
    status=$(jq -r '.status // empty' <<< "$release")
    id=$(jq -r '.id // empty' <<< "$release")
    if [[ "$status" == failed ]]; then
      echo "Heroku marcó la versión nueva como fallida." >&2
      exit 1
    fi
    if [[ "$status" == succeeded && $(jq -r '.current' <<< "$release") == true ]] \
      && api 3 "$app_api/dynos" | jq -e --arg id "$id" \
        'any(.[]; .type == "web" and .state == "up" and .release.id == $id)' >/dev/null \
      && health; then
      registrar_url
      printf 'Heroku v%s disponible en %s\n' "$(jq -er '.version' <<< "$release")" "$public_url"
      exit 0
    fi
  fi
  sleep 5
done

echo "La versión nueva no respondió al chequeo público de salud." >&2
if [[ -n "$previous_id" && -n "$id" ]]; then
  current_id=$(releases | jq -r '[.[] | select(.current)][0].id // empty')
  if [[ "$current_id" == "$id" ]]; then
    rollback=$(jq -cn --arg release "$previous_id" '{release: $release}')
    api 3 --request POST --header 'Content-Type: application/json' \
      --data "$rollback" "$app_api/releases" >/dev/null
    echo "Se solicitó recuperar la última versión que estaba sana." >&2
  fi
fi
exit 1
