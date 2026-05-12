"""
Car Assistant Chatbot Engine
────────────────────────────
Detects the user's intent from their message, queries the database,
and builds a natural, conversational response.

Intents handled:
  car_lookup         — user typed a car registration number
  name_lookup        — user says their name and asks for their car details
  issue_diagnosis    — user describes a car problem
  warning_light      — user asks about a dashboard warning light
  maintenance_help   — user asks about maintenance / service
  mileage_help       — user asks how to improve mileage (subset of maintenance)
  insurance_help     — user asks about insurance / pollution certificate
  greeting           — hi / hello / hey
  fallback           — nothing matched
"""

import re
from .models import Car, CarIssue, MaintenanceTip, WarningLight


# ── Helpers ───────────────────────────────────────────────────────────────────

def _normalise(text: str) -> str:
    """Lowercase + strip for consistent matching."""
    return text.lower().strip()


def _is_car_number(text: str) -> bool:
    """
    Indian vehicle registration patterns:
      Old: TN-09-AB-1234
      New: MH02CG1234
    """
    pattern = r'^[a-z]{2}[-\s]?\d{2}[-\s]?[a-z]{1,3}[-\s]?\d{1,4}$'
    return bool(re.match(pattern, _normalise(text.strip())))


def _extract_name(text: str) -> str | None:
    """
    Pull a person's name from phrases like:
      'I am karthi'  /  'my name is karthi'  /  'this is priya'  /  'am karthik'
    Returns the extracted name or None.
    """
    patterns = [
        r"i[' ]?am\s+([a-z]+)",
        r"my name is\s+([a-z]+)",
        r"this is\s+([a-z]+)",
        r"myself\s+([a-z]+)",
        r"\bam\s+([a-z]+)",
        r"i'?m\s+([a-z]+)",
        r"^([a-z]+)\s+here",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            name = m.group(1)
            # skip common non-name words
            if name not in ('a', 'the', 'ok', 'not', 'so', 'just', 'going', 'trying'):
                return name
    return None


def _keyword_match(text: str, keyword_list: list) -> bool:
    """Return True if any keyword from the list appears in the text."""
    return any(kw in text for kw in keyword_list)


def _format_list(items: list) -> str:
    """Turn a list into a numbered string."""
    return '\n'.join(f'{i+1}. {item.strip()}' for i, item in enumerate(items) if item.strip())


def _split(text: str) -> list:
    return [line.strip() for line in text.split('\n') if line.strip()]


# ── Intent Detector ───────────────────────────────────────────────────────────

def detect_intent(message: str) -> str:
    text = _normalise(message)

    # Greeting check first
    greetings = ['hi', 'hello', 'hey', 'good morning', 'good evening', 'good afternoon', 'namaste']
    if any(text == g or text.startswith(g + ' ') for g in greetings):
        return 'greeting'

    # Car number pattern takes priority
    if _is_car_number(message):
        return 'car_lookup'

    # Warning lights
    warning_keywords = [
        'check engine', 'engine light', 'oil light', 'oil pressure',
        'battery light', 'temperature light', 'warning light', 'dashboard light',
        'abs light', 'airbag light', 'tyre pressure light', 'tpms',
        'service light', 'what does', 'light mean', 'light blink',
    ]
    if _keyword_match(text, warning_keywords):
        return 'warning_light'

    # Mileage (more specific — check before maintenance)
    mileage_keywords = [
        'mileage', 'fuel efficiency', 'fuel economy', 'petrol saving',
        'diesel saving', 'km per litre', 'kmpl', 'improve mileage',
        'bad mileage', 'low mileage', 'consuming more fuel',
    ]
    if _keyword_match(text, mileage_keywords):
        return 'mileage_help'

    # Maintenance / service
    maintenance_keywords = [
        'oil change', 'service', 'maintenance', 'tyre', 'tire', 'battery',
        'coolant', 'brake fluid', 'air filter', 'spark plug', 'timing belt',
        'wheel alignment', 'balancing', 'how often', 'when to change',
        'servicing', 'tune up', 'lubrication',
    ]
    if _keyword_match(text, maintenance_keywords):
        return 'maintenance_help'

    # Insurance / documents
    insurance_keywords = [
        'insurance', 'policy', 'premium', 'pollution', 'puc', 'rc book',
        'registration', 'renewal', 'claim', 'third party', 'comprehensive',
        'expiry', 'expired',
    ]
    if _keyword_match(text, insurance_keywords):
        return 'insurance_help'

    # Issue / problem diagnosis — broad bucket, checked last
    issue_keywords = [
        'not start', "won't start", 'wont start', 'not starting',
        'overheat', 'overheating', 'smoke', 'noise', 'vibrat',
        'brake', 'gear', 'clutch', 'steering', 'ac ', 'air condition',
        'leak', 'smell', 'stall', 'jerk', 'rough', 'misfire',
        'engine', 'problem', 'issue', 'trouble', 'repair', 'fix',
        'dead battery', 'flat tyre', 'puncture', 'accident',
    ]
    if _keyword_match(text, issue_keywords):
        return 'issue_diagnosis'

    # Name-based lookup — user introduces themselves and asks about their car
    car_request_words = ['my car', 'car number', 'car details', 'vehicle', 'my vehicle',
                         'tell me', 'show me', 'what is my', 'my registration']
    if _extract_name(text) and (
        _keyword_match(text, car_request_words) or
        any(w in text for w in ['car', 'number', 'vehicle', 'registration', 'details'])
    ):
        return 'name_lookup'

    # Even without explicit car words, if user just says their name — try name lookup
    if _extract_name(text):
        return 'name_lookup'

    return 'fallback'


# ── Response Builders ─────────────────────────────────────────────────────────

def _build_name_lookup(message: str) -> dict:
    """Search cars by owner name extracted from the message."""
    from .serializers import CarSerializer

    text = _normalise(message)
    name = _extract_name(text)

    if not name:
        return _build_fallback()

    # Search owner_name case-insensitively (partial match)
    cars = Car.objects.filter(owner_name__icontains=name)

    if not cars.exists():
        return {
            'intent': 'name_lookup',
            'reply': (
                f"Hi! I searched for **{name.title()}** in our records but couldn't find "
                f"a registered vehicle under that name.\n\n"
                f"Please try looking up your car directly using your **registration number** "
                f"(e.g. *TN09AB1234*)."
            ),
            'data': None,
        }

    if cars.count() == 1:
        car = cars.first()
        from .serializers import CarSerializer
        history = car.service_history.first()
        next_service = f'\n🔧 **Next service due:** {history.next_service_due}' if history and history.next_service_due else ''

        reply = (
            f"👋 Hello, **{car.owner_name}**! Here are your vehicle details:\n\n"
            f"**Registration:** {car.car_number}\n"
            f"**Vehicle:** {car.brand} {car.model_name}\n"
            f"**Fuel:** {car.get_fuel_type_display()}\n"
            f"**Registration Year:** {car.registration_year}\n"
            f"**Insurance Expiry:** {car.insurance_expiry or 'Not on record'}\n"
            f"**Pollution (PUC) Expiry:** {car.pollution_expiry or 'Not on record'}"
            f"{next_service}"
        )
        return {
            'intent': 'name_lookup',
            'reply': reply,
            'data': CarSerializer(car).data,
        }

    # Multiple cars found under that name
    car_list = '\n'.join(
        f"{i+1}. **{c.car_number}** — {c.brand} {c.model_name}"
        for i, c in enumerate(cars[:5])
    )
    return {
        'intent': 'name_lookup',
        'reply': (
            f"👋 Hello, **{name.title()}**! I found **{cars.count()} vehicle(s)** "
            f"registered under your name:\n\n{car_list}\n\n"
            f"Type the specific car number to get full details."
        ),
        'data': CarSerializer(cars, many=True).data,
    }


def _build_car_lookup(message: str) -> dict:
    number = message.strip().upper().replace(' ', '').replace('-', '')
    try:
        # Try with normalised number (no spaces/dashes)
        car = Car.objects.get(car_number__iexact=message.strip())
    except Car.DoesNotExist:
        # Try loose match
        car = Car.objects.filter(car_number__icontains=number[:6]).first()

    if not car:
        return {
            'intent': 'car_lookup',
            'reply': (
                f"I couldn't find a vehicle registered as **{message.strip().upper()}** "
                "in our database.\n\n"
                "Please check the number or ask your RTO for official records. "
                "If you want to add your vehicle, contact an admin."
            ),
            'data': None,
        }

    from .serializers import CarSerializer
    history = car.service_history.first()
    next_service = f'\n🔧 **Next service due:** {history.next_service_due}' if history and history.next_service_due else ''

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


def _build_issue_diagnosis(message: str) -> dict:
    text = _normalise(message)
    issues = CarIssue.objects.all()

    matched = []
    for issue in issues:
        if _keyword_match(text, issue.keyword_list()):
            matched.append(issue)

    if not matched:
        # Try partial word match as fallback
        words = [w for w in text.split() if len(w) > 3]
        for issue in issues:
            name_lower = issue.issue_name.lower()
            if any(w in name_lower for w in words):
                matched.append(issue)

    if not matched:
        return {
            'intent': 'issue_diagnosis',
            'reply': (
                "I understand you're having car trouble. Could you describe the problem "
                "in a bit more detail? For example:\n\n"
                "• *'My car won't start'*\n"
                "• *'Engine is overheating'*\n"
                "• *'There's a grinding noise when I brake'*\n"
                "• *'My car is shaking / vibrating'*"
            ),
            'data': [],
        }

    from .serializers import CarIssueSerializer
    issue = matched[0]  # best match

    causes = _format_list(_split(issue.possible_causes))
    solutions = _format_list(_split(issue.solutions))

    reply = (
        f"🔍 **Diagnosis: {issue.issue_name}**\n\n"
        f"**Possible Causes:**\n{causes}\n\n"
        f"**Recommended Solutions:**\n{solutions}\n\n"
        f"⚠️ If the problem persists, please visit a certified mechanic immediately."
    )
    return {
        'intent': 'issue_diagnosis',
        'reply': reply,
        'data': CarIssueSerializer(matched[:3], many=True).data,
    }


def _build_warning_light(message: str) -> dict:
    text = _normalise(message)
    lights = WarningLight.objects.all()

    matched = None
    for light in lights:
        if _keyword_match(text, light.keyword_list()):
            matched = light
            break

    if not matched:
        all_lights = WarningLight.objects.all()
        light_names = ', '.join(l.light_name for l in all_lights)
        return {
            'intent': 'warning_light',
            'reply': (
                "I can help explain dashboard warning lights! Tell me which light "
                "is on, for example:\n\n"
                "• *'Check engine light'*\n"
                "• *'Battery warning light'*\n"
                "• *'Oil pressure light'*\n"
                "• *'ABS warning light'*\n\n"
                f"I currently know about: **{light_names}**."
            ),
            'data': None,
        }

    from .serializers import WarningLightSerializer
    severity_emoji = {'low': '🟡', 'medium': '🟠', 'high': '🔴'}.get(matched.severity, '⚪')

    reply = (
        f"💡 **{matched.light_name}**\n\n"
        f"**What it means:** {matched.meaning}\n\n"
        f"**Severity:** {severity_emoji} {matched.get_severity_display()}\n\n"
        f"**What to do:** {matched.recommended_action}"
    )
    return {
        'intent': 'warning_light',
        'reply': reply,
        'data': WarningLightSerializer(matched).data,
    }


def _build_maintenance(message: str) -> dict:
    text = _normalise(message)
    tips = MaintenanceTip.objects.all()

    matched = None
    for tip in tips:
        if _keyword_match(text, tip.keyword_list()):
            matched = tip
            break

    if not matched:
        topics = ', '.join(t.topic for t in tips)
        return {
            'intent': 'maintenance_help',
            'reply': (
                "I can help with car maintenance! Ask me about:\n\n"
                "• *'When to change engine oil?'*\n"
                "• *'How to check tyre pressure?'*\n"
                "• *'Battery maintenance tips'*\n"
                "• *'How often to service my car?'*\n\n"
                f"Topics I know: **{topics}**."
            ),
            'data': None,
        }

    from .serializers import MaintenanceTipSerializer
    reply = f"🔧 **{matched.topic}**\n\n{matched.answer}"
    return {
        'intent': 'maintenance_help',
        'reply': reply,
        'data': MaintenanceTipSerializer(matched).data,
    }


def _build_mileage(message: str) -> dict:
    text = _normalise(message)
    tip = MaintenanceTip.objects.filter(keywords__icontains='mileage').first()

    if tip:
        from .serializers import MaintenanceTipSerializer
        return {
            'intent': 'mileage_help',
            'reply': f"⛽ **Mileage Improvement Tips**\n\n{tip.answer}",
            'data': MaintenanceTipSerializer(tip).data,
        }

    return {
        'intent': 'mileage_help',
        'reply': (
            "⛽ **Tips to Improve Your Car's Mileage:**\n\n"
            "1. Keep tyre pressure at recommended levels\n"
            "2. Avoid sudden acceleration and hard braking\n"
            "3. Service your car on time (air filter, spark plugs)\n"
            "4. Use the correct engine oil grade\n"
            "5. Drive at a steady 60–80 km/h on highways\n"
            "6. Avoid idling for long periods\n"
            "7. Remove unnecessary weight from the boot\n"
            "8. Turn off AC at low speeds when possible"
        ),
        'data': None,
    }


def _build_insurance(message: str) -> dict:
    return {
        'intent': 'insurance_help',
        'reply': (
            "📋 **Car Insurance & Documents Guide**\n\n"
            "**Types of Insurance:**\n"
            "1. **Third-Party** — Mandatory by law. Covers damage to others.\n"
            "2. **Comprehensive** — Covers your car + third party.\n"
            "3. **Zero Depreciation** — Full claim without depreciation cut.\n\n"
            "**PUC (Pollution Under Control):**\n"
            "• Required every 6 months (or 1 year for new cars)\n"
            "• Fine: up to ₹10,000 if expired\n"
            "• Available at any authorised PUC centre\n\n"
            "**Renewal Tips:**\n"
            "• Renew insurance before expiry to avoid inspection\n"
            "• Compare quotes online before renewing\n"
            "• No-Claim Bonus (NCB) gives up to 50% discount\n\n"
            "💡 *To check your vehicle's insurance or PUC status, "
            "just type your car number (e.g. TN09AB1234).*"
        ),
        'data': None,
    }


def _build_greeting() -> dict:
    return {
        'intent': 'greeting',
        'reply': (
            "👋 **Hello! I'm your Car Assistant.**\n\n"
            "I can help you with:\n"
            "🔍 **Car Lookup** — Type your car number (e.g. *TN09AB1234*)\n"
            "🔧 **Issue Diagnosis** — Describe your car problem\n"
            "💡 **Warning Lights** — Ask what a dashboard light means\n"
            "🛠️ **Maintenance Tips** — Oil, tyres, battery, and more\n"
            "⛽ **Mileage Tips** — How to save fuel\n"
            "📋 **Insurance Help** — Insurance, PUC, documents\n\n"
            "What can I help you with today?"
        ),
        'data': None,
    }


def _build_fallback() -> dict:
    return {
        'intent': 'fallback',
        'reply': (
            "I'm not sure I understood that. Here's what I can help with:\n\n"
            "• Type your **car number** to look it up (e.g. *TN09AB1234*)\n"
            "• Describe a **car problem** (*'engine overheating'*)\n"
            "• Ask about a **warning light** (*'what is check engine light?'*)\n"
            "• Ask for **maintenance tips** (*'when to change oil?'*)\n"
            "• Ask for **mileage tips** (*'how to improve mileage?'*)\n"
            "• Ask about **insurance or PUC**"
        ),
        'data': None,
    }


# ── Main Entry Point ──────────────────────────────────────────────────────────

def process_message(message: str) -> dict:
    """
    Called by the chat API view.
    Returns a dict: { intent, reply, data }
    """
    if not message or not message.strip():
        return _build_fallback()

    intent = detect_intent(message)

    handlers = {
        'greeting': lambda m: _build_greeting(),
        'car_lookup': _build_car_lookup,
        'name_lookup': _build_name_lookup,
        'issue_diagnosis': _build_issue_diagnosis,
        'warning_light': _build_warning_light,
        'maintenance_help': _build_maintenance,
        'mileage_help': _build_mileage,
        'insurance_help': _build_insurance,
        'fallback': lambda m: _build_fallback(),
    }

    handler = handlers.get(intent, lambda m: _build_fallback())
    return handler(message)
