"""Made answers_old.json and answers_new.json. SIMULATED answers: no model was run. python make_data.py"""

import json
import random

rng = random.Random(11)
old, new = [], []
for i in range(1, 81):
    a, b = rng.randint(12, 99), rng.randint(12, 99)
    right = str(a + b)
    wrong = str(a + b + rng.choice([-10, -1, 1, 10]))
    first = rng.random() < 0.80
    second = first if rng.random() < 0.88 else not first
    for rows, ok in ((old, first), (new, second)):
        rows.append({"id": f"sum-{i:03d}", "question": f"What is {a} + {b}?", "expected": right, "answer": right if ok else wrong})
for name, rows in (("answers_old.json", old), ("answers_new.json", new)):
    with open(name, "w", encoding="utf-8", newline="\n") as f:
        json.dump(rows, f, indent=1)
        f.write("\n")
