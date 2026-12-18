"""Chat-Assistent: Venice-API mit lokalem Fallback über das Kursmaterial."""
from __future__ import annotations

import re

import requests
import streamlit as st

from core import compat, knowledge, parts

API_URL = "https://api.venice.ai/api/v1/chat/completions"
DEFAULT_MODEL = "venice-uncensored"
MAX_HISTORY = 8
TIMEOUT = 60

SYSTEM = (
    "Du bist Ausbilder für den Bau von FPV-Drohnen und antwortest auf Deutsch. "
    "Du bekommst Auszüge aus einem Kursmaterial und den aktuellen Bauteil-Build "
    "des Nutzers. Antworte knapp, konkret und technisch korrekt. Nenne Zahlen, "
    "Grenzwerte und Fehlerbilder. Wenn eine Information nicht im Material steht, "
    "sag das offen. Verweise am Ende auf das passende Kursmodul, wenn es eines gibt."
)

STOPWORDS = {
    "und", "oder", "der", "die", "das", "ein", "eine", "einen", "einem", "ist",
    "sind", "war", "wie", "was", "welche", "welcher", "welches", "für", "mit",
    "bei", "von", "den", "dem", "des", "auf", "aus", "auch", "kann", "muss",
    "soll", "ich", "man", "sich", "nicht", "mehr", "zum", "zur", "als", "wenn",
    "dann", "aber", "noch", "nur", "hat", "haben", "wird", "werden", "gibt",
}


def _tokens(text: str) -> list[str]:
    raw = re.findall(r"[a-zäöüß0-9]+", text.lower())
    return [t for t in raw if len(t) > 2 and t not in STOPWORDS]


@st.cache_data(show_spinner=False)
def _index() -> list[tuple[str, str, frozenset[str]]]:
    items: list[tuple[str, str]] = []
    for title, body in knowledge.GRUNDLAGEN:
        items.append((f"Grundlagen · {title}", body))
    for cat, (_label, body) in knowledge.KOMPONENTEN.items():
        items.append((f"Komponenten · {parts.REGISTRY[cat][0]}", body))
    for title, body in knowledge.LOETEN:
        items.append((f"Löten · {title}", body))
    for title, body in knowledge.SOFTWARE:
        items.append((f"Software · {title}", body))
    for title, body in knowledge.RECHT:
        items.append((f"Recht · {title}", body))
    for cat, (label, table) in parts.REGISTRY.items():
        for _key, item in table.items():
            body = " ".join(
                str(v) for v in item.values() if isinstance(v, (str, int, float))
            )
            items.append((f"Datenbank · {label}", body))
    return [(t, b, frozenset(_tokens(t + " " + b))) for t, b in items]


def search(question: str, limit: int = 4) -> list[tuple[str, str]]:
    toks = frozenset(_tokens(question))
    if not toks:
        return []
    scored: list[tuple[int, str, str]] = []
    for title, body, haystack in _index():
        hits = len(toks & haystack)
        if hits:
            scored.append((hits, title, body))
    scored.sort(key=lambda row: row[0], reverse=True)
    return [(t, b) for _s, t, b in scored[:limit]]


def local_answer(question: str) -> str:
    hits = search(question)
    if not hits:
        return (
            "Dazu finde ich im Kursmaterial nichts. Formuliere die Frage mit einem "
            "Fachbegriff, etwa Motor, kV, ESC, VTX, Löten, Failsafe oder Registrierung."
        )
    blocks = [f"**{title}**\n\n{body.strip()[:700]}" for title, body in hits]
    return "Aus dem Kursmaterial:\n\n" + "\n\n---\n\n".join(blocks)


def build_context(build: dict) -> str:
    if not build:
        return "Der Nutzer hat noch keinen Build zusammengestellt."
    lines = ["Aktueller Build des Nutzers:"]
    for cat in parts.ORDER:
        item = parts.get(cat, build.get(cat))
        if item:
            lines.append(f"- {parts.REGISTRY[cat][0]}: {item['name']}")
    result = compat.evaluate(build)
    lines.append(
        f"- Gewicht {result['weight']:.0f} g, TWR {result['twr']:.2f}:1, "
        f"Score {result['score']}/100"
    )
    for issue in result["issues"]:
        if issue["sev"] == "error":
            lines.append(f"- FEHLER: {issue['msg']}")
    return "\n".join(lines)


def _api_key() -> str | None:
    try:
        key = st.secrets.get("VENICE_API_KEY")
    except Exception:
        return None
    return key or None


def _model() -> str:
    try:
        return st.secrets.get("VENICE_MODEL") or DEFAULT_MODEL
    except Exception:
        return DEFAULT_MODEL


def ask(question: str, history: list[dict], build: dict) -> tuple[str, bool]:
    """Liefert (Antwort, ob sie von der API stammt)."""
    key = _api_key()
    if not key:
        return local_answer(question), False

    snippets = search(question)
    material = "\n\n---\n\n".join(f"{t}\n{b.strip()[:900]}" for t, b in snippets)
    system = SYSTEM
    if material:
        system += "\n\nKursmaterial:\n" + material
    system += "\n\n" + build_context(build)

    messages = [{"role": "system", "content": system}]
    messages += history[-MAX_HISTORY:]
    messages.append({"role": "user", "content": question})

    try:
        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
            },
            json={
                "model": _model(),
                "messages": messages,
                "temperature": 0.4,
                "max_tokens": 900,
            },
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip(), True
    except requests.HTTPError as exc:
        code = exc.response.status_code if exc.response is not None else "?"
        return f"Die API antwortete mit Status {code}. Lokale Antwort:\n\n{local_answer(question)}", False
    except Exception as exc:
        return f"Verbindung fehlgeschlagen ({exc}). Lokale Antwort:\n\n{local_answer(question)}", False
