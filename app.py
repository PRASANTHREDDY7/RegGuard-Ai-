# app.py
# RegGuard AI web app.   Run:  streamlit run app.py

from pathlib import Path
import streamlit as st

from search import retriever
from gap_check import check_gap, llm
from version_compare import find_changes, explain_changes


# ---------- Helper 1: turn a follow-up into a full question ----------
def rewrite_question(question, history):
    if not history:
        return question
    last_turns = "\n".join(f"{m['role']}: {m['content'][:500]}" for m in history[-4:])
    prompt = f"""Here is a conversation:
{last_turns}

Rewrite the follow-up question so it makes sense on its own, without the conversation.
In questions, "we", "our" and "us" mean ABC Financial Services.
Follow-up question: {question}
Reply with only the rewritten question."""
    return llm.invoke(prompt).content.strip()


# ---------- Helper 2: answer from the found chunks ----------
def answer_question(question, docs, history):
    context = "\n\n".join(f"[{i}] {d.page_content}" for i, d in enumerate(docs, start=1))
    last_turns = "\n".join(f"{m['role']}: {m['content'][:500]}" for m in history[-4:])
    prompt = f"""You are a compliance assistant for ABC Financial Services.
Answer using the context below. Cite sources like [1].
If the question is about this conversation itself, answer from the conversation.
If the answer is not in the context or the conversation, say "I could not find this in the documents."

Conversation so far:
{last_turns}

Context:
{context}

Question: {question}"""
    return llm.invoke(prompt).content

# ---------- Page ----------
st.set_page_config(page_title="RegGuard AI", page_icon="🛡️")
st.title("RegGuard AI")
st.caption("SEC cybersecurity & customer-data rules vs. ABC Financial's policies (fictional company)")

tab1, tab2, tab3 = st.tabs(["Chat", "Check a policy line", "Compare versions"])

# ---------- Tab 1: Chat with memory ----------
with tab1:
    # The memory box (created once, survives every re-run)
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if st.button("Clear chat"):
        st.session_state.messages = []

    # Show the conversation so far
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    # The chat box
    question = st.chat_input("Ask about SEC rules or ABC policies")
    if question:
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                search_question = rewrite_question(question, st.session_state.messages)
                docs = retriever.invoke(search_question)[:5]
                answer = answer_question(search_question, docs, st.session_state.messages)

            st.write(answer)
            st.caption(f"Searched for: {search_question}")
            for i, d in enumerate(docs, start=1):
                name = Path(d.metadata["source"]).stem
                page = d.metadata.get("page", 0) + 1
                with st.expander(f"[{i}] {name}, page {page}"):
                    st.write(d.page_content)

        # Save both messages into memory
        st.session_state.messages.append({"role": "user", "content": question})
        st.session_state.messages.append({"role": "assistant", "content": answer})

# ---------- Tab 2: Gap check ----------
with tab2:
    line = st.text_area("Policy line", "Vendors must notify ABC within 5 business days after becoming aware of a security breach.")
    if st.button("Check"):
        with st.spinner("Comparing with SEC rules..."):
            result = check_gap(line)
        if "GAP" in result[:10].upper():
            st.error(result)
        else:
            st.success(result)

# ---------- Tab 3: Compare versions ----------
with tab3:
    policy = st.selectbox("Policy", ["POL-CYB-001", "POL-PRV-002", "POL-IR-003", "POL-VEN-004"])
    if st.button("Compare 2023 vs 2025"):
        changes = find_changes(policy)
        st.subheader("Exact changes")
        st.code("\n".join(changes))
        with st.spinner("Explaining..."):
            st.subheader("In plain English")
            st.write(explain_changes(changes))