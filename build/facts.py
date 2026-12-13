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
CODE = os.path.join(os.path.dirname(ROOT), "tensor")
CRATES = {"tests_tensor": "numerical-relativity-tensor", "tests_core": "numerical-relativity", "tests_gpu": "numerical-relativity-gpu", "tests_study": "numerical-relativity-pump"}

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
json.dump(facts, open(path, "w"), indent=1)
print(facts)
