from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai

from app.rag_engine import RAGEngine
from app.faq_loader import load_faq
from app.config import GCP_LOCATION, GCP_PROJECT_ID

if not GCP_PROJECT_ID:
    raise ValueError("GCP_PROJECT_ID is not set. Add it to your environment or .env file.")

client = genai.Client(
    vertexai=True,
    project=GCP_PROJECT_ID,
    location=GCP_LOCATION,
)

docs = load_faq()
rag = RAGEngine()
rag.add_docs(docs)

app = FastAPI(title="Enterprise Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    user: str


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.post("/chat")
def chat(req: ChatRequest):
    context_docs = rag.search(req.message)
    context_text = "\n\n".join(
        [f"Q: {d['question']}\nA: {d['answer']}" for d in context_docs]
    )

    prompt = f"""
You are a helpful enterprise assistant. Answer the user only from the provided context.
If the answer is not in the context, say you do not see that information in the FAQ knowledge base.

Context:
{context_text}

User question:
{req.message}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return {"reply": response.text}
