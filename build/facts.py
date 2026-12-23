#!/usr/bin/env python3
"""Write data/facts.json from the code repository (../tensor): the workspace version and the
number of tests per crate (from `cargo test -- --list`, which compiles the tests).

    python3 -I build/facts.py            # version only; test counts kept from the last run
    python3 -I build/facts.py --tests    # also count the tests (slow: builds the tests)
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.environ.get("CODE_REPO") or os.path.join(os.path.dirname(ROOT), "tensor")  # CODE_REPO: a preview from another worktree (deploy.sh)
CRATES = {"tests_core": "numerical-relativity", "tests_gpu": "numerical-relativity-gpu"}

path = os.path.join(ROOT, "data", "facts.json")
facts = json.load(open(path)) if os.path.exists(path) else {}
cargo = open(os.path.join(CODE, "Cargo.toml"), encoding="utf-8").read()
facts["version"] = re.search(r'\[workspace\.package\][^\[]*?version = "([^"]+)"', cargo, re.S).group(1)
# commits on main, and those co-authored by Claude (the About page's account of the work)
git = lambda *a: subprocess.run(["git", "-C", CODE, *a], capture_output=True, text=True).stdout
facts["commits_total"] = int(git("rev-list", "--count", "main").strip())
facts["commits_claude"] = sum(1 for m in git("log", "main", "--format=%B%x00").split("\0") if re.search(r"co-authored-by: claude", m, re.I))
facts["releases_published"] = len([t for t in git("tag", "--list", "v*").split() if re.fullmatch(r"v\d+\.\d+\.\d+", t)])
if "--tests" in sys.argv:
    for key, crate in CRATES.items():
        out = subprocess.run(["cargo", "test", "-q", "--release", "-p", crate, "--", "--list"], cwd=CODE, capture_output=True, text=True).stdout
        facts[key] = sum(1 for line in out.splitlines() if line.endswith(": test"))
    facts["tests_total"] = sum(facts[k] for k in CRATES)
# from 0.13 on the total is the release record's: every test of the processor suite, the ignored ones included (all crates but the Python module)
record = os.path.join(CODE, "benchmarks", "release_records", facts["version"] + ".json")
if not os.path.exists(record) and "--tests" not in sys.argv:
    facts["tests_total"] = "RELEASE-FILL-TESTS-TOTAL"  # filled by the next build once the record exists; deploy.sh refuses to upload it
if os.path.exists(record):
    suite = next((s for s in json.load(open(record, encoding="utf-8"))["suites"] if s["name"] == "Processor suite"), None)
    if suite:
        facts["tests_total"] = suite["passed"] + suite["failed"] + suite["ignored"]

# Software statistics of the latest release, read from its tag (no build): per published crate the tests (#[test]
# functions) and the lines in three categories. Source code: non-blank, non-comment lines of Rust and of the CUDA/HIP
# kernels (.cu) outside test code. Tests: non-blank lines in test modules (#[cfg(test)] mod …), tests.rs files and the
# crates' tests/ folders. Documentation: comment lines in the code (/// //! //) and the guide's Markdown. Blank lines
# are not counted.
STAT_CRATES = [("solver", "numerical-relativity"), ("gpu", "numerical-relativity-gpu"),
               ("roemer", "roemer"), ("cluster", "numerical-relativity-cluster")]
# releases before the research projects moved from studies/ to research/ keep them under the old folder
OLD_FOLDER = {}


def line_counts(text, is_test_file):
    """(source, tests, documentation) non-blank lines of one Rust or CUDA file."""
    src = tst = doc = 0
    depth = None  # brace depth inside a #[cfg(test)] module, None outside
    pending = False
    for line in text.splitlines():
        t = line.strip()
        if not t:
            continue
        if t.startswith("//") or t.startswith("/*") or t.startswith("*"):
            if is_test_file or depth is not None:
                tst += 1
            else:
                doc += 1
            continue
        if is_test_file or depth is not None or pending:
            tst += 1
        else:
            src += 1
        if depth is None and not is_test_file:
            if t.startswith("#[cfg(test)]"):
                pending = True
                continue
            if pending:
                pending = False
                if re.match(r"(pub(\(crate\))? )?mod \w+ \{", t):
                    depth = 0
                else:
                    continue
        if depth is not None:
            depth += t.count("{") - t.count("}")
            if depth <= 0 and "}" in t:
                depth = None
    return src, tst, doc


def release_stats(tag):
    rev = tag if git("rev-parse", "-q", "--verify", tag) else "HEAD"  # HEAD: a preview before the release's tag exists
    files = git("ls-tree", "-r", "--name-only", rev).split()
    crates, total = [], {"tests": 0, "source": 0, "test_lines": 0, "docs": 0}
    for folder, name in STAT_CRATES:
        c = {"crate": name, "tests": 0, "source": 0, "test_lines": 0, "docs": 0}
        if not any(f.startswith(folder + "/") for f in files) and folder in OLD_FOLDER:
            folder = OLD_FOLDER[folder]
        for f in files:
            if not f.startswith(folder + "/") or not f.endswith((".rs", ".cu")):
                continue
            text = git("show", f"{rev}:{f}")
            test_file = "/tests/" in "/" + f[len(folder):] or f.endswith("/tests.rs")
            a, b, d = line_counts(text, test_file)
            c["source"] += a; c["test_lines"] += b; c["docs"] += d
            c["tests"] += len(re.findall(r"^\s*#\[test\]", text, re.M))
        crates.append(c)
        for k in total:
            total[k] += c[k]
    guide = sum(1 for f in files if f.startswith("docs/guide/src/") and f.endswith(".md")
                for l in git("show", f"{rev}:{f}").splitlines() if l.strip())
    total["guide"] = guide
    total["docs"] += guide
    return {"tag": tag, "crates": crates, "total": total}


facts["stats"] = release_stats("v" + facts["version"])
json.dump(facts, open(path, "w"), indent=1)
print(facts)
