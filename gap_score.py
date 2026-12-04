import json
import config
from gap_check import check_gap

key = json.load(open("data/gap_answer_key.json"))


def get_policy_line(policy_id, section):
    """Find the real line in the 2025 policy file, like '3.1 Vendors must...'"""
    text = (config.POLICY_FOLDER / f"{policy_id}_v2025.txt").read_text()
    for line in text.splitlines():
        if line.startswith(section + " "):
            return line


correct = 0

for item in key:
    line = get_policy_line(item["policy_id"], item["section"])
    answer = check_gap(line)
    ai_says_gap = "GAP" in answer[:10].upper()

    if ai_says_gap == item["is_gap"]:
        correct += 1
        result = "RIGHT"
    else:
        result = "WRONG"

    print(f"{result} | {item['id']} | AI said: {'GAP' if ai_says_gap else 'OK '} | {line[:70]}")

print(f"\nScore: {correct} of {len(key)} correct")