import streamlit as st

from core import ui

ui.init_page("Kompatibilität", "🔗")
ui.ensure_state()
ui.sidebar()

ui.hero("Modul 3 · Kompatibilität", "Die Regeln, die entscheiden, ob ein Build fliegt oder abbrennt.")

st.markdown("""
Kompatibilität ist keine Geschmacksfrage. Jede Baugruppe hat harte Grenzen, die aus
Physik und Mechanik folgen. Die wichtigsten Regelgruppen:
""")

RULES = [
    ("Mechanik", [
        "Propellerdurchmesser ≤ Rahmenfreigabe",
        "Motorlochbild = Rahmenlochbild",
        "Stackmaß von FC und ESC identisch",
        "Motorgröße passt zur Armstärke",
    ]),
    ("Elektrik", [
        "ESC-Dauerstrom ≥ Motor-Maximalstrom × 1,25",
        "Zellenzahl des Akkus ≤ ESC-Freigabe",
        "VTX-Spannungsbereich im Bereich der verfügbaren BECs",
        "Steckverbinder von Akku und ESC identisch",
    ]),
    ("Signal und Video", [
        "Kamera- und VTX-Technik identisch (analog/digital)",
        "Brille im gleichen Ökosystem wie der VTX",
        "Antennenband = Sendeband, Stecker = Buchse",
        "Receiver-Protokoll = Sendemodul-Protokoll",
        "Ausreichend freie UARTs am FC",
    ]),
]

cols = st.columns(3)
for col, (group, items) in zip(cols, RULES):
    with col:
        st.markdown(f"#### {group}")
        for it in items:
            st.markdown(f"- {it}")

st.divider()
st.markdown("### Drei klassische Fehlkäufe")

with st.expander("5,1\"-Props auf einem 5\"-Rahmen mit 5,0\"-Freigabe"):
    st.markdown(
        "Der Prop schleift am Arm. Die Drohne fliegt, aber der Prop frisst sich ins "
        "Carbon, bis er bricht. Immer die Freigabe des Rahmens prüfen."
    )

with st.expander("2600-kV-Motor an 6S mit 5\"-Prop"):
    st.markdown(
        "Drehzahl und Strom steigen stark, der ESC geht in die Strombegrenzung oder "
        "brennt, die Motoren werden heiß. 2600 kV gehört an 4S."
    )

with st.expander("Analogkamera an einem DJI-O3-System"):
    st.markdown(
        "Das O3-Kit bringt seine eigene Kamera mit. Eine zusätzliche Analogkamera "
        "braucht dann einen analogen VTX – oder du verzichtest auf sie."
    )

ui.callout(
    "Der Build-Wizard in Modul 5 prüft alle diese Regeln automatisch und zeigt "
    "Fehler mit Korrekturvorschlag an.",
    "info",
)

if st.button("Modul abschließen und weiter", type="primary"):
    ui.mark_done("pages/3_Kompatibilitaet.py")
    st.switch_page("pages/4_Loeten_Werkzeug.py")

ui.next_button("Modul 4 · Löten & Werkzeug", "pages/4_Loeten_Werkzeug.py", "n3")
