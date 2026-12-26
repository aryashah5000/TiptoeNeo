"""Report research evidence from contracts and files. Never grant authorization."""
import re
from pathlib import Path


def load_contracts(root):
    stages = {}
    for path in sorted(root.glob("[0-9]*/**/CONTEXT.md")):
        body = path.read_text(encoding="utf-8")
        if not body.startswith("---\n"):
            continue
        header = body.split("---\n", 2)[1]
        if "stage:" not in header:
            continue
        key = re.search(r"^stage: ([MR]\d+)$", header, re.M)
        needs = re.search(r"^requires: \[([^\]]*)\]$", header, re.M)
        artifact = re.search(r"^artifact: ([\w-]+\.md)$", header, re.M)
        if not (key and needs and artifact):
            raise ValueError(f"Invalid contract header in {path}")
        name = key[1]
        if name in stages:
            raise ValueError(f"Duplicate stage {name}")
        stages[name] = (path.parent / "output", needs[1].split(", ") if needs[1] else [], artifact[1])
    required = {f"M{i}" for i in range(11)} | {f"R{i}" for i in range(1, 8)}
    if required - stages.keys():
        raise ValueError(f"Missing contracts {sorted(required - stages.keys())}")
    return stages


def evidence(stages):
    states = {}

    def visit(name, ancestors):
        if name in ancestors or name not in stages:
            raise ValueError(f"Invalid dependency {name} from {ancestors}")
        if name in states:
            return states[name]
        out, needs, artifact = stages[name]
        waiting = [n for n in needs if visit(n, ancestors + [name]) != "pass"]
        check, result = out / "check.md", out / artifact
        if check.is_file():
            verdict = check.read_text(encoding="utf-8").partition("\n")[0]
            if verdict.startswith("fail: ") and verdict[6:].strip():
                state = verdict
            elif verdict != "pass":
                state = "invalid verdict"
            elif not result.is_file() or not result.read_text(encoding="utf-8").strip():
                state = "missing artifact"
            elif waiting:
                state = "blocked pass"
            else:
                state = "pass"
        elif result.exists() or (out.is_dir() and any(out.iterdir())):
            state = "awaiting check"
        else:
            state = "not started"
        states[name] = state
        return state

    for stage in stages:
        visit(stage, [])
    return states


if __name__ == "__main__":
    contracts = load_contracts(Path(__file__).resolve().parents[1] / "research")
    states = evidence(contracts)
    print("Technical evidence only. Check owner authorization separately.")
    for stage in sorted(states, key=lambda k: (k[0] == "M", int(k[1:]))):
        pending = [k for k in contracts[stage][1] if states[k] != "pass"]
        print(f"{stage:4} {states[stage]:20}", "needs " + ", ".join(pending) if pending else "")
