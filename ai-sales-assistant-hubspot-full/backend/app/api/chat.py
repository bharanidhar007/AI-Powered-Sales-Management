from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.openai_client import generate_reply
from app.services.memory_service import push_short_term, get_short_term, persist_interaction
from app.db import get_db
from sqlalchemy.orm import Session
from app.models.orm import Lead

router = APIRouter()

class ChatRequest(BaseModel):
    lead_id: int
    message: str

@router.post("/chat")
async def chat(req: ChatRequest, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == req.lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    push_short_term(req.lead_id, "user", req.message)
    persist_interaction(db, req.lead_id, "lead", req.message)
    recent = get_short_term(req.lead_id, limit=10)
    messages = [{"role": m["role"], "content": m["text"]} for m in recent]
    messages.append({"role":"user", "content": req.message})
    reply = generate_reply(messages)
    push_short_term(req.lead_id, "assistant", reply)
    persist_interaction(db, req.lead_id, "assistant", reply)
    actions = []
    if "book" in reply.lower() or "demo" in reply.lower():
        actions.append({"type":"book_demo"})
    return {"reply": reply, "actions": actions}
