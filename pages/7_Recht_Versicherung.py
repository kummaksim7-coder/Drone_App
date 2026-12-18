import streamlit as st

from core import knowledge, ui

ui.init_page("Recht & Versicherung", "⚖️")
ui.ensure_state()
ui.sidebar()

ui.hero("Modul 7 · Recht & Versicherung", "Der formale Rahmen, bevor die Props montiert werden.")

for title, body in knowledge.RECHT:
    with st.expander(title, expanded=True):
        st.markdown(body)

st.divider()
st.markdown("### Pflichten-Check")
c1 = st.checkbox("Ich habe mich als Betreiber registriert und die eBetriebsnummer angebracht.")
c2 = st.checkbox("Ich habe eine Drohnen-Haftpflichtversicherung.")
c3 = st.checkbox("Ich habe den Kenntnisnachweis A1/A3 (nötig ab 250 g).")
c4 = st.checkbox("Ich kenne die lokalen Regeln meiner Gemeinde und Fluggebiete.")
c5 = st.checkbox("Ich fliege FPV nur mit Luftraumbeobachter oder im Follow-me-Modus.")

if all([c1, c2, c3, c4, c5]):
    ui.callout("Formal ist alles abgedeckt.", "ok")

ui.callout(
    "Diese Angaben sind eine Orientierung nach EU-Recht (Stand 2026), keine "
    "Rechtsberatung. Prüfe vor dem Erstflug die aktuellen Regeln deines Landes.",
    "info",
)

if st.button("Modul abschließen und weiter", type="primary"):
    ui.mark_done("pages/7_Recht_Versicherung.py")
    st.switch_page("pages/8_Pruefung.py")

ui.next_button("Modul 8 · Prüfung", "pages/8_Pruefung.py", "n7")
