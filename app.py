import streamlit as st

from core import ui

ui.init_page("Start")
ui.ensure_state()
ui.sidebar()

ui.hero(
    "FPV Build Academy",
    "Ein vollständiger Lernpfad vom Bauteilverständnis bis zum flugfähigen, "
    "kompatibilitätsgeprüften Eigenbau.",
)

left, right = st.columns([1.6, 1])

with left:
    st.markdown("### Was dich hier erwartet")
    st.markdown(
        "Acht Module bauen aufeinander auf. Jedes Modul schließt mit einer "
        "Handlungsempfehlung ab, die direkt in den Build-Wizard einfließt."
    )
    st.markdown(
        "- **Grundlagen** – Physik, Regelkette, Bauformen, Gewicht\n"
        "- **Komponenten** – jede Baugruppe mit Auswahlkriterien und Fehlerbildern\n"
        "- **Kompatibilität** – Regeln, warum welches Teil zu welchem passt\n"
        "- **Löten & Werkzeug** – Werkstattaufbau, Löttechnik, Prüfschritte\n"
        "- **Build-Modell** – Teile wählen, validieren, Zeichnung, Stückliste\n"
        "- **Software & Erstflug** – Betaflight, Failsafe, Einfliegen\n"
        "- **Recht & Versicherung** – EU-Rahmen, Registrierung, FPV-Regeln\n"
        "- **Prüfung** – 20 Fragen mit Auswertung und Erklärungen\n"
    )
    ui.callout(
        "Der Build-Wizard rechnet Schub-Gewichts-Verhältnis, Gewicht, Kosten und "
        "Kompatibilitätsfehler live mit. Die Explosionszeichnung aktualisiert sich "
        "mit jeder Auswahl.",
        "info",
    )

with right:
    st.markdown("### Roadmap")
    progress = len(st.session_state["progress"]) / len(ui.MODULES)
    st.progress(min(progress, 1.0), text=f"{int(progress * 100)} % abgeschlossen")
    st.markdown("")
    for path, label, desc in ui.MODULES[1:]:
        state = "abgeschlossen" if path in st.session_state["progress"] else "offen"
        st.markdown(f"**{label}**  \n{desc}  \n`{state}`")
        st.markdown("")

st.divider()
st.markdown("### Voraussetzungen")
col1, col2, col3 = st.columns(3)
with col1:
    ui.card("Zeit", "Rechne mit 10–20 Stunden Bauzeit plus Simulator-Übung.")
with col2:
    ui.card("Budget", "Ein 5\"-Freestyle liegt je nach Ausstattung bei 600–1100 EUR inklusive Funke und Brille.")
with col3:
    ui.card("Vorkenntnisse", "Grundlötkenntnisse helfen. Der Kurs erklärt sie trotzdem von Grund auf.")

st.divider()
st.markdown("### Direkt einsteigen")
if st.button("Modul 1 starten", type="primary"):
    st.switch_page("pages/1_Grundlagen.py")
