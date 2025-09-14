from fastapi import APIRouter, HTTPException, Depends
from urllib.parse import urlencode
from app.core.config import settings
from fastapi.responses import RedirectResponse
import requests, time
from app.db import get_db
from sqlalchemy.orm import Session
from app.models.orm import HubSpotToken

router = APIRouter()

@router.get("/hubspot/auth")
def hubspot_auth():
    qs = urlencode({
        "client_id": settings.hubspot_client_id,
        "redirect_uri": settings.hubspot_redirect_uri,
        "scope": "crm.objects.contacts.write crm.objects.deals.write automation.webhooks.write",
    })
    url = f"https://app.hubspot.com/oauth/authorize?{qs}"
    return RedirectResponse(url)

@router.get("/hubspot/oauth/callback")
def hubspot_callback(code: str, db: Session = Depends(get_db)):
    url = "https://api.hubapi.com/oauth/v1/token"
    data = {
        "grant_type":"authorization_code",
        "client_id": settings.hubspot_client_id,
        "client_secret": settings.hubspot_client_secret,
        "redirect_uri": settings.hubspot_redirect_uri,
        "code": code
    }
    r = requests.post(url, data=data)
    if r.status_code != 200:
        raise HTTPException(status_code=400, detail=r.text)
    token_data = r.json()
    expires_in = token_data.get('expires_in')
    expires_at = None
    if expires_in:
        expires_at = int(time.time()) + int(expires_in)
    # store token in DB (simple single token store for MVP)
    t = HubSpotToken(
        access_token=token_data.get('access_token'),
        refresh_token=token_data.get('refresh_token'),
        scope=token_data.get('scope'),
        expires_at=expires_at
    )
    db.add(t)
    db.commit()
    db.refresh(t)
    return {"status":"ok", "token_id": t.id, "raw": token_data}
