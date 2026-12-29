#!/usr/bin/env bash
# Extract verified Apple Silicon bottles locally, without installing formulae.
set -euo pipefail
[[ $(uname -sm) == 'Darwin arm64' ]]
export HOMEBREW_NO_AUTO_UPDATE=1
prefix=$(mktemp -d "${TMPDIR:-/tmp}/m2-prefix.XXXXXXXX")
openssl=$(brew --prefix openssl@3)
brew list --versions openssl@3 | grep -Fx 'openssl@3 3.5.9'
cache=$(brew --cache)/downloads
while read -r bottle digest; do
    # Look up the pinned bottle even if Homebrew has moved to another version.
    files=("$cache"/*--"$bottle".tar.gz)
    file=${files[0]}
    if [[ ! -f $file ]]; then
        formula=${bottle%%--*}
        file="$prefix/$bottle.tar.gz"
        curl -fsSL -H 'Authorization: Bearer QQ==' \
            "https://ghcr.io/v2/homebrew/core/$formula/blobs/sha256:$digest" -o "$file"
    fi
    echo "$digest  $file" | shasum -a 256 -c -
    tar -xf "$file" -C "$prefix" --strip-components=2
done <<'BOTTLES'
boost--1.92.0_1.arm64_tahoe.bottle 4f6a8e1e42e5d7f53b0c1458e571d0368ad79fd88eba171b9944541a64156734
gmp--6.3.0.arm64_tahoe.bottle.1 fa46330de5d003bd9294ae042c8f4ae0a51bcb8c57de2c94c073ff4a7ffa10c3
libsodium--1.0.22.arm64_tahoe.bottle 665929906297818edf15955cf4e4faefca7d717271c9fa448291989d2511d266
cmake--4.5.2.arm64_tahoe.bottle 5f4f1f9180382cc194ab7c3e4e8c21ada80b865aef14bac01f92a869cf31abbf
BOTTLES
# Static archives bypass unrelocated Homebrew placeholders in the dylibs.
mkdir "$prefix/static"
ln -s "$prefix"/lib/*.a "$prefix/static"
export PATH="$prefix/bin:$PATH"
export CPLUS_INCLUDE_PATH="$prefix/include:$openssl/include"
export LIBRARY_PATH="$prefix/static:$openssl/lib"
export CMAKE_PREFIX_PATH="$prefix"
exec bash "$(dirname "$0")/verify.sh" "$@"
