#!/usr/bin/env bash
# Overlay the C++ test on an isolated checkout at the issue 14 pins.
set -euo pipefail
umask 077
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d "${TMPDIR:-/tmp}/m2-scalar.XXXXXXXX")
echo "Build directory $work"
cd "$work"
flags=(--jobs=4)
case "$(uname -sm)" in
    'Darwin arm64')
        platform=darwin
        digest=f29ca3f3bf577eb1619aeeed401b64a10901c8da8031aaa4add54a4ad0e99e3a
        flags=(--jobs=6 --macos_minimum_os=13.0 --host_cxxopt=-mmacosx-version-min=13.0)
        xcrun --show-sdk-version
        ;;
    'Linux aarch64')
        platform=linux
        digest=615cc2509819047e4930fe6643c5f01ebd705ccadf75e8f0b85f9b83cc6a6ca0
        ;;
    *) echo 'Requires macOS or Ubuntu on ARM64' >&2; exit 2 ;;
esac
uname -sm
clang++ --version
revision=10ad1dc63162c433a96b3cfd6b160f380093a89b
git init -q dpf
git -C dpf fetch --depth=1 https://github.com/google/distributed_point_functions.git "$revision"
git -C dpf checkout -q --detach "$revision"
test "$(git -C dpf rev-parse HEAD)" = "$revision"

curl -fsSL "https://releases.bazel.build/9.3.0/release/bazel-9.3.0-$platform-arm64" -o bazel
echo "$digest  bazel" | shasum -a 256 -c -
chmod +x bazel
cd dpf
mkdir scalar
cp "$here/BUILD.bazel" "$here/scalar_test.cc" scalar/
shasum -a 256 MODULE.bazel.lock scalar/*
# Every run must generate fresh pairs, even with unchanged test inputs.
../bazel --batch --output_user_root="$work/cache" --nosystem_rc --nohome_rc test \
    -c opt "${flags[@]}" --lockfile_mode=error --test_output=all --nocache_test_results \
    //scalar:scalar_test
