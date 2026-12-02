import sys
import config
print("\n--- RegGuard AI setup check ---\n")
print("1. Python version:", sys.version.split()[0])
if sys.version_info[:2] != (3, 12):
    print("   FAIL: need Python 3.12. Run:  source .venv/bin/activate")
    sys.exit(1)
print("   PASS\n")

# ---------- Check 2: .env settings ----------
print("2. SEC_USER_AGENT:", config.SEC_USER_AGENT)
if "@" not in config.SEC_USER_AGENT:
    print("   FAIL: put your name and email in .env")
    sys.exit(1)
print("   PASS\n")

# ---------- Check 3: Embedding model ----------
print("3. Loading embedding model (first time downloads ~130 MB)...")
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(config.EMBEDDING_MODEL)

sentence_a = "A company must disclose a material cybersecurity incident within four business days."
sentence_b = "When does a firm have to report a serious hack?"
sentence_c = "The cafeteria serves lunch from noon to two."

vectors = model.encode([sentence_a, sentence_b, sentence_c], normalize_embeddings=True)
print("   Each sentence became", len(vectors[0]), "numbers")

similar = vectors[0] @ vectors[1]     # rule vs hack question
different = vectors[0] @ vectors[2]   # rule vs cafeteria
print(f"   Rule vs 'serious hack' question: {similar:.2f}  <- should be HIGHER")
print(f"   Rule vs cafeteria sentence:      {different:.2f}  <- should be LOWER")

if similar <= different:
    print("   FAIL: unexpected result")
    sys.exit(1)
print("   PASS\n")

# ---------- Check 4: Local LLM ----------
print("4. Asking the local LLM...")
import ollama

try:
    reply = ollama.chat(
        model=config.LLM_MODEL,
        messages=[{"role": "user", "content": "Reply with exactly one word: ready"}],
        think=False,
    )
except Exception as error:
    print("   FAIL:", error)
    print("   Is the Ollama app open?")
    sys.exit(1)

print("   LLM said:", reply.message.content.strip())
print("   PASS\n")

print("All 4 checks passed!\n")