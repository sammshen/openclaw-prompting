from datasets import load_dataset
import json
import os

ds = load_dataset("gaia-benchmark/GAIA", "2023_all")
validation = ds["validation"]

questions_by_level = {1: [], 2: [], 3: []}

for ex in validation:
    prompt = ex["Question"]
    if ex["file_name"]:
        prompt += f"\n\nfile_name: {ex['file_name']}"
        prompt += f"\nfile_path: {ex['file_path']}"

    entry = {
        "task_id": ex["task_id"],
        "level": int(ex["Level"]),
        "prompt": prompt,
        "expected_answer": ex["Final answer"],
    }
    questions_by_level[int(ex["Level"])].append(entry)

for level, questions in questions_by_level.items():
    out_path = os.path.join(os.path.dirname(__file__), f"level{level}_questions.json")
    with open(out_path, "w") as f:
        json.dump(questions, f, indent=2)
    print(f"Level {level}: {len(questions)} questions -> {out_path}")
