#!/usr/bin/env bash
set -euo pipefail

version=0.166.0
asset="hugo_extended_${version}_linux-amd64.tar.gz"
checksum=0e39b901e3f919f1daae05c8ff64f0c14c8a348ef46886d63f8e6d1bb2653885
destination=${1:?Usage: scripts/install-hugo-linux.sh DESTINATION}
download=$(mktemp -d)
trap 'rm -rf "$download"' EXIT

curl --fail --location --retry 3 --silent --show-error \
  "https://github.com/gohugoio/hugo/releases/download/v${version}/${asset}" \
  --output "$download/$asset"
(cd "$download" && printf '%s  %s\n' "$checksum" "$asset" | sha256sum --check)
mkdir -p "$destination"
tar -xzf "$download/$asset" -C "$destination" hugo
"$destination/hugo" version
