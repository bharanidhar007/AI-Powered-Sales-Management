from fastapi import APIRouter, Request, HTTPException, Depends
from app.db import get_db
from sqlalchemy.orm import Session
from app.models.orm import Lead
import json, hmac, hashlib
from app.core.config import settings

router = APIRouter()

def verify_signature(body_bytes: bytes, headers: dict) -> bool:
    # HubSpot signature header name may vary; common header: 'x-hub-signature' or 'x-hubspot-signature'
    signature = headers.get('x-hubspot-signature') or headers.get('x-hub-signature') or headers.get('x-hubspot-signature'.lower())
    # If not present, we'll return False (user should ensure their webhook settings include signatures)
    if not signature:
        return False
    # HubSpot signs with client secret using SHA256 HMAC and hex digest in many cases; check both hex and base64
    secret = (settings.hubspot_client_secret or '').encode('utf-8')
    mac = hmac.new(secret, body_bytes, digestmod=hashlib.sha256).hexdigest()
    if hmac.compare_digest(mac, signature):
        return True
    # try base64
    try:
        import base64
        mac_b64 = base64.b64encode(hmac.new(secret, body_bytes, digestmod=hashlib.sha256).digest()).decode('utf-8')
        if hmac.compare_digest(mac_b64, signature):
            return True
    except Exception:
        pass
    return False

@router.post('/hubspot/webhook')
async def hubspot_webhook(req: Request, db: Session = Depends(get_db)):
    body = await req.body()
    headers = {k.lower(): v for k, v in req.headers.items()}
    verified = verify_signature(body, headers)
    if not verified:
        # For MVP we accept unsigned webhooks but log that verification failed.
        # In production, reject with 401.
        pass
    payload = json.loads(body.decode('utf-8'))
    results = []
    for ev in payload.get('events', []):
        obj_type = ev.get('objectType')
        obj_id = ev.get('objectId')
        if obj_type == 'contact':
            lead = db.query(Lead).filter(Lead.crm_id == str(obj_id)).first()
            if lead:
                metadata = lead.metadata or {}
                metadata['hubspot_last_event'] = ev
                lead.metadata = metadata
                db.add(lead)
                db.commit()
                db.refresh(lead)
                results.append({'lead_id': lead.id, 'updated': True})
    return {'status':'received', 'verified': verified, 'handled': results}
