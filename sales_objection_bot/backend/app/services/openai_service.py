import os
import openai
openai.api_key = os.getenv('OPENAI_API_KEY')

def generate_initial_objection(industry: str, personality: str) -> str:
    # Short stub using OpenAI chat completion (replace model as appropriate)
    system = f"You are a simulated customer. Industry: {industry}. Personality: {personality}. Provide a short realistic objection (1-2 sentences) covering common sales concerns."
    try:
        resp = openai.ChatCompletion.create(
            model='gpt-4o-mini',
            messages=[{'role':'system','content':system},{'role':'user','content':'Start with a single short objection.'}],
            max_tokens=60,
            temperature=0.9
        )
        text = resp['choices'][0]['message']['content'].strip()
        return text
    except Exception as e:
        # fallback simple objection
        return "I can't afford this right now."

def analyze_reply(transcript: str):
    # Simple analyzer stub: ask OpenAI to score the reply
    prompt = f"Evaluate the seller response transcript and return a JSON with score (0-100) and 3 suggestions. Transcript: {transcript}"
    try:
        resp = openai.ChatCompletion.create(
            model='gpt-4o-mini',
            messages=[{'role':'user','content':prompt}],
            max_tokens=200
        )
        text = resp['choices'][0]['message']['content'].strip()
        # Return raw text; client UI can display it. For robust use, parse JSON from response.
        return {'analysis': text}
    except Exception as e:
        return {'analysis': 'Could not analyze reply at this time.'}
