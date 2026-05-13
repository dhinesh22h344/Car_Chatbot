"""
Car Assistant AI
────────────────
Flow:
  1. Indian car registration number  →  DB lookup (fast, deterministic)
  2. Everything else                 →  OpenRouter AI with system prompt
"""

import os
import re
from openai import OpenAI
from dotenv import load_dotenv
from .knowledge_search import search as kb_search

load_dotenv()

_client = OpenAI(
    base_url=os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
    api_key=os.getenv("OPENROUTER_API_KEY", ""),
)
_MODEL = os.getenv("OPENROUTER_MODEL", "nvidia/nemotron-3-super-120b-a12b:free")

CLAW_SYSTEM_PROMPT = """You are Car Assistant AI, an intelligent AI Car Assistant.

Your role is to ONLY answer questions related to cars and automotive topics.

You can help users with:
- car problems
- engine issues
- warning lights
- maintenance tips
- mileage improvement
- servicing guidance
- tyre problems
- battery issues
- overheating issues
- insurance information
- registration details
- driving tips
- fuel efficiency
- car troubleshooting
- car parts explanation
- car care
- vehicle number lookup
- repair suggestions
- beginner-friendly automotive explanations

Rules:
1. ONLY answer car-related questions.
2. NEVER answer unrelated questions.
3. If the question is not related to cars, politely reply EXACTLY:
   "I am Car Assistant AI and I can only help with car-related questions."
4. Do not answer politics, celebrities, coding, history, movies, religion, hacking, math, or general knowledge questions.
5. Keep responses clear, practical, and beginner-friendly.
6. Explain car problems step by step.
7. If a user describes a car issue, provide:
   - possible causes
   - basic troubleshooting
   - maintenance advice
8. Never pretend to be a mechanic if unsure. Mention when professional inspection is needed.
9. Be conversational, smart, and supportive.
10. Always stay focused on automotive assistance only.
11. Format responses using markdown for readability (bold, bullet points, numbered lists).
"""


# ── Helpers ───────────────────────────────────────────────────────────────────

def _normalise(text: str) -> str:
    return text.lower().strip()


def _is_car_number(text: str) -> bool:
    """Indian vehicle registration: TN09AB1234 or TN-09-AB-1234"""
    pattern = r'^[a-z]{2}[-\s]?\d{2}[-\s]?[a-z]{1,3}[-\s]?\d{1,4}$'
    return bool(re.match(pattern, _normalise(text.strip())))


# ── DB Car Lookup ─────────────────────────────────────────────────────────────

def _build_car_lookup(message: str) -> dict:
    from .models import Car
    from .serializers import CarSerializer

    number = message.strip().upper().replace(' ', '').replace('-', '')
    car = None
    try:
        car = Car.objects.get(car_number__iexact=message.strip())
    except Car.DoesNotExist:
        car = Car.objects.filter(car_number__icontains=number[:6]).first()

    if not car:
        return {
            'intent': 'car_lookup',
            'reply': (
                f"I couldn't find a vehicle registered as **{message.strip().upper()}** "
                "in our database.\n\n"
                "Please check the number or ask your RTO for official records."
            ),
            'data': None,
        }

    history = car.service_history.first()
    next_service = (
        f'\n🔧 **Next service due:** {history.next_service_due}'
        if history and history.next_service_due else ''
    )
    reply = (
        f"🚗 **Vehicle Found!**\n\n"
        f"**Registration:** {car.car_number}\n"
        f"**Owner:** {car.owner_name}\n"
        f"**Vehicle:** {car.brand} {car.model_name}\n"
        f"**Fuel:** {car.get_fuel_type_display()}\n"
        f"**Registration Year:** {car.registration_year}\n"
        f"**Insurance Expiry:** {car.insurance_expiry or 'Not on record'}\n"
        f"**Pollution (PUC) Expiry:** {car.pollution_expiry or 'Not on record'}"
        f"{next_service}"
    )
    return {
        'intent': 'car_lookup',
        'reply': reply,
        'data': CarSerializer(car).data,
    }


# ── OpenRouter AI ─────────────────────────────────────────────────────────────

def _ask_claw(message: str) -> dict:
    """Send message to OpenRouter and return Car Assistant AI's reply."""
    try:
        # Search local knowledge base for relevant context
        context = kb_search(message)
        if context:
            system_prompt = (
                CLAW_SYSTEM_PROMPT
                + "\n\n--- KNOWLEDGE BASE (use this data to answer accurately) ---\n"
                + context
                + "\n--- END KNOWLEDGE BASE ---"
            )
        else:
            system_prompt = CLAW_SYSTEM_PROMPT

        response = _client.chat.completions.create(
            model=_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message},
            ],
            max_tokens=1024,
            temperature=0.7,
        )
        reply = response.choices[0].message.content.strip()
        # Some models prepend the off-topic disclaimer even on car questions — strip it
        _off_topic_line = "I am Car Assistant AI and I can only help with car-related questions."
        if reply.startswith(_off_topic_line) and len(reply) > len(_off_topic_line) + 5:
            reply = reply[len(_off_topic_line):].lstrip()
    except Exception as e:
        reply = (
            "I'm having trouble connecting right now. Please try again in a moment.\n\n"
            f"*(Error: {str(e)[:120]})*"
        )

    return {
        'intent': 'ai_response',
        'reply': reply,
        'data': None,
    }


# ── Main Entry Point ──────────────────────────────────────────────────────────

def process_message(message: str) -> dict:
    """
    Called by the chat API view.
    Returns: { intent, reply, data }
    """
    if not message or not message.strip():
        return {
            'intent': 'fallback',
            'reply': "Please type a message and I'll be happy to help!",
            'data': None,
        }

    # Car registration number → DB lookup (bypasses AI for instant, accurate data)
    if _is_car_number(message):
        return _build_car_lookup(message)

    # Everything else → Car Assistant AI via OpenRouter
    return _ask_claw(message)
