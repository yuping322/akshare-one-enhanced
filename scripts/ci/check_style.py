"""Compare per-file Ruff rule counts and unformatted lines against the reviewed baseline."""

import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path


def ruff(root: Path, *args: str) -> str:
    proc = subprocess.run(["ruff", *args, "."], cwd=root, text=True, capture_output=True)
    if proc.returncode not in (0, 1) or (proc.returncode and not proc.stdout):
        raise RuntimeError(f"Ruff failed: {proc.stderr}")
    return proc.stdout


def scan(root: Path) -> dict:
    counts = defaultdict(Counter)
    for item in json.loads(ruff(root, "check", "--output-format=json")):
        name = Path(item["filename"]).relative_to(root).as_posix()
        counts[name][item["code"]] += 1

    # Count changed lines, not just files, so format drift is bounded inside files.
    for line in ruff(root, "format", "--diff").splitlines():
        if line.startswith("+++ "):
            name = line[4:]
        elif not line.startswith("--- ") and line.startswith(("+", "-")):
            counts[name]["format"] += 1
    return counts


def check(actual: dict, baseline: dict) -> int:
    errors = 0
    for name, rules in sorted(actual.items()):
        for rule, count in sorted(rules.items()):
            limit = baseline.get(name, {}).get(rule, 0)
            if count > limit:
                print(f"::error file={name}::{rule} grew from {limit} to {count}")
                errors += 1
    print(f"Files with existing Ruff findings: {len(actual)}, regressions: {errors}")
    return int(bool(errors))


if __name__ == "__main__":
    script = Path(__file__).resolve()
    previous = json.loads(script.with_name("ruff_baseline.json").read_text(encoding="utf8"))
    raise SystemExit(check(scan(script.parents[2]), previous["files"]))
