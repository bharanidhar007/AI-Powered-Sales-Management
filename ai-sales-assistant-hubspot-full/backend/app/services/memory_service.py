import json
import redis
from app.core.config import settings
r = redis.from_url(settings.redis_url, decode_responses=True)

SHORT_TERM_KEY = "conv:{lead_id}"

def push_short_term(lead_id: int, role: str, text: str):
    key = SHORT_TERM_KEY.format(lead_id=lead_id)
    r.rpush(key, json.dumps({"role": role, "text": text}))
    r.expire(key, 60*60*24)

def get_short_term(lead_id: int, limit=10):
    key = SHORT_TERM_KEY.format(lead_id=lead_id)
    if not r.exists(key):
        return []
    items = r.lrange(key, -limit, -1)
    return [json.loads(i) for i in items]

def persist_interaction(db, lead_id: int, role: str, text: str, meta=None):
    from app.models.orm import Interaction
    inter = Interaction(lead_id=lead_id, role=role, text=text, meta=meta or {})
    db.add(inter)
    db.commit()
    db.refresh(inter)
    return inter
