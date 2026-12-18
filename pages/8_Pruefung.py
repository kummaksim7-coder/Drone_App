import streamlit as st

from core import quiz, ui

ui.init_page("Prüfung", "🎓")
ui.ensure_state()
ui.sidebar()

ui.hero("Modul 8 · Prüfung", "20 Fragen aus allen Modulen. Ab 17 richtigen Antworten gilt der Kurs als bestanden.")

answers: dict = st.session_state["quiz_answers"]

with st.form("quiz_form"):
    for i, q in enumerate(quiz.QUESTIONS, 1):
        st.markdown(f"**{i}. {q['q']}**")
        answers[str(i)] = st.radio(
            "Antwort",
            options=list(range(len(q["o"]))),
            format_func=lambda k, q=q: q["o"][k],
            key=f"q{i}",
            label_visibility="collapsed",
            index=answers.get(str(i)),
        )
        st.markdown("")
    submitted = st.form_submit_button("Auswerten", type="primary")

if submitted:
    correct = 0
    st.divider()
    st.markdown("### Auswertung")
    for i, q in enumerate(quiz.QUESTIONS, 1):
        given = answers.get(str(i))
        if given == q["a"]:
            correct += 1
            st.markdown(f":green[✓ {i}. {q['o'][q['a']]}]")
        else:
            st.markdown(
                f":red[✗ {i}. Richtig: {q['o'][q['a']]}]  \n"
                f"Deine Antwort: {q['o'][given] if given is not None else '—'}  \n"
                f"*{q['e']}*"
            )

    percent = correct / len(quiz.QUESTIONS)
    st.divider()
    st.metric("Ergebnis", f"{correct} von {len(quiz.QUESTIONS)}", f"{percent * 100:.0f} %")
    if percent >= 0.85:
        ui.callout("Bestanden. Du hast die Grundlagen für einen eigenen Build.", "ok")
        ui.mark_done("pages/8_Pruefung.py")
    elif percent >= 0.6:
        ui.callout("Knapp nicht bestanden. Arbeite Modul 3 und 6 noch einmal durch.", "warn")
    else:
        ui.callout("Noch nicht bestanden. Geh die Module 1 bis 4 erneut durch.", "err")
