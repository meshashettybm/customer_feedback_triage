import json
import requests
from config.settings import *
from config.prompts import *

# Azure OpenAI REST endpoint for chat completions
CHAT_COMPLETIONS_URL = (
    f"{AZURE_OPENAI_ENDPOINT}/openai/deployments/"
    f"{AZURE_OPENAI_DEPLOYMENT}/chat/completions"
    f"?api-version={AZURE_OPENAI_API_VERSION}"
)

HEADERS = {
    "Content-Type": "application/json",
    "api-key": AZURE_OPENAI_API_KEY
}


def classify_feedback_llm(feedback: str) -> dict:
    payload = {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": USER_PROMPT_TEMPLATE.format(feedback=feedback)
            }
        ],
        "temperature": 0.2
    }

    response = requests.post(
        CHAT_COMPLETIONS_URL,
        headers=HEADERS,
        json=payload,
        timeout=30
    )

    response.raise_for_status()  # raises HTTPError if 4xx/5xx

    content = response.json()["choices"][0]["message"]["content"]
    return json.loads(content)
