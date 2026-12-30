"""Offline package checks and a two-file acceptance check. Python 3.9+, no writes."""
import argparse
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples" / "demo"
REFERENCES = {"references/" + name + ".md" for name in ("artifacts", "native", "orchestration")}
DOCS = REFERENCES | {
    "README.md", "SKILL.md", "TRYOUT.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "docs/migration.md", "docs/licensing.md", "tests/scenarios.md",
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read_file(path):
    require(path.is_file() and not path.is_symlink(), f"missing or linked file: {path.name}")
    data = path.read_bytes()
    require(data.strip(), f"empty file: {path.name}")
    return data


def package():
    docs = {}
    for name in sorted(DOCS):
        path = ROOT / name
        require(ROOT in path.resolve().parents, f"outside package: {name}")
        docs[name] = read_file(path).decode("utf-8").splitlines()
    read_file(ROOT / "LICENSE")
    header = docs["SKILL.md"]
    require(header[:1] == ["---"] and "---" in header[1:], "missing front matter")
    end = header.index("---", 1)
    # This package deliberately uses two plain, single-line YAML fields.
    fields = {}
    for line in header[1:end]:
        key, sep, value = line.partition(": ")
        require(sep and value.strip() and key not in fields, "invalid or duplicate skill field")
        fields[key] = value
    require(set(fields) == {"name", "description"}, "unexpected skill fields")
    require(fields["name"] == "codexhost-workflow", "skill name changed")
    require(len(fields["description"]) <= 1024 and any(header[end + 1:]), "description or body invalid")
    links = 0
    targets = set()
    for doc, lines in docs.items():
        fenced = False
        for n, line in enumerate(lines, 1):
            if line.startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", line):
                if link.startswith(("https://", "#")):
                    continue
                rel = link.partition("#")[0]
                target = (ROOT / doc).parent / rel
                valid = (not Path(rel).is_absolute() and "\\" not in rel
                         and ROOT in target.resolve().parents and target.is_file())
                require(valid, f"{doc}:{n} broken or outside package: {rel}")
                if doc == "SKILL.md":
                    targets.add(rel)
                links += 1
        require(not fenced, f"unclosed code block in {doc}")
    require(REFERENCES <= targets, "missing reference from SKILL.md")
    print(f"PASS package: {len(docs)} documents, {links} local links, {len(REFERENCES)} skill references")


def expected_summary(source, original):
    rows = list(csv.DictReader(io.StringIO(source.decode("utf-8"))))
    require([r["state"] for r in rows] == ["paid", "cancelled", "paid", "refunded"],
            "demo requires two paid rows and both exclusions")
    paid = [int(r["amount_cents"]) for r in rows if r["state"] == "paid"]
    lines = original.decode("utf-8").splitlines()
    require(len(lines) == 3 and lines[2] == "note=keep-this-line", "bad demo input note")
    return [f"paid_count={len(paid)}", f"paid_total_cents={sum(paid)}", lines[2]]


def demo(folder):
    source = read_file(DEMO / "orders.csv")
    original = read_file(DEMO / "summary.txt")
    expected = expected_summary(source, original)
    require(expected[:2] == ["paid_count=2", "paid_total_cents=350"], "demo answer drift")
    require(original.decode("utf-8").splitlines()[:2] == ["paid_count=4", "paid_total_cents=1350"],
            "demo must start with the original incorrect totals")
    if folder is None:
        print("PASS fixture: 4 rows, 2 paid, 350 cents; original result intentionally incorrect")
        return
    require(read_file(folder / "orders.csv") == source, "orders.csv changed")
    actual = read_file(folder / "summary.txt").decode("utf-8").splitlines()
    require(actual == expected, "incorrect totals, changed note or additional lines")
    print("PASS demo: 2 paid, 350 cents, original note and orders.csv preserved")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", type=Path, metavar="FOLDER", help="verify a separate practice copy")
    args = parser.parse_args()
    try:
        if args.demo is None:
            package()
        demo(args.demo)
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        sys.exit(1)
