#!/usr/bin/env bash
set -euo pipefail
umask 077
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d "${TMPDIR:-/tmp}/m2.XXXXXXXX")
echo "Build directory $work"
cd "$work"
uname -sm
case "$(uname -sm)" in
    'Darwin arm64')
        platform=darwin
        digest=f29ca3f3bf577eb1619aeeed401b64a10901c8da8031aaa4add54a4ad0e99e3a
        sw_vers
        xcrun --show-sdk-version
        sysctl -n machdep.cpu.brand_string
        brew list --versions boost cmake gmp libsodium openssl@3 || true
        ;;
    'Linux aarch64')
        platform=linux
        digest=615cc2509819047e4930fe6643c5f01ebd705ccadf75e8f0b85f9b83cc6a6ca0
        lscpu
        dpkg-query -W
        ;;
    *) echo 'Requires macOS or Ubuntu on ARM64' >&2; exit 2 ;;
esac
clang++ --version
make --version
python3 --version
git --version
cmake --version || true

checkout() {
    git init -q "$1"
    git -C "$1" remote add origin "https://github.com/$2.git"
    git -C "$1" fetch --depth=1 origin "$3"
    git -C "$1" checkout -q --detach "$3"
    git -C "$1" rev-parse HEAD
    test "$(git -C "$1" rev-parse HEAD)" = "$3"
}

dpf() {
    checkout dpf google/distributed_point_functions 10ad1dc63162c433a96b3cfd6b160f380093a89b
    curl -fsSL "https://releases.bazel.build/9.3.0/release/bazel-9.3.0-$platform-arm64" -o bazel
    echo "$digest  bazel" | shasum -a 256 -c -
    chmod +x bazel
    cd dpf
    shasum -a 256 .bazelrc MODULE.bazel MODULE.bazel.lock
    cat .bazelrc MODULE.bazel
    set -- --jobs=4
    if [[ $platform == darwin ]]; then
        set -- --jobs=6 --macos_minimum_os=13.0 --host_cxxopt=-mmacosx-version-min=13.0
    fi
    ../bazel --batch --output_user_root="$work/cache" --nosystem_rc --nohome_rc test \
        -c opt "$@" --lockfile_mode=error --test_output=errors //dpf:distributed_point_function_test
}

semi2k() {
    local width=$1
    checkout "mpc-$width" data61/MP-SPDZ e2974ea0ee2d3589b439e24dfbc89ac4041142aa
    cd "mpc-$width"
    shasum -a 256 Makefile CONFIG .gitmodules
    git submodule status
    cp "$here/smoke.mpc" Programs/Source/smoke.mpc
    python3 compile.py -R "$width" smoke
    grep -Fx "R:$width" Programs/Schedules/smoke.sch
    if [[ $width == 32 ]]; then
        echo 'MOD = -DRING_SIZE=32' > CONFIG.mine
    else
        cp "$here/smoke.mpc" Programs/Source/reject.mpc
        python3 compile.py -R 32 reject
        grep -Fx 'R:32' Programs/Schedules/reject.sch
    fi
    git submodule update --init --recursive --depth=1 deps/libOTe2 deps/simde deps/sse2neon deps/SimplestOT_C
    git submodule status --recursive
    if [[ $platform == darwin ]]; then
        # Use native.sh's isolated include and library paths before any host formulae.
        make -j4 BREW_CFLAGS= BREW_LDLIBS= semi2k-party.x
    else
        make -j4 semi2k-party.x
    fi
    for dep in coproto macoro function2 libdivide; do
        git -C "deps/libOTe2/out/$dep" rev-parse HEAD
    done
    bash Scripts/setup-ssl.sh 2
    echo -7 > Player-Data/Input-P0-0
    echo 10 > Player-Data/Input-P1-0
    export PLAYERS=2
    if [[ $width == 64 ]]; then
        if bash Scripts/semi2k.sh reject > rejection.log 2>&1; then
            echo 'Stock VM accepted the 32-bit schedule' >&2
            return 1
        fi
        for party in 0 1; do
            grep -Fx 'The virtual machine is not compiled for 32-bit computation.' "logs/reject-$party"
        done
    fi
    bash Scripts/semi2k.sh smoke -R "$width"
    grep -Fx 'M2 sum=3 lt=1 gt=0' logs/smoke-0
}

# Keep failures independent without disabling errexit inside the functions.
check() {
    set +e
    (set -ex; "$@") > "$work/$1-${2:-test}.log" 2>&1
    local result=$?
    set -e
    echo "$* exited $result"
    if [[ $platform == linux ]]; then
        # A disposable container must leave its complete build transcript behind.
        cat "$work/$1-${2:-test}.log"
    else
        tail -20 "$work/$1-${2:-test}.log"
    fi
    if [[ $result != 0 ]]; then failed=1; fi
}

failed=0
case "${1:-all}" in
    dpf) check dpf ;;
    A) check semi2k 64 ;;
    B) check semi2k 32 ;;
    all) check dpf; check semi2k 64; check semi2k 32 ;;
    *) echo "Usage: $0 [all|dpf|A|B]" >&2; exit 2 ;;
esac
exit "$failed"
