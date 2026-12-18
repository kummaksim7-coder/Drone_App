import streamlit as st

from core import knowledge, ui

ui.init_page("Software & Erstflug", "💻")
ui.ensure_state()
ui.sidebar()

ui.hero("Modul 6 · Software & Erstflug", "Betaflight, Failsafe und der kontrollierte erste Akku.")

for title, body in knowledge.SOFTWARE:
    with st.expander(title, expanded=(title == "Erstflug-Ablauf")):
        st.markdown(body)

st.divider()
st.markdown("### Betaflight-Minimalkonfiguration als Abhakliste")
items = [
    "Firmware mit passendem Target geflasht, Vollchip-Erase",
    "Receiver-UART auf Serial RX gestellt",
    "Receiver-Protokoll korrekt gesetzt, Bind erfolgreich",
    "Motorprotokoll auf DShot600",
    "Arm-Schalter und Beeper auf Schalter gelegt",
    "Failsafe Stage 2 auf Drop, Verzögerung 0,4 s",
    "OSD mit Spannung, Timer und RSSI-Warnung eingerichtet",
    "Motordrehrichtung im Motortest geprüft",
    "Gyro-Ausrichtung kontrolliert",
    "Blackbox aktiviert",
]
for i in items:
    st.checkbox(i)

ui.callout(
    "Erstflug nur bei Wind unter 15 km/h, auf freier Fläche, mit geladenem "
    "Ersatzakku und Handschuhen.",
    "warn",
)

if st.button("Modul abschließen und weiter", type="primary"):
    ui.mark_done("pages/6_Software_Erstflug.py")
    st.switch_page("pages/7_Recht_Versicherung.py")

ui.next_button("Modul 7 · Recht & Versicherung", "pages/7_Recht_Versicherung.py", "n6")
