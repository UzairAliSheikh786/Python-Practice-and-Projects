# semantic_retrieval.py
import os
from pathlib import Path
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

LAWS_DIR = Path(__file__).resolve().parent / "laws"
EMB_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K = 5

def load_pdf_text(path):
    txt = []
    reader = PdfReader(path)
    for p in reader.pages:
        txt.append(p.extract_text() or "")
    return "\n".join(txt)

def chunk_text(text):
    text = text.replace("\r\n","\n")
    chunks = []
    i = 0
    while i < len(text):
        chunk = text[i:i+CHUNK_SIZE].strip()
        if chunk:
            chunks.append(chunk)
        i += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks

# load docs
documents = []
for p in Path(LAWS_DIR).glob("*.pdf"):
    t = load_pdf_text(p)
    for c in chunk_text(t):
        documents.append({"source": p.name, "text": c})

if not documents:
    print("No PDFs found in", LAWS_DIR); raise SystemExit

print("Loaded", len(documents), "chunks.")

# embeddings and index
embedder = SentenceTransformer(EMB_MODEL)
texts = [d["text"] for d in documents]
embs = embedder.encode(texts, convert_to_numpy=True, show_progress_bar=True)
faiss.normalize_L2(embs)
dim = embs.shape[1]
index = faiss.IndexFlatIP(dim)
index.add(embs)

def retrieve(query, k=TOP_K):
    q_emb = embedder.encode([query], convert_to_numpy=True)
    faiss.normalize_L2(q_emb)
    safe_k = max(1, min(int(k), len(texts)))
    distances, indices = index.search(q_emb, safe_k)
    results = []
    for score, idx in zip(distances[0], indices[0]):
        if idx < 0 or idx >= len(texts):
            continue
        results.append({"score": float(score), "text": texts[idx], "source": documents[idx]["source"]})
    return results

# interactive
print("Semantic retrieval ready. Type 'exit' to quit.")
while True:
    q = input("You: ").strip()
    if q.lower() in ("exit","quit"): break
    res = retrieve(q)
    if not res:
        print("No results.")
    else:
        for r in res:
            print(f"\nSource: {r['source']} (score={r['score']:.3f})\n{r['text'][:800]}...\n")
