import json
import os
import urllib.request
from pathlib import Path

from dotenv import load_dotenv
from pinecone import Pinecone


# --------------------------------------------------
# Configuration
# --------------------------------------------------

load_dotenv(dotenv_path=Path.cwd() / ".env", override=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

INDEX_NAME = "banoqabil-assignment-02"
NAMESPACE = "banoqabil-assignment-02-v1"

EMBEDDING_MODEL = "gemini-embedding-001"
EMBEDDING_DIMENSION = 768

DEFAULT_TOP_K = 4


# --------------------------------------------------
# Gemini query embedding
# --------------------------------------------------

def embed_query(text: str) -> list[float]:
    """Convert a user question into a Gemini embedding."""

    if not GOOGLE_API_KEY:
        raise RuntimeError("GOOGLE_API_KEY is missing.")

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Query text cannot be empty.")

    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        f"models/{EMBEDDING_MODEL}:embedContent"
    )

    payload = {
        "model": f"models/{EMBEDDING_MODEL}",
        "content": {
            "parts": [{"text": text.strip()}]
        },
        "taskType": "RETRIEVAL_QUERY",
        "outputDimensionality": EMBEDDING_DIMENSION
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": GOOGLE_API_KEY
        },
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=60) as response:
        result = json.loads(response.read().decode("utf-8"))

    vector = result["embedding"]["values"]

    if len(vector) != EMBEDDING_DIMENSION:
        raise ValueError(
            f"Expected {EMBEDDING_DIMENSION} dimensions, "
            f"received {len(vector)}."
        )

    return [float(value) for value in vector]


# --------------------------------------------------
# Pinecone connection
# --------------------------------------------------

def get_pinecone_index():
    """Connect to the existing Bano Qabil Pinecone index."""

    if not PINECONE_API_KEY:
        raise RuntimeError("PINECONE_API_KEY is missing.")

    pc = Pinecone(api_key=PINECONE_API_KEY)

    return pc.Index(INDEX_NAME)


# --------------------------------------------------
# Semantic similarity search
# --------------------------------------------------

def search_documents(question: str, top_k: int = DEFAULT_TOP_K) -> list[dict]:
    """Retrieve relevant documents while filtering duplicated boilerplate."""

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question must be a non-empty string.")

    if not isinstance(top_k, int) or top_k < 1:
        raise ValueError("top_k must be a positive integer.")

    query_vector = embed_query(question.strip())
    index = get_pinecone_index()

    # Retrieve more candidates so irrelevant duplicate pages
    # do not occupy all the final result positions.
    candidate_count = max(40, top_k * 10)

    results = index.query(
        vector=query_vector,
        top_k=candidate_count,
        namespace=NAMESPACE,
        include_metadata=True,
    )

    generic_text = (
        "Bano Qabil Alkhidmat Foundation Pakistan Initiative - "
        "Empowering Pakistan's youth with world-class IT education "
        "and training programs to build a brighter digital future."
    ).lower()

    documents = []

    for match in results.matches:
        metadata = match.metadata or {}
        text = metadata.get("text", "").strip()

        # Exclude known duplicated, generic page descriptions.
        if not text or generic_text in text.lower():
            continue

        documents.append({
            "id": match.id,
            "score": float(match.score or 0),
            "text": text,
            "title": metadata.get("title", ""),
            "source": metadata.get("source", ""),
            "chunk_index": metadata.get("chunk_index", 0),
            "start_index": metadata.get("start_index", 0),
        })

    return documents[:top_k]
