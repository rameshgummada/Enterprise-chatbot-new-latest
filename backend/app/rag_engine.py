from google import genai
import numpy as np

from app.config import GCP_LOCATION, GCP_PROJECT_ID


class RAGEngine:
    def __init__(self):
        if not GCP_PROJECT_ID:
            raise ValueError("GCP_PROJECT_ID is not set. Add it to your environment or .env file.")
        self.client = genai.Client(
            vertexai=True,
            project=GCP_PROJECT_ID,
            location=GCP_LOCATION,
        )
        self.docs = []
        self.vectors = []

    def _embed_text(self, text: str):
        response = self.client.models.embed_content(
            model="gemini-embedding-001",
            contents=text,
        )
        return np.array(response.embeddings[0].values)

    def add_docs(self, docs):
        self.docs = docs
        self.vectors = [self._embed_text(d["question"]) for d in docs]

    def search(self, query: str, top_k: int = 3):
        if not self.docs:
            return []
        q_emb = self._embed_text(query)
        scores = [float(np.dot(q_emb, v)) for v in self.vectors]
        idx = np.argsort(scores)[-top_k:][::-1]
        return [self.docs[i] for i in idx]
