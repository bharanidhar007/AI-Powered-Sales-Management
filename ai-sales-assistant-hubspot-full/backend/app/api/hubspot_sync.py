from fastapi import APIRouter, Depends, HTTPException
from app.db import get_db
from sqlalchemy.orm import Session
from app.models.orm import Lead
from app.services.crm_service import get_valid_token, create_or_update_hubspot_contact, create_hubspot_deal
from datetime import datetime

router = APIRouter()

@router.post('/hubspot/sync/{lead_id}')
async def sync_lead_to_hubspot(lead_id: int, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail='Lead not found')
    try:
        token = await get_valid_token(db)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    # prepare contact properties
    props = {
        'email': lead.email,
        'firstname': lead.name.split(' ')[0] if lead.name else '',
        'lastname': ' '.join(lead.name.split(' ')[1:]) if lead.name and len(lead.name.split(' '))>1 else ''
    }
    cid = await create_or_update_hubspot_contact(token, lead.email, props)
    # store crm id on lead
    lead.crm_id = str(cid)
    lead.crm_provider = 'hubspot'
    meta = lead.metadata or {}
    meta['hubspot_synced_at'] = datetime.utcnow().isoformat()
    lead.metadata = meta
    db.add(lead)
    db.commit()
    db.refresh(lead)
    # optionally create a small 'intro' deal
    deal_props = {
        'dealname': f"Intro: {lead.name or lead.email}",
        'amount': '0',
        'pipeline': 'default'
    }
    deal_resp = await create_hubspot_deal(token, deal_props)
    return {'status':'synced', 'contact_id': cid, 'deal': deal_resp}
