# AI Sales Objection Handling Bot - Starter Full-Stack Repo

This repository is a **starter full-stack** implementation for an AI-powered sales objection handling bot.
It includes:
- Next.js frontend (simple UI for industry & personality selection + practice page)
- FastAPI backend (session creation, Agora token generator stub, OpenAI + ElevenLabs orchestration stubs, Stripe webhook stub)
- Docker & docker-compose for local development
- .env.example with required environment variables

IMPORTANT: This is a **starter** repo with integration placeholders. Replace the `*_PLACEHOLDER*` values in `.env` with real API keys and implement the provider-specific pieces (Agora token generation, OpenAI streaming orchestration) for production use.

## What’s included
- frontend/
- backend/
- docker-compose.yml
- README.md
- .env.example

## How to run (local dev)
1. Copy `.env.example` to `.env` and populate keys.
2. Start backend:
   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload --port 8000
   ```
3. Start frontend:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
4. Open http://localhost:3000

## Notes
- Agora token generation and low-latency voice routing require secure backend implementation. The backend includes a placeholder for generating tokens — replace with official Agora SDK logic.
- OpenAI / ElevenLabs integration examples are provided as stubs in `backend/app/services/`.
- Stripe webhook handler is included as a stub — configure webhook endpoint URL in Stripe dashboard.

## Files of interest
- `backend/app/main.py` — FastAPI app and endpoints
- `backend/app/services/openai_service.py` — prompts & feedback stubs
- `frontend/pages/practice.tsx` — UI to start a session
