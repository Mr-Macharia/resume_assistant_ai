import hashlib
from collections import Counter

def smart_summarize(text: str, max_length: int = 50) -> str:
    words = text.lower().split()
    word_freq = Counter(words)
    scored = sorted(((w, word_freq[w]) for w in set(words)), key=lambda x: -x[1])
    top_words = [w for w, _ in scored[:max_length]]
    return " ".join(top_words)


def hash_match(content: str, hash_value: str, algorithm: str = "sha256") -> bool:
    h = hashlib.new(algorithm)
    h.update(content.encode())
    return h.hexdigest() == hash_value