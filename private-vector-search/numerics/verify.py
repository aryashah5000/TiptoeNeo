"""Check synthetic signed comparisons against independent Python integers."""

import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PIN = "e2974ea0ee2d3589b439e24dfbc89ac4041142aa"


def output(args, cwd):
    return subprocess.check_output(args, cwd=cwd, text=True)


def probe(tree, width, scale, binary, work):
    if output(["git", "rev-parse", "HEAD"], tree).strip() != PIN:
        raise ValueError("wrong MP-SPDZ revision")
    work.mkdir()
    for name in ("Compiler", "Scripts", "compile.py", "semi2k-party.x", "libSPDZ.so"):
        (work / name).symlink_to(tree / name)
    source = work / "Programs/Source"
    source.mkdir(parents=True)
    shutil.copy(HERE / "numeric.mpc", source)
    compiler = output([sys.executable, "compile.py", "-R", str(width), "numeric"], work)
    schedule = (work / "Programs/Schedules/numeric.sch").read_text()
    inputs = re.findall(r"^input_bits=(\d+)$", compiler, re.MULTILINE)
    if f"R:{width}" not in schedule.splitlines() or inputs != [str(width - 1)]:
        raise ValueError("unexpected compiler width")
    widths = re.findall(r"LTZ\(\d+\)_(\d+)-", schedule)
    if set(widths) != {str(width)}:
        raise ValueError("unexpected sign test width")

    # Exercise the signed input endpoints and both signs of each dimension's
    # conservative score bound. The first pair differs by 2^(width-1)-1.
    half = 1 << (width - 2)
    pairs = [(half - 1, -half), (-half, half - 1), (0, 0)]
    limits = []
    for d in (128, 384):
        bound = (scale + math.ceil(math.sqrt(d) / 2)) ** 2
        limits.append(f"d={d} score={bound} difference={2*bound}")
        pairs.extend([(bound, -bound), (-bound, bound)])
    subprocess.run(["bash", "Scripts/setup-ssl.sh", "2"], cwd=work, check=True)
    for party in range(2):
        path = work / f"Player-Data/Input-P{party}-0"
        path.write_text(" ".join(str(pair[party]) for pair in pairs) + "\n")
    subprocess.run(["bash", "Scripts/semi2k.sh", "numeric", "-R", str(width)], cwd=work,
                   env=dict(os.environ, PLAYERS="2"), check=True, timeout=120)
    logs = [(work / f"logs/numeric-{party}").read_text().splitlines() for party in range(2)]
    if not all(f"Trying to run {width}-bit computation" in log for log in logs):
        raise ValueError("runtime dispatch mismatch")
    expected = [f"numeric diff={a-b} lt={int(a<b)} gt={int(a>b)}" for a, b in pairs]
    if [line for line in logs[0] if line.startswith("numeric ")] != expected:
        raise ValueError("incorrect signed difference or order")
    print(f"ring={width} input={inputs[0]} difference={widths[0]}", flush=True)
    actual = output([str(binary), str(width), inputs[0], widths[0]], work).splitlines()
    if actual != limits:
        raise ValueError("C++ bounds disagree with Python integer oracle")
    print(*actual, sep="\n", flush=True)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        binary = root / "test"
        subprocess.run(["clang++", "-std=c++20", "-O2", "-Wall", "-Wextra", "-Werror",
                        str(HERE / "test_numerics.cc"), "-o", binary], check=True)
        for invalid in (["32", "29", "32"], ["32", "31", "30"], ["16", "15", "16"]):
            denied = subprocess.run([binary, *invalid], capture_output=True)
            if denied.returncode != 2 or denied.stdout:
                raise ValueError("unsafe configuration reached scoring")
        for tree, width, scale in zip(sys.argv[1:], (64, 32), (65536, 16384)):
            probe(Path(tree).resolve(), width, scale, binary, root / str(width))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: verify.py <stock-64-tree> <custom-32-tree>")
    main()
