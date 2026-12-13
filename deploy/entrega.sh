#!/usr/bin/env bash
# Solo tras la verificación pública. Cada versión se publica una vez.
set -euo pipefail
[[ "$GITHUB_REF" == refs/heads/main ]]
[[ "$VERSION" =~ ^v[0-9]+\.[0-9]+(\.[0-9]+)?$ ]]
api="repos/$GITHUB_REPOSITORY"
sha256sum -c image.tar.sha256
punta=$(gh api "$api/git/ref/heads/main" --jq .object.sha)
if [[ "$punta" != "$GITHUB_SHA" ]]; then
  echo "main avanzó. La entrega queda a cargo del nuevo commit."
  exit 0
fi
tags=$(gh api "$api/git/matching-refs/tags/$VERSION")
if jq -e --arg ref "refs/tags/$VERSION" 'any(.[]; .ref == $ref)' <<< "$tags" >/dev/null; then
  destino=$(gh api "$api/commits/$VERSION" --jq .sha)
  if [[ "$destino" != "$GITHUB_SHA" ]]; then
    echo "El tag pertenece a otro commit. Se conserva sin cambios."
    exit 0
  fi
  publicacion=$(gh release view "$VERSION" --json isDraft,url,assets)
  jq -er 'select(.isDraft == false) | .url' <<< "$publicacion"
  # Recuperar una publicación manual o interrumpida sin sustituir adjuntos.
  faltantes=()
  for archivo in image.tar image.tar.sha256; do
    digest=$(jq -r --arg nombre "$archivo" \
      '[.assets[] | select(.name == $nombre) | (.digest // "desconocido")][0] // ""' <<< "$publicacion")
    if [[ -z "$digest" ]]; then
      faltantes+=("$archivo")
    elif [[ "$digest" != "sha256:$(sha256sum "$archivo" | cut -d' ' -f1)" ]]; then
      echo "El adjunto $archivo difiere de la ejecución. Revisa la publicación." >&2
      exit 1
    fi
  done
  if (( ${#faltantes[@]} )); then
    gh release upload "$VERSION" "${faltantes[@]}"
  fi
  exit 0
fi
cat > notas.md <<NOTAS
Versión publicada en $PUBLIC_URL

Commit $GITHUB_SHA

[Pruebas y despliegue]($GITHUB_SERVER_URL/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID)

Verifica el paquete con \`sha256sum -c image.tar.sha256\` e impórtalo con \`docker load -i image.tar\`.
NOTAS
gh release create "$VERSION" image.tar image.tar.sha256 --target "$GITHUB_SHA" \
  --title "Logic Detective $VERSION" --notes-file notas.md
