# A tiny document search engine. Every paragraph in data/docs becomes a
# "chunk", each chunk is turned into a word-count vector, and questions are
# matched against chunks with cosine similarity. No external libraries --
# the point is to show how vector search works underneath.

import math
import os
from collections import Counter

DOCS_DIR = "data/docs"

STOP_WORDS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "to", "of", "and",
    "or", "in", "on", "at", "for", "with", "do", "does", "how", "what",
    "when", "where", "who", "which", "can", "i", "my", "we", "our", "it",
    "this", "that", "you", "your",
}


def to_words(text):
    words = []
    for raw in text.lower().split():
        word = raw.strip(".,!?:;()#*\"'")
        if word and word not in STOP_WORDS:
            words.append(word)
    return words


def cosine_similarity(counter_a, counter_b):
    shared = set(counter_a) & set(counter_b)
    dot = sum(counter_a[w] * counter_b[w] for w in shared)
    length_a = math.sqrt(sum(n * n for n in counter_a.values()))
    length_b = math.sqrt(sum(n * n for n in counter_b.values()))
    if length_a == 0 or length_b == 0:
        return 0.0
    return dot / (length_a * length_b)


def build_index():
    """Read every document and return a list of chunks with their vectors."""
    index = []
    for filename in sorted(os.listdir(DOCS_DIR)):
        path = os.path.join(DOCS_DIR, filename)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for paragraph in text.split("\n\n"):
            paragraph = paragraph.strip()
            if not paragraph or paragraph.startswith("#"):
                continue
            index.append({
                "file": filename,
                "text": paragraph,
                "vector": Counter(to_words(paragraph)),
            })
    return index


def search(index, question, top_n=2):
    """Return the best matching chunks for a question, best first."""
    question_vector = Counter(to_words(question))
    scored = []
    for chunk in index:
        score = cosine_similarity(question_vector, chunk["vector"])
        if score > 0:
            scored.append((score, chunk))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [chunk for score, chunk in scored[:top_n]]
