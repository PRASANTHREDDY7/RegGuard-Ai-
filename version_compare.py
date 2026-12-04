import difflib
from langchain_ollama import ChatOllama
import config
llm = ChatOllama(model=config.LLM_MODEL, temperature=0, reasoning=False)
def find_changes(policy_id):
    old = (config.POLICY_FOLDER / f"{policy_id}_v2023.txt").read_text().splitlines()
    new = (config.POLICY_FOLDER / f"{policy_id}_v2025.txt").read_text().splitlines()
    return [line for line in difflib.ndiff(old, new) if line.startswith(("- ", "+ "))]
def explain_changes(changes):
    changes_text = "\n".join(changes)
    prompt = f"""These are the changes between the 2023 and 2025 versions of a company policy.
    Lines starting with - were removed. Lines starting with + were added.
    {changes_text}
    List the important changes in plain English, one per line, like:
    - Deadline: 10 business days -> 4 business days
    Use only the lines above."""
    return llm.invoke(prompt).content
if __name__ == "__main__":
    changes = find_changes("POL-CYB-001")
    print("=== Exact changes (difflib) ===")
    for line in changes:
        print(line)

    print("\n=== Explained (LLM) ===")
    print(explain_changes(changes))