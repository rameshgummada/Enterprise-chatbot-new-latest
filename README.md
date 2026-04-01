# Enterprise Chatbot Migrated

A small end-to-end starter project with:
- FastAPI backend
- RAG over a CSV FAQ file
- Gemini on Vertex AI using Application Default Credentials
- Modern HTML chat UI
- Simple Node.js bot stub
- Dockerfile, Harness pipeline example, and Terraform placeholder

## Project structure

```text
enterprise-chatbot-migrated/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── rag_engine.py
│   │   ├── faq_loader.py
│   │   └── config.py
│   ├── data/faq.csv
│   ├── .env.example
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   └── index.html
├── bot/
│   ├── index.js
│   └── package.json
├── terraform/
│   └── gcp/
│       └── README.md
└── cicd/
    └── harness-pipeline.yml
```

## What this project does

1. The frontend sends a chat message to the FastAPI backend.
2. The backend embeds the user question and FAQ questions.
3. The RAG engine retrieves the most relevant FAQ items.
4. Gemini generates a final answer from the retrieved FAQ context.
5. The response is returned to the UI.

## Prerequisites

- Python 3.11+
- Node.js 18+ for the bot stub
- Google Cloud SDK installed
- A GCP project with Vertex AI enabled

## Authentication model

This starter uses **Application Default Credentials** instead of a Gemini API key.

For local development run:

```bash
gcloud config set project YOUR_GCP_PROJECT_ID
gcloud auth application-default login
gcloud services enable aiplatform.googleapis.com
```

## Backend setup

Open a terminal in `backend/`.

### 1) Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2) Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3) Create environment file

```bash
cp .env.example .env
```

Edit `.env` and set:

```env
GCP_PROJECT_ID=your-gcp-project-id
GCP_LOCATION=us-central1
```

### 4) Run backend

```bash
uvicorn app.main:app --reload --port 8000
```

### 5) Test backend

Open:
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/healthz`

Example request body for `/chat`:

```json
{
  "message": "What is VPN?",
  "user": "ramesh"
}
```

## Frontend setup

Open another terminal in `frontend/`.

### Option A: quick local server

```bash
python3 -m http.server 5500
```

Open:

```text
http://127.0.0.1:5500
```

The page calls the backend at `http://127.0.0.1:8000/chat`.

## Bot stub setup

Open another terminal in `bot/`.

```bash
npm install
npm start
```

This starts a simple local bot stub on `http://127.0.0.1:3978` that forwards messages to the FastAPI backend.

## Docker build

Open a terminal in `backend/`.

```bash
docker build -t enterprise-chatbot-backend:latest .
docker run --rm -p 8000:8000 --env-file .env enterprise-chatbot-backend:latest
```

When containerizing for GCP, prefer workload identity or service-account-based auth rather than manual login inside the container.

## FAQ data format

The backend expects `backend/data/faq.csv` with these columns:

```csv
question,answer
What is VPN?,VPN is a secure network tunnel to access resources.
How to reset password?,Click on 'Forgot Password' link on login page.
```

## Common issues

### Import or SDK errors
Make sure you installed `google-genai`, not `google-generativeai`.

### Auth errors
Run:

```bash
gcloud auth application-default login
```

### Project errors
Make sure `.env` contains the correct `GCP_PROJECT_ID`.

### CORS or browser issues
CORS is already enabled in `backend/app/main.py`. Serve the frontend through `python3 -m http.server 5500` instead of opening the HTML file directly.

## Next improvements

- Replace in-memory vectors with a persistent vector database
- Add real Teams Bot Framework integration
- Add Terraform for Cloud Run, Artifact Registry, IAM, and secrets
- Add tests and structured logging
- Secure backend endpoints before production use
