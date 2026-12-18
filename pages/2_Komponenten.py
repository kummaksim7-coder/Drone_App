import streamlit as st

from core import knowledge, parts, ui

ui.init_page("Komponenten", "🔧")
ui.ensure_state()
ui.sidebar()

ui.hero("Modul 2 · Komponenten", "Jede Baugruppe einzeln: Aufgabe, Auswahlkriterien, Fehlerbilder, Preisrahmen.")

ui.callout(
    "Reihenfolge beim echten Bauen: Rahmen zuerst, dann Motoren, dann Stack, dann "
    "Video und Funk. Alles andere ergibt sich aus diesen Entscheidungen.",
    "info",
)

cat = st.selectbox(
    "Baugruppe wählen",
    options=list(knowledge.KOMPONENTEN.keys()),
    format_func=lambda c: knowledge.KOMPONENTEN[c][0],
)

title, body = knowledge.KOMPONENTEN[cat]
st.markdown(f"## {title}")
st.markdown(body)

st.divider()
st.markdown(f"### Beispiele aus der Datenbank ({len(parts.REGISTRY[cat][1])} Einträge)")
rows = []
for key, item in parts.REGISTRY[cat][1].items():
    rows.append({
        "Bauteil": item["name"],
        "Preis (EUR)": item.get("price", 0.0),
        "Gewicht (g)": item.get("weight", 0.0),
        "Hinweis": item.get("notes", ""),
    })
st.dataframe(rows, use_container_width=True, hide_index=True)

if st.button("Modul abschließen und weiter", type="primary"):
    ui.mark_done("pages/2_Komponenten.py")
    st.switch_page("pages/3_Kompatibilitaet.py")

ui.next_button("Modul 3 · Kompatibilität", "pages/3_Kompatibilitaet.py", "n2")
