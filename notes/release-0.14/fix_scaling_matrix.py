#!/usr/bin/env python3
"""Bring the code repository's scaling_matrix.json up to 0.14 for the site's Scalability page and Roadmap.

Already applied on release/0.14 (23 December 2026): not needed again, kept as a record.

    python3 fix_scaling_matrix.py ../../../tensor/context_ai_assisted_development/08_documentation/scaling_matrix.json

It still shows A2, A3 and A4 as planned for 0.14; they are done (your own matter on refined grids: gpu/src/refusal_tests.rs).
If the AMD tests passed, apply that repository's release_0.14_amd_passed.patch first: after this script one of its hunks no
longer fits. Not changed: the fields as_of and code. Not published with the site.
"""
import json
import re
import sys

path = sys.argv[1]
t = open(path, encoding="utf-8").read()
TESTS = "gpu_user_matter_scalar_field, a_users_matter_on_a_tree_equals_the_processors, a_users_matter_on_boxes_that_merge_equals_the_processors"
NOTE = "On one uniform grid and on refined grids, through the library. A model without code for the card is refused by name."
# the NVIDIA cell, and the AMD cell once the AMD patch has made it "works today" (its note then begins with the card)
t, n = re.subn(r'"test": "gpu_user_matter_scalar_field",(\s*)"note": "([^"]*?)On one uniform grid\. Refined grids are planned for 0\.14\.",\s*"partly": true',
               lambda m: f'"test": "{TESTS}",{m.group(1)}"note": "{m.group(2)}{NOTE}"', t)
assert n in (1, 2), "the cell of your own matter was not found: already done?"
a, b = '"note": "Needs refined grids on one card first."', '"note": "The same method as for black holes, with the matter model\'s own fields."'
assert t.count(a) == 1
t = t.replace(a, b)
for item in ("A2", "A3", "A4"):
    t, n = re.subn(r'  \{\s*"item": "' + item + r'",[^}]*\},\n', "", t)
    assert n == 1, item
json.loads(t)
open(path, "w", encoding="utf-8").write(t)
print("scaling_matrix.json: your own matter on refined grids works today; A2, A3 and A4 taken off the roadmap")
