import os
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from dotenv import load_dotenv
import uuid
from app.services.openai_service import generate_initial_objection
from fastapi.responses import JSONResponse

load_dotenv()

app = FastAPI(title="Sales Objection Trainer API")

class SessionCreate(BaseModel):
    industry: str
    personality: str

@app.post('/api/session/create')
async def create_session(payload: SessionCreate):
    # create a session id, generate initial objection via OpenAI stub
    session_id = "sess_" + uuid.uuid4().hex[:8]
    try:
        initial = generate_initial_objection(payload.industry, payload.personality)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    # NOTE: In production save session into DB and issue Agora token
    return JSONResponse({'sessionId': session_id, 'initialObjection': initial, 'agoraToken': None, 'channelName': session_id})

@app.get('/api/health')
async def health():
    return {'status':'ok'}

@app.post('/api/agora/token')
async def agora_token(req: Request):
    data = await req.json()
    channel = data.get('channel')
    if not channel:
        raise HTTPException(status_code=400, detail='channel is required')
    # Placeholder: implement Agora token generation using Agora SDK on backend
    return {'token': 'AGORA_TOKEN_PLACEHOLDER', 'appId': os.getenv('AGORA_APP_ID')}

@app.post('/api/feedback/{session_id}')
async def feedback(session_id: str, req: Request):
    data = await req.json()
    transcript = data.get('transcript','')
    # Call OpenAI feedback analyzer (stub)
    from app.services.openai_service import analyze_reply
    result = analyze_reply(transcript)
    return result

@app.post('/webhook/stripe')
async def stripe_webhook(request: Request):
    # Placeholder for Stripe webhook handling
    payload = await request.body()
    # In production, verify signature with STRIPE_WEBHOOK_SECRET
    return {'status':'received'}
