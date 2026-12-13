#!/usr/bin/env bash
# Simula la API de GitHub en un directorio desechable y sin credenciales.
set -euo pipefail
script="$PWD/deploy/entrega.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
export GITHUB_REF=refs/heads/main GITHUB_SHA=abc GITHUB_REPOSITORY=org/proyecto
export GITHUB_SERVER_URL=https://github.com GITHUB_RUN_ID=123
export PUBLIC_URL=https://example.org VERSION=v1.0
cat > gh <<'MOCK'
#!/usr/bin/env bash
case "$1 $2" in
  "api repos/org/proyecto/git/ref/heads/main") echo "${PUNTA:-abc}" ;;
  "api repos/org/proyecto/git/matching-refs/tags/v1.0") cat tags.json ;;
  "api repos/org/proyecto/commits/v1.0") echo "${ETIQUETA:-abc}" ;;
  "release view") cat release.json ;;
  "release upload") echo "$*" >> llamadas ;;
  "release create") echo "$*" >> llamadas ;;
  *) exit 99 ;;
esac
MOCK
chmod +x gh
export PATH="$tmp:$PATH"
echo prueba > image.tar
sha256sum image.tar > image.tar.sha256
echo '[]' > tags.json
PUNTA=def bash "$script"
[[ ! -e llamadas ]]
bash "$script"
grep -q '^release create v1.0 image.tar image.tar.sha256 --target abc ' llamadas
echo '[{"ref":"refs/tags/v1.0"}]' > tags.json
ETIQUETA=def bash "$script"
echo '{"isDraft":true,"url":"https://example.org/release","assets":[]}' > release.json
if bash "$script"; then exit 1; fi
sed -i 's/true/false/' release.json
bash "$script"
grep -qx 'release upload v1.0 image.tar image.tar.sha256' llamadas
imagen="sha256:$(sha256sum image.tar | cut -d' ' -f1)"
suma="sha256:$(sha256sum image.tar.sha256 | cut -d' ' -f1)"
jq --arg d "$imagen" '.assets += [{name:"image.tar",digest:$d}]' release.json > parcial
cp parcial release.json
bash "$script"
grep -qx 'release upload v1.0 image.tar.sha256' llamadas
jq --arg d "$suma" '.assets += [{name:"image.tar.sha256",digest:$d}]' parcial > release.json
bash "$script"
sed -i 's/sha256:/distinto:/' release.json
if bash "$script" 2>/dev/null; then exit 1; fi
if GITHUB_REF=refs/heads/develop bash "$script"; then exit 1; fi
if VERSION=incorrecta bash "$script"; then exit 1; fi
echo '[]' > tags.json
echo alterado >> image.tar
if bash "$script" >/dev/null 2>&1; then exit 1; fi
[[ $(wc -l < llamadas) == 3 ]]
echo "Entrega verificada sin publicar."
