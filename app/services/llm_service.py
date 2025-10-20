import httpx
from app.core.config import settings

async def generate_draft_from_text(text: str) -> str:
    prompt = f"Based on the following text, write a short blog post:\n\n{text}"
    headers = {
        "Authorization": f"Bearer {settings.PERPLEXITY_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": settings.PERPLEXITY_MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
    }
    async with httpx.AsyncClient() as client:
        response = await client.post("https://api.perplexity.ai/chat/completions", headers=headers, json=data)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
