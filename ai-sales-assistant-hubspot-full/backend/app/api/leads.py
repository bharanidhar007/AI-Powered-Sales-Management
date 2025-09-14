from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional
from app.db import get_db
from sqlalchemy.orm import Session
from app.models.orm import Lead, HubSpotToken
from datetime import datetime

router = APIRouter()

class LeadCreate(BaseModel):
    name: str
    email: EmailStr
    metadata: Optional[dict] = {}

class LeadUpdate(BaseModel):
    name: Optional[str]
    email: Optional[EmailStr]
    metadata: Optional[dict]

@router.post("/leads", response_model=dict)
def create_lead(payload: LeadCreate, db: Session = Depends(get_db)):
    lead = Lead(name=payload.name, email=payload.email, metadata=payload.metadata)
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return {"id": lead.id, "name": lead.name, "email": lead.email, "metadata": lead.metadata}

@router.get("/leads", response_model=list)
def list_leads(db: Session = Depends(get_db)):
    leads = db.query(Lead).order_by(Lead.created_at.desc()).all()
    return [{"id":l.id,"name":l.name,"email":l.email,"crm_id":l.crm_id,"crm_provider":l.crm_provider,"metadata":l.metadata} for l in leads]

@router.get("/leads/{lead_id}", response_model=dict)
def get_lead(lead_id: int, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return {"id":lead.id,"name":lead.name,"email":lead.email,"crm_id":lead.crm_id,"crm_provider":lead.crm_provider,"metadata":lead.metadata}

@router.put("/leads/{lead_id}", response_model=dict)
def update_lead(lead_id: int, payload: LeadUpdate, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    if payload.name is not None:
        lead.name = payload.name
    if payload.email is not None:
        lead.email = payload.email
    if payload.metadata is not None:
        lead.metadata = payload.metadata
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return {"id":lead.id,"name":lead.name,"email":lead.email,"crm_id":lead.crm_id,"crm_provider":lead.crm_provider,"metadata":lead.metadata}

@router.delete("/leads/{lead_id}", response_model=dict)
def delete_lead(lead_id: int, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    db.delete(lead)
    db.commit()
    return {"status":"deleted"}

# Endpoint to list stored HubSpot tokens (for debugging in MVP)
@router.get('/hubspot/tokens', response_model=list)
def list_tokens(db: Session = Depends(get_db)):
    tokens = db.query(HubSpotToken).all()
    return [{"id":t.id, "created_at": t.created_at.isoformat()} for t in tokens]
