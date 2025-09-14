# AI Sales Assistant — Full HubSpot Sync MVP

This repository contains a runnable MVP implementing:
- Leads CRUD (create/list/get/update/delete)
- HubSpot OAuth (store token) with expires tracking
- Token refresh logic (server-side)
- Sync endpoint to create/update contact and create a simple deal in HubSpot
- Webhook receiver with signature verification (best-effort) to update lead metadata
- Simple Next.js frontend with lead management and sync button
- Chat endpoint wired to OpenAI for conversational flows (optional)

## Quickstart (local)

1. Copy `.env.example` to `.env` and fill in your keys.
2. Start services:
   ```bash
   docker-compose up --build
   ```
3. Initialize the database after Postgres is ready:
   ```bash
   docker exec -it $(docker ps --filter "ancestor=backend" --format "{{.ID}}" | head -n 1) python -m app.db.init_db
   ```
   or run locally: `python backend/app/db/init_db.py` (ensure DATABASE_URL points to your DB)
4. Open the frontend: `http://localhost:3000` to create leads.
5. Connect HubSpot: visit `http://localhost:8000/api/hubspot/auth` and follow OAuth. On success a token record will be stored.
6. On the frontend, open a lead and click **Sync to HubSpot**. The backend will find a token, refresh if needed, create/update contact, and create a simple deal.

## Webhook setup and verification
- In HubSpot, configure a webhook subscription to call `/api/hubspot/webhook` for contact events.
- HubSpot can sign requests using your app's client secret. This code attempts to verify signatures with SHA256 HMAC when possible.
- If verification fails (for example, header name mismatch or signing disabled), the webhook will still be accepted for MVP but `verified` will be false in the response. In production, you should reject unverified requests (return 401).

## Security & production notes
- Tokens are stored in plaintext in DB (MVP). Use a vault or encryption for production.
- Implement full signature validation against HubSpot docs and reject invalid webhooks.
- Use Alembic for migrations; add auth (JWT/OAuth) and multi-user token mapping.
- Implement rate-limiting and retries for external API calls.

## Future improvements
- Per-user HubSpot tokens and role-based access control.
- Background job queue for syncing large batches (Celery/RQ).
- Full NLU & structured action extraction from the LLM (JSON actions for CRM ops).
- Integrate calendar/email (Google, Outlook) for booking demos automatically.
- Replace simple memory with a vector DB (Pinecone/Weaviate) for long-term knowledge and FAQ retrieval.
- Add analytics dashboard: conversion rates, time-to-demo, top lead sources.
