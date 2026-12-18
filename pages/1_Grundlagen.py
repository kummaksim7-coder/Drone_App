import streamlit as st

from core import knowledge, ui

ui.init_page("Grundlagen", "🧠")
ui.ensure_state()
ui.sidebar()

ui.hero("Modul 1 · Grundlagen", "Physik, Steuerkette und Bauformen – das Fundament vor dem ersten Bauteil.")

for title, body in knowledge.GRUNDLAGEN:
    with st.expander(title, expanded=False):
        st.markdown(body)

st.divider()
st.markdown("### Selbstcheck")
c1 = st.checkbox("Ich kann die vier Steuerachsen benennen.")
c2 = st.checkbox("Ich kann erklären, warum zwei Propeller-Drehrichtungen nötig sind.")
c3 = st.checkbox("Ich kenne die Bedeutung eines Schub-Gewichts-Verhältnisses.")
c4 = st.checkbox("Ich weiß, welche Bauform zu meinem Ziel passt.")

if all([c1, c2, c3, c4]):
    ui.callout("Alle Grundlagen sitzen. Weiter zu den Komponenten.", "ok")
    if st.button("Modul abschließen und weiter", type="primary"):
        ui.mark_done("pages/1_Grundlagen.py")
        st.switch_page("pages/2_Komponenten.py")
else:
    st.caption("Hake alles ab, um das Modul abzuschließen.")

ui.next_button("Modul 2 · Komponenten", "pages/2_Komponenten.py", "n1")
