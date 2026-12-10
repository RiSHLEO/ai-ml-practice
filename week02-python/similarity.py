import numpy as np

def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """Cosine similarity between two 1D vectors."""
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        raise ValueError("Cosine similarity is undefined for a zero vector")
    return (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))

def similarities(query: np.ndarray, docs: np.ndarray) -> np.ndarray:
    """Cosine similarity between the query and EVERY row of docs, with no loop."""
    dots = docs @ query                            # (4,)
    doc_norms = np.linalg.norm(docs, axis=1)       # (4,)
    query_norm = np.linalg.norm(query)             # single number
    scores = dots / (doc_norms * query_norm)       # (4,)
    return scores

def top_k(query: np.ndarray, docs: np.ndarray, k: int) -> np.ndarray:
    """Indices of the k most similar rows, best first."""
    return np.argsort(similarities(query, docs))[::-1][:k]

def main() -> None:
    doc_names = ["cats are great pets", "dogs are loyal", "stock market fell", "learn python programming"]
    docs = np.array([
        [0.9, 0.0, 0.1],
        [0.8, 0.1, 0.0],
        [0.0, 0.9, 0.2],
        [0.1, 0.1, 0.9],
        ])
    query = np.array([1.0, 0.0, 0.0])    # "something about pets"

    scores = similarities(query, docs)
    top_indices = top_k(query, docs, 2)

    for i in top_indices:
        name = doc_names[i]
        score = np.round(scores[i], 3)
        print(f"Name: {name}, Score: {score}")

    fast = similarities(query, docs)
    slow = np.array([cosine_similarity(doc, query) for doc in docs])
    print("Fast and slow agree:", np.allclose(fast, slow))

if __name__ == "__main__":
    main()