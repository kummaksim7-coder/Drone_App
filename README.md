# FPV Build Academy

Interaktive Streamlit-Lernanwendung zum Bau einer FPV-Drohne: Grundlagen, Komponenten,
Kompatibilitätsregeln, Löttechnik, ein vollständiges Build-Modell mit Live-Validierung
und Explosionszeichnung sowie eine abschließende Prüfung.

## Funktionsumfang

- Acht aufeinander aufbauende Module mit Fortschrittsanzeige
- Bauteil-Datenbank mit über 60 Komponenten, Preisen und Gewichten
- Regel-Engine mit 20+ Kompatibilitätsprüfungen (Mechanik, Elektrik, Signalwege)
- Live-Berechnung von Abfluggewicht, Gesamtschub, Schub-Gewichts-Verhältnis und Kosten
- Automatisch generierte Explosionszeichnung als SVG
- Stückliste als CSV-Export
- Reihenfolge-Training für die Montage
- 20-Fragen-Prüfung mit Auswertung und Erklärungen

## Lokal starten

```bash
git clone https://github.com/<dein-user>/fpv-build-academy.git
cd fpv-build-academy
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Die App läuft danach unter `http://localhost:8501`.

## Auf GitHub veröffentlichen

```bash
git init
git add .
git commit -m "Initial commit: FPV Build Academy"
git branch -M main
git remote add origin https://github.com/<dein-user>/fpv-build-academy.git
git push -u origin main
```

## Deployment auf Streamlit Community Cloud

1. Repository auf GitHub pushen
2. https://share.streamlit.io öffnen, mit GitHub anmelden
3. "New app" wählen, Repository und `app.py` als Einstiegspunkt angeben
4. Deployen

Es werden keine Secrets benötigt.

## Projektstruktur

| Pfad | Zweck |
|---|---|
| `app.py` | Startseite und Navigation |
| `pages/` | Die acht Module |
| `core/parts.py` | Bauteil-Datenbank |
| `core/compat.py` | Regel-Engine und Kennzahlen |
| `core/diagram.py` | SVG-Explosionszeichnung |
| `core/knowledge.py` | Lerninhalte |
| `core/quiz.py` | Prüfungsfragen |
| `core/ui.py` | Styling und State |

## Erweitern

Neue Bauteile: Eintrag in der passenden Tabelle in `core/parts.py` ergänzen.
Neue Regeln: Prüfung in `evaluate()` in `core/compat.py` hinzufügen.
Neue Inhalte: Abschnitt in `core/knowledge.py` anlegen.

## Hinweise

Preise, Gewichte und Schubwerte sind Richtwerte. Die Rechtsangaben sind eine
Orientierung nach EU-Recht und ersetzen keine Rechtsberatung.
