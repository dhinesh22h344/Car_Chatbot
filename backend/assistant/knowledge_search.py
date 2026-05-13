"""
Knowledge Base Search
─────────────────────
Searches car_knowledge.json for sections relevant to the user's question
and returns them as formatted context text to inject into the AI prompt.
"""

import json
import os
import re

_KB = None


def _load():
    global _KB
    if _KB is None:
        path = os.path.join(os.path.dirname(__file__), 'car_knowledge.json')
        with open(path, encoding='utf-8') as f:
            _KB = json.load(f)
    return _KB


def _normalise(text: str) -> str:
    return text.lower().strip()


def _score(text: str, keywords: list) -> int:
    """Count how many keywords from the list appear in the text."""
    return sum(1 for kw in keywords if kw in text)


def search(question: str, max_sections: int = 3) -> str:
    """
    Search the knowledge base for sections matching the question.
    Returns a formatted string to inject into the AI system prompt.
    Returns empty string if nothing relevant found.
    """
    kb = _load()
    text = _normalise(question)
    hits = []   # list of (score, label, content_str)

    # ── 1. Search Cars ────────────────────────────────────────────────────────
    for key, car in kb.get('cars', {}).items():
        keywords = [k.lower() for k in car.get('keywords', [])]
        # Also match brand and model name directly
        auto_kw = [car['brand'].lower(), car['model'].lower(),
                   (car['brand'] + ' ' + car['model']).lower()]
        all_kw = keywords + auto_kw
        score = _score(text, all_kw)
        if score > 0:
            content = (
                f"Brand: {car['brand']} | Model: {car['model']} | Type: {car['type']}\n"
                f"Price: {car['price_range']}\n"
                f"Engine: {car['engine']}\n"
                f"Mileage: {car['mileage']} | Fuel: {car['fuel']}\n"
                f"Transmission: {car['transmission']}\n"
                f"Seating: {car['seating']} | Boot: {car.get('boot', 'N/A')}\n"
                f"Safety Rating: {car['safety_rating']} | Airbags: {car['airbags']}\n"
                f"Safety Features: {car['safety_features']}\n"
                f"Key Features: {car['key_features']}\n"
                f"Pros: {car['pros']}\n"
                f"Cons: {car['cons']}\n"
                f"Rivals: {car['rivals']}"
            )
            hits.append((score, f"CAR — {car['brand']} {car['model']}", content))

    # ── 2. Search Comparisons ─────────────────────────────────────────────────
    for key, comp in kb.get('comparisons', {}).items():
        keywords = [k.lower() for k in comp.get('keywords', [])]
        # Also try matching both car names from the key
        parts = key.split('_vs_')
        auto_kw = [p.replace('_', ' ') for p in parts]
        all_kw = keywords + auto_kw
        score = _score(text, all_kw)
        # Bonus: if both car names appear together in the question
        if len(parts) == 2 and all(p.replace('_', ' ') in text for p in parts):
            score += 3
        if score > 0:
            car_a, car_b = list(comp.keys())[1], list(comp.keys())[2]  # skip 'title','category','keywords'
            data = comp
            lines = [f"Comparison: {data['title']} ({data['category']})"]
            for side_key in [k for k in data if k not in ('title', 'category', 'keywords', 'verdict')]:
                side = data[side_key]
                lines.append(f"  {side_key.upper()} → Pros: {side.get('pros','')} | Cons: {side.get('cons','')}")
            lines.append(f"Verdict: {data['verdict']}")
            hits.append((score, f"COMPARISON — {data['title']}", '\n'.join(lines)))

    # ── 3. Search Parts ───────────────────────────────────────────────────────
    for key, part in kb.get('parts', {}).items():
        keywords = [k.lower() for k in part.get('keywords', [])]
        keywords.append(part['name'].lower())
        score = _score(text, keywords)
        if score > 0:
            lines = [f"Part: {part['name']}",
                     f"Function: {part['function']}"]
            if 'lifespan' in part:
                lines.append(f"Lifespan: {part['lifespan']}")
            if 'warning_signs' in part:
                lines.append(f"Warning Signs: {part['warning_signs']}")
            if 'maintenance' in part:
                lines.append(f"Maintenance: {part['maintenance']}")
            if 'replacement_cost' in part:
                lines.append(f"Replacement Cost: {part['replacement_cost']}")
            hits.append((score, f"PART — {part['name']}", '\n'.join(lines)))

    # ── 4. Search Technologies ────────────────────────────────────────────────
    for key, tech in kb.get('technologies', {}).items():
        keywords = [k.lower() for k in tech.get('keywords', [])]
        keywords.append(tech['name'].lower())
        score = _score(text, keywords)
        if score > 0:
            lines = [f"Technology: {tech['name']}",
                     f"Function: {tech['function']}"]
            for field in ('benefit', 'how_it_works', 'types', 'cars_with_adas_india',
                          'mandatory', 'drawback', 'warning', 'use', 'cars_with_cvt',
                          'cars_with_amt', 'cars_with_dct', 'cars_in_india', 'best_for'):
                if field in tech:
                    lines.append(f"{field.replace('_', ' ').title()}: {tech[field]}")
            hits.append((score, f"TECH — {tech['name']}", '\n'.join(lines)))

    # ── 5. Search Fuel Types ──────────────────────────────────────────────────
    for key, fuel in kb.get('fuel_types', {}).items():
        keywords = [k.lower() for k in fuel.get('keywords', [])]
        score = _score(text, keywords)
        if score > 0:
            content = (
                f"Fuel Type: {fuel['name']}\n"
                f"Pros: {fuel['pros']}\n"
                f"Cons: {fuel['cons']}\n"
                f"Best For: {fuel['best_for']}"
            )
            hits.append((score, f"FUEL — {fuel['name']}", content))

    # ── 6. Search Maintenance Guide ───────────────────────────────────────────
    maint_kw = kb.get('maintenance_guide', {}).get('keywords', [])
    if _score(text, [k.lower() for k in maint_kw]) > 0:
        mg = kb['maintenance_guide']
        lines = ["Car Maintenance Schedule:"]
        for interval, tasks in mg.items():
            if interval != 'keywords':
                lines.append(f"  {interval.replace('_', ' ').upper()}: {', '.join(tasks)}")
        hits.append((1, "MAINTENANCE SCHEDULE", '\n'.join(lines)))

    if not hits:
        return ''

    # Sort by score descending, take top N
    hits.sort(key=lambda x: x[0], reverse=True)
    top = hits[:max_sections]

    parts = []
    for score, label, content in top:
        parts.append(f"[{label}]\n{content}")

    return '\n\n'.join(parts)
