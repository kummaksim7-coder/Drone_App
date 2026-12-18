"""Gemeinsame UI-Helfer, Styling, Chat-Widget und State-Verwaltung."""
from __future__ import annotations

import streamlit as st

from core import chat

CSS = """
<style>
.stApp { background: #0B0F14; }
h1, h2, h3, h4 { color: #EAF6FF; letter-spacing: -0.02em; }
p, li, label, span { color: #C8DCEA; }
.hero {
    border: 1px solid #16323F; border-radius: 18px; padding: 22px 24px;
    background: linear-gradient(135deg, #0E1A22 0%, #101E28 60%, #0B141A 100%);
    margin-bottom: 18px;
}
.hero h1 { margin: 0 0 6px 0; font-size: 1.9rem; }
.hero p { margin: 0; color: #8FB3C6; }
.card {
    border: 1px solid #1B2C38; border-radius: 14px; padding: 14px 16px;
    background: #101821; margin-bottom: 10px;
}
.card b { color: #EAF6FF; }
.badge {
    display: inline-block; padding: 2px 9px; border-radius: 999px;
    font-size: 0.72rem; font-weight: 600; letter-spacing: 0.04em;
}
.b-ok   { background: #0F3D2E; color: #6EF3B6; }
.b-warn { background: #3D320F; color: #F3D96E; }
.b-err  { background: #3D1414; color: #FF8A8A; }
.b-info { background: #0F2A3D; color: #6EC9F3; }
.callout {
    border-left: 3px solid #00E5FF; background: #0E1A22;
    padding: 10px 14px; border-radius: 0 10px 10px 0; margin: 10px 0;
}
.callout.warn { border-left-color: #F3D96E; }
.callout.err  { border-left-color: #FF6B6B; }
.callout.ok   { border-left-color: #6EF3B6; }

.block-container { padding-bottom: 100px; }

.st-key-chat_button {
    position: fixed; right: 18px; bottom: 18px; z-index: 2147483000;
    width: 176px;
}
.st-key-chat_panel {
    position: fixed; right: 18px; bottom: 18px; z-index: 2147483000;
    width: 366px; max-width: calc(100vw - 36px);
    background: #0F1A22; border: 1px solid #1E3546; border-radius: 16px;
    padding: 12px 14px 14px;
    box-shadow: 0 14px 48px rgba(0, 0, 0, 0.6);
}
.st-key-chat_panel .stButton button {
    min-height: 32px; padding: 0 10px; line-height: 1;
}
.st-key-chat_panel [data-testid="stForm"] { border: none; padding: 0; }
</style>
"""


def init_page(title: str, icon: str = "🛸", layout: str = "wide") -> None:
    st.set_page_config(
        page_title=f"{title} · FPV Build Academy",
        page_icon=icon,
        layout=layout,
        initial_sidebar_state="expanded",
    )
    st.markdown(CSS, unsafe_allow_html=True)
    chat_widget()


MODULES = [
    ("app.py", "Start", "Überblick & Roadmap"),
    ("pages/1_Grundlagen.py", "1 · Grundlagen", "Physik, Architektur, Bauformen"),
    ("pages/2_Komponenten.py", "2 · Komponenten", "Jedes Bauteil im Detail"),
    ("pages/3_Kompatibilitaet.py", "3 · Kompatibilität", "Was passt zu was – und warum"),
    ("pages/4_Loeten_Werkzeug.py", "4 · Löten & Werkzeug", "Werkstatt, Löttechnik, Prüfung"),
    ("pages/5_Build_Modell.py", "5 · Build-Modell", "Drohne selbst zusammenbauen"),
    ("pages/6_Software_Erstflug.py", "6 · Software & Erstflug", "Betaflight, Failsafe, Einfliegen"),
    ("pages/7_Recht_Versicherung.py", "7 · Recht & Versicherung", "EU-Regeln, Registrierung"),
    ("pages/8_Pruefung.py", "8 · Prüfung", "Wissenscheck mit Auswertung"),
]


def ensure_state() -> None:
    st.session_state.setdefault("build", {})
    st.session_state.setdefault("progress", set())
    st.session_state.setdefault("quiz_answers", {})


def mark_done(key: str) -> None:
    st.session_state["progress"].add(key)


def sidebar() -> None:
    with st.sidebar:
        st.markdown("### FPV Build Academy")
        st.caption("Vom ersten Bauteil bis zum Jungfernflug")
        done = len(st.session_state.get("progress", set()))
        st.progress(
            min(done / len(MODULES), 1.0),
            text=f"{done} von {len(MODULES)} Modulen abgeschlossen",
        )
        st.divider()
        for path, label, _desc in MODULES:
            try:
                st.page_link(path, label=label)
            except Exception:
                st.caption(label)
        st.divider()
        st.caption(
            "Alle Preise sind Richtwerte in EUR (2026) und schwanken je nach "
            "Shop und Verfügbarkeit."
        )


def hero(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


def callout(text: str, kind: str = "info") -> None:
    st.markdown(f'<div class="callout {kind}">{text}</div>', unsafe_allow_html=True)


def card(title: str, body: str) -> None:
    st.markdown(
        f'<div class="card"><b>{title}</b><br>{body}</div>', unsafe_allow_html=True
    )


def badge(text: str, kind: str = "info") -> str:
    return f'<span class="badge b-{kind}">{text}</span>'


def next_button(label: str, path: str, key: str) -> None:
    st.divider()
    if st.button(f"→ {label}", key=key, type="primary"):
        mark_done(path)
        st.switch_page(path)


def _send(question: str) -> None:
    messages = st.session_state["chat_msgs"]
    messages.append({"role": "user", "content": question})
    with st.spinner("Denke nach …"):
        answer, _live = chat.ask(
            question,
            messages[:-1],
            st.session_state.get("build", {}),
        )
    messages.append({"role": "assistant", "content": answer})


def chat_widget() -> None:
    st.session_state.setdefault("chat_open", False)
    st.session_state.setdefault("chat_msgs", [])

    if not st.session_state["chat_open"]:
        with st.container(key="chat_button"):
            if st.button("Frage stellen", key="chat_open_btn", use_container_width=True):
                st.session_state["chat_open"] = True
                st.rerun()
        return

    with st.container(key="chat_panel"):
        head_left, head_right = st.columns([4, 1])
        head_left.markdown("**FPV-Assistent**")
        if head_right.button("×", key="chat_close_btn", use_container_width=True):
            st.session_state["chat_open"] = False
            st.rerun()

        if chat._api_key():
            st.caption(f"Venice-API · {chat._model()}")
        else:
            st.caption("Offline-Modus · Stichwortsuche im Kursmaterial")

        with st.container(height=290, key="chat_scroll"):
            if not st.session_state["chat_msgs"]:
                st.caption(
                    "Frag zu Bauteilen, kV-Wahl, Kompatibilität, Löten, "
                    "Failsafe oder Registrierung."
                )
            for message in st.session_state["chat_msgs"]:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

        with st.form("chat_form", clear_on_submit=True):
            question = st.text_input(
                "Frage",
                placeholder="z. B. Welche kV passen an 6S mit 5-Zoll-Props?",
                label_visibility="collapsed",
            )
            if st.form_submit_button("Senden", use_container_width=True):
                if question.strip():
                    _send(question.strip())
                    st.rerun()

        if st.session_state["chat_msgs"]:
            if st.button("Verlauf löschen", key="chat_clear_btn", use_container_width=True):
                st.session_state["chat_msgs"] = []
                st.rerun()
