from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json

model = SentenceTransformer('all-MiniLM-L6-v2')

sample_inputs = [
    {"id": "lead_001", "text": "I want to book a demo"},
    {"id": "lead_002", "text": "Please share pricing plans"},
    {"id": "lead_003", "text": "I need support help"},
    {"id": "lead_004", "text": "Interested in AI chatbot"},
    {"id": "lead_005", "text": "Looking for automation tools"}
]


def find_similar(query, inputs):
    texts = [item["text"] for item in inputs]

    input_embeddings = model.encode(texts)
    query_embedding = model.encode([query])

    similarities = cosine_similarity(query_embedding, input_embeddings)[0]

    best_idx = similarities.argmax()

    return {
        "query": query,
        "top_match": inputs[best_idx],
        "score": float(similarities[best_idx])
    }


if __name__ == "__main__":
    query = "What is the cost?"
    result = find_similar(query, sample_inputs)
    print(json.dumps(result, indent=2))