
import json
from pathlib import Path
from rerank_search import rerank_retriever as retriever

questions = json.load(open("data/test_questions.json"))

hits = 0
reciprocal_ranks = 0

for q in questions:
    docs = retriever.invoke(q["question"])
    found = [Path(d.metadata["source"]).stem for d in docs][:5] 

    rank = None
    for i, name in enumerate(found, start=1):
        if name in q["expected"]:
            rank = i
            break

    if rank:
        hits += 1
        reciprocal_ranks += 1 / rank
        print(f"rank {rank} | {q['question']}")
    else:
        print(f"miss   | {q['question']}")
        print(f"           got: {found}")

print()
print(f"Recall@5: {hits / len(questions):.0%}")
print(f"MRR:      {reciprocal_ranks / len(questions):.2f}")