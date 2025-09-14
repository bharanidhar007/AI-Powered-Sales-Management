from fastapi import FastAPI
from app.api import chat, hubspot_oauth, leads, hubspot_webhooks, hubspot_sync

app = FastAPI(title="AI Sales Assistant — HubSpot Full Sync")

app.include_router(chat.router, prefix="/api")
app.include_router(hubspot_oauth.router, prefix="/api")
app.include_router(leads.router, prefix="/api")
app.include_router(hubspot_webhooks.router, prefix="/api")
app.include_router(hubspot_sync.router, prefix="/api")
