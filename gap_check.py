
from langchain_ollama import ChatOllama
import config
from search import retriever

retriever.search_kwargs = {"k": 15}   # look at more results

llm = ChatOllama(model=config.LLM_MODEL, temperature=0, reasoning=False)


def check_gap(policy_line):
    
    docs = retriever.invoke(policy_line)

    sec_docs = [d for d in docs if "SEC-" in d.metadata["source"]]
    rules = "\n\n".join(d.page_content for d in sec_docs)

    prompt = f"""Compare this company policy with the SEC rules.

Policy: {policy_line}

SEC rules:
{rules}
Answer GAP only if the policy allows something the SEC rules do not allow
(for example a longer deadline or a narrower scope).
If the policy matches the SEC rules, answer OK, even if it has less detail.
Start your answer with GAP or OK, then give one short reason."""

    return llm.invoke(prompt).content


if __name__ == "__main__":
    line = "Vendors must notify ABC within 5 business days after becoming aware of a security breach."
    print(check_gap(line))