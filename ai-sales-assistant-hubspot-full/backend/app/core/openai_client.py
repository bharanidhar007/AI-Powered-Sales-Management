import openai
from app.core.config import settings

openai.api_key = settings.openai_api_key

SYSTEM_PROMPT = """You are an AI Sales Assistant. Your tasks:
- Qualify leads (ask about budget, timeline, decision-maker, pain points).
- Provide succinct answers to FAQs (pricing, onboarding, integrations).
- Present next steps (book demo, send email, create task) and generate concise qualification summary.
Make answers brief, helpful, and ask one question at a time when qualifying.
"""

def generate_reply(messages, max_tokens=300, temperature=0.2):
    resp = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role":"system","content":SYSTEM_PROMPT}] + messages,
        max_tokens=max_tokens,
        temperature=temperature
    )
    return resp.choices[0].message["content"].strip()
