#!/usr/bin/env bash
# Solo tras la verificación pública. Cada versión se publica una vez.
set -euo pipefail
[[ "$GITHUB_REF" == refs/heads/main ]]
[[ "$VERSION" =~ ^v[0-9]+\.[0-9]+(\.[0-9]+)?$ ]]
api="repos/$GITHUB_REPOSITORY"
sha256sum -c image.tar.sha256
if [[ $(gh api "$api/git/ref/heads/main" --jq .object.sha) != "$GITHUB_SHA" ]]; then
  echo "main avanzó. La entrega queda a cargo del nuevo commit."
  exit 0
fi
tags=$(gh api "$api/git/matching-refs/tags/$VERSION")
if jq -e --arg ref "refs/tags/$VERSION" 'any(.[]; .ref == $ref)' <<< "$tags" >/dev/null; then
  gh release view "$VERSION" --json isDraft,url | jq -e 'select(.isDraft == false) | .url'
  echo "La versión ya está publicada. Para otra entrega configura RELEASE_TAG."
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
