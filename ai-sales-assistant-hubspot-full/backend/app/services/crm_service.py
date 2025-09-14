import httpx, time
from app.core.config import settings
from urllib.parse import urljoin

HUBSPOT_BASE = "https://api.hubapi.com"

async def create_or_update_hubspot_contact(token: str, email: str, properties: dict):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    search_url = urljoin(HUBSPOT_BASE, "/crm/v3/objects/contacts/search")
    query = {"filterGroups":[{"filters":[{"propertyName":"email","operator":"EQ","value":email}]}],"properties":["email","firstname","lastname"]}
    async with httpx.AsyncClient() as client:
        r = await client.post(search_url, json=query, headers=headers, timeout=30)
        data = r.json()
        if data.get("results"):
            cid = data["results"][0]["id"]
            upd_url = urljoin(HUBSPOT_BASE, f"/crm/v3/objects/contacts/{cid}")
            await client.patch(upd_url, json={"properties": properties}, headers=headers)
            return cid
        else:
            create_url = urljoin(HUBSPOT_BASE, "/crm/v3/objects/contacts")
            r2 = await client.post(create_url, json={"properties": properties}, headers=headers)
            return r2.json().get("id")

async def create_hubspot_deal(token: str, properties: dict):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    url = urljoin(HUBSPOT_BASE, "/crm/v3/objects/deals")
    async with httpx.AsyncClient() as client:
        r = await client.post(url, json={"properties": properties}, headers=headers)
        return r.json()

async def refresh_hubspot_token(refresh_token: str):
    """
    Use HubSpot OAuth refresh token flow to obtain a new access token.
    """
    url = "https://api.hubapi.com/oauth/v1/token"
    data = {
        "grant_type": "refresh_token",
        "client_id": settings.hubspot_client_id,
        "client_secret": settings.hubspot_client_secret,
        "refresh_token": refresh_token
    }
    async with httpx.AsyncClient() as client:
        r = await client.post(url, data=data, timeout=30)
        if r.status_code != 200:
            return {"error": True, "status_code": r.status_code, "text": r.text}
        jd = r.json()
        # sd: returns access_token, refresh_token, expires_in
        return {"error": False, "data": jd}

async def get_valid_token(db):
    """
    Fetch the most recent HubSpotToken from DB and refresh if expired.
    Returns access_token or raises Exception.
    """
    from app.models.orm import HubSpotToken
    token = db.query(HubSpotToken).order_by(HubSpotToken.created_at.desc()).first()
    if not token:
        raise Exception("No HubSpot token found. Connect via /api/hubspot/auth first.")
    now = int(time.time())
    if token.expires_at and token.expires_at < now - 30:
        # refresh
        resp = await refresh_hubspot_token(token.refresh_token)
        if resp.get('error'):
            raise Exception(f"Failed to refresh token: {resp}")
        data = resp.get('data')
        token.access_token = data.get('access_token')
        token.refresh_token = data.get('refresh_token', token.refresh_token)
        expires_in = data.get('expires_in')
        if expires_in:
            token.expires_at = int(time.time()) + int(expires_in)
        db.add(token)
        db.commit()
        db.refresh(token)
    return token.access_token
