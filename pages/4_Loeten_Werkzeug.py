import streamlit as st

from core import knowledge, ui

ui.init_page("Löten & Werkzeug", "🛠️")
ui.ensure_state()
ui.sidebar()

ui.hero("Modul 4 · Löten & Werkzeug", "Werkstatt, Löttechnik und die Prüfschritte, die Schäden verhindern.")

for title, body in knowledge.LOETEN:
    with st.expander(title, expanded=(title == "Werkzeugliste")):
        st.markdown(body)

st.divider()
st.markdown("### Prüf-Checkliste vor dem ersten Stromstoß")
checks = [
    "Alle Lötstellen mit Lupe geprüft, keine Spritzer zu Nachbarpads",
    "Durchgangsprüfung Plus gegen Minus am Pigtail: kein Kurzschluss",
    "Kondensator korrekt gepolt an den Akkupads",
    "Motorphasen mit Schrumpfschlauch isoliert",
    "Rauchstopper liegt bereit",
    "Motorschrauben ragen maximal 6 mm ins Gehäuse",
    "Antenne am VTX montiert, bevor Strom fließt",
]
done = [st.checkbox(c) for c in checks]

if all(done):
    ui.callout("Checkliste vollständig. Der Ersttest kann kommen.", "ok")

if st.button("Modul abschließen und weiter", type="primary"):
    ui.mark_done("pages/4_Loeten_Werkzeug.py")
    st.switch_page("pages/5_Build_Modell.py")

ui.next_button("Modul 5 · Build-Modell", "pages/5_Build_Modell.py", "n4")
