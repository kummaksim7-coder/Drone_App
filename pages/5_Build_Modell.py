import io

import pandas as pd
import streamlit as st

from core import compat, diagram, parts, ui

ui.init_page("Build-Modell", "🛸", layout="wide")
ui.ensure_state()
ui.sidebar()

ui.hero(
    "Modul 5 · Build-Modell",
    "Baue deinen Quad Bauteil für Bauteil zusammen. Jede Auswahl wird sofort "
    "mechanisch, elektrisch und funktechnisch geprüft.",
)

build: dict = st.session_state["build"]

col_pick, col_view = st.columns([1.15, 1])

with col_pick:
    st.markdown("### Bauteilauswahl")

    def picker(cat: str, required: bool = True) -> None:
        label, table = parts.REGISTRY[cat]
        options = ["—"] + list(table.keys())
        current = build.get(cat)
        index = options.index(current) if current in options else 0
        suffix = "" if required else " (optional)"
        choice = st.selectbox(
            f"{label}{suffix}",
            options=options,
            index=index,
            format_func=lambda k: "— bitte wählen —" if k == "—" else table[k]["name"],
            key=f"sel_{cat}",
        )
        if choice == "—":
            build.pop(cat, None)
        else:
            build[cat] = choice
        item = parts.get(cat, choice if choice != "—" else None)
        if item:
            extra = []
            if item.get("price") is not None:
                extra.append(f"{item['price']:.0f} EUR")
            if item.get("weight"):
                extra.append(f"{item['weight']:.1f} g")
            note = item.get("notes", "")
            st.caption(" · ".join(extra) + (" · " + note if note else ""))

    picker("frame")
    picker("motor")
    picker("esc")
    picker("fc")
    picker("prop")
    picker("battery")
    picker("vtx")
    picker("cam")
    picker("rx")
    picker("radio")
    picker("goggles")
    picker("antenna")
    picker("charger", required=False)

    if st.button("Build zurücksetzen"):
        st.session_state["build"] = {}
        st.rerun()

with col_view:
    st.markdown("### Explosionszeichnung")
    st.markdown(diagram.build_svg(build), unsafe_allow_html=True)

    result = compat.evaluate(build)
    st.markdown("### Live-Auswertung")

    label, kind = compat.verdict(result["score"])
    score_badge = ui.badge(f"Score {result['score']}/100", kind)
    verdict_badge = ui.badge(label, kind)
    err_badge = ui.badge(f"{result['errors']} Fehler", "err" if result["errors"] else "ok")
    warn_badge = ui.badge(f"{result['warns']} Hinweise", "warn" if result["warns"] else "ok")
    st.markdown(
        f"{score_badge} {verdict_badge} {err_badge} {warn_badge}",
        unsafe_allow_html=True,
    )
    st.progress(result["score"] / 100)

    m1, m2, m3 = st.columns(3)
    m1.metric("Gewicht", f"{result['weight']:.0f} g")
    m2.metric("Schub", f"{result['thrust']:.0f} g")
    m3.metric("TWR", f"{result['twr']:.2f}:1")

    if result["issues"]:
        for issue in result["issues"]:
            if issue["sev"] == "error":
                ui.callout(f"**Fehler:** {issue['msg']} {issue['fix']}", "err")
            elif issue["sev"] == "warn":
                ui.callout(f"**Hinweis:** {issue['msg']} {issue['fix']}", "warn")
            else:
                st.caption(f"Info: {issue['msg']}")
    elif result["complete"]:
        ui.callout("Keine Regelverstöße. Der Build ist so flugfähig.", "ok")

st.divider()

tab_bom, tab_steps, tab_order = st.tabs(
    ["Stückliste", "Bauanleitung", "Reihenfolge-Training"]
)

with tab_bom:
    if not build:
        st.caption("Noch keine Bauteile gewählt.")
    else:
        rows = []
        for cat in parts.ORDER:
            item = parts.get(cat, build.get(cat))
            if not item:
                continue
            qty = 4 if cat == "motor" else 1
            rows.append({
                "Kategorie": parts.REGISTRY[cat][0],
                "Bauteil": item["name"],
                "Menge": qty,
                "Einzelpreis": item.get("price", 0.0),
                "Summe": item.get("price", 0.0) * qty,
                "Gewicht (g)": item.get("weight", 0.0) * qty,
            })
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.markdown(
            f"**Summe Bauteile: {result['cost']:.2f} EUR** · "
            f"**Abfluggewicht ca. {result['weight']:.0f} g**"
        )
        buffer = io.StringIO()
        df.to_csv(buffer, index=False, sep=";")
        st.download_button(
            "Stückliste als CSV herunterladen",
            buffer.getvalue(),
            file_name="fpv_stueckliste.csv",
            mime="text/csv",
        )

with tab_steps:
    steps = []
    if build.get("frame"):
        steps.append("Rahmen entgraten, Gewinde prüfen, Arme montieren.")
    if build.get("fc") and build.get("esc"):
        steps.append("Stack mit Abstandshaltern montieren, FC auf Softmounts setzen.")
    if build.get("motor"):
        steps.append("Motoren montieren, Schraubenlänge auf maximal 6 mm prüfen.")
    if build.get("esc") and build.get("motor"):
        steps.append("Motorphasen kürzen, verzinnen, anlöten, Schrumpfschlauch darüber.")
    if build.get("battery") and build.get("esc"):
        connector = parts.BATTERIES[build["battery"]]["connector"]
        steps.append(
            f"Pigtail mit {connector} anlöten, Kondensator an die Akkupads setzen."
        )
    if build.get("vtx"):
        steps.append(
            "VTX montieren, Antenne anschließen, Spannungsversorgung nach Datenblatt."
        )
    if build.get("cam"):
        steps.append("Kamera montieren und mit dem Videosignal verbinden.")
    if build.get("rx"):
        steps.append(
            "Receiver an 5 V und den vorgesehenen UART löten, Antenne montieren."
        )
    steps.append("Durchgangsprüfung, Rauchstopper-Test, Spannung kontrollieren.")
    steps.append("Betaflight flashen, Ports, Modi, Failsafe und OSD konfigurieren.")
    steps.append("Props montieren, Gewicht wiegen, Erstflug auf freier Fläche.")

    st.markdown("Diese Reihenfolge ergibt sich aus deiner Auswahl:")
    for i, step in enumerate(steps, 1):
        st.markdown(f"**{i}.** {step}")

with tab_order:
    st.markdown("Bringe die zehn Bauschritte in die richtige Reihenfolge.")
    correct = [
        "Rahmen entgraten und vorbereiten",
        "Stack montieren",
        "Motoren montieren",
        "Motorphasen anlöten",
        "Pigtail und Kondensator anlöten",
        "Durchgangsprüfung und Rauchstopper-Test",
        "VTX und Kamera montieren und löten",
        "Receiver löten und Antenne montieren",
        "Betaflight konfigurieren",
        "Props montieren und Erstflug",
    ]
    answer = []
    for i in range(10):
        answer.append(
            st.selectbox(
                f"Schritt {i + 1}",
                options=correct,
                index=None,
                key=f"order_{i}",
                placeholder="Schritt wählen",
            )
        )
    if st.button("Reihenfolge prüfen"):
        hits = sum(1 for a, b in zip(answer, correct) if a == b)
        st.markdown(f"**{hits} von 10 Positionen korrekt.**")
        for i, (a, b) in enumerate(zip(answer, correct), 1):
            if a == b:
                st.markdown(f":green[✓ {i}. {b}]")
            else:
                st.markdown(f":red[✗ {i}. {a or '—'} → richtig: {b}]")

st.divider()
if st.button("Modul abschließen und weiter", type="primary"):
    ui.mark_done("pages/5_Build_Modell.py")
    st.switch_page("pages/6_Software_Erstflug.py")

ui.next_button("Modul 6 · Software & Erstflug", "pages/6_Software_Erstflug.py", "n5")
