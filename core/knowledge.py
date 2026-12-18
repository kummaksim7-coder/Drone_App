"""Lerninhalte. Struktur: Liste aus Abschnitten mit Titel und Markdown-Body."""
from __future__ import annotations

GRUNDLAGEN = [
    ("Was FPV überhaupt bedeutet", """
**FPV** heißt *First Person View*: Du siehst das Bild der Bordkamera live in einer Brille
und steuerst die Drohne aus der Ich-Perspektive. Das ist der Unterschied zu Sichtflug-
Drohnen, die du von außen beobachtest.

FPV ist **manuell**. Es gibt keine Lageregelung, kein GPS-Halten, kein "Gas loslassen und
sie schwebt". Die Drohne macht genau das, was du steuerst – auch wenn das falsch ist.
Deshalb ist die Lernkurve steil und deshalb ist der Bau eines eigenen Quads nur dann
sinnvoll, wenn du bereit bist, im Simulator zu üben.
"""),
    ("Die vier Steuerachsen", """
Jeder Multikopter steuert über Drehzahlunterschiede der Motoren:

| Achse | Bewegung | Umsetzung |
|---|---|---|
| Roll | Neigung nach links/rechts | Linke/rechte Motoren schneller |
| Pitch | Nase hoch/runter | Vordere/hintere Motoren schneller |
| Yaw | Drehung um die Hochachse | Diagonalpaare gegenläufig |
| Throttle | Steigen/Sinken | Alle vier gemeinsam |

Weil sich die Propeller einzeln drehen, braucht ein Quad **zwei Drehrichtungen**
(CW/CCW), damit sich die Gier-Momente nicht aufheben. Falsch montierte Props heben
sich gegenseitig auf – die Drohne kippt beim Gasgeben sofort um.
"""),
    ("Die Regelkette in Millisekunden", """
Ein Flight Controller ist ein Regelkreis:

1. Gyroskop misst die tatsächliche Drehrate (8000×/s)
2. Sollwert kommt vom Stick über die Funkstrecke
3. PID-Regler berechnet die Differenz
4. Regler gibt DShot-Befehle an die ESCs
5. ESCs regeln die Motordrehzahl nach

Die gesamte Kette liegt im Bereich von wenigen Millisekunden. Genau deshalb sind
Latenzen in der Videokette so kritisch: Was du siehst, ist bereits Vergangenheit.
Bei Analogvideo sind es 20–40 ms, bei Digital deutlich mehr. Bei 100 km/h legst du
in 40 ms fast 1,1 m zurück.
"""),
    ("Schub-Gewichts-Verhältnis", """
Das Verhältnis von Gesamtschub zu Abfluggewicht (TWR, thrust-to-weight ratio) entscheidet,
wie sich ein Quad anfühlt:

- **unter 1,5:1** – träge, kaum Reserve, grenzwertig
- **2:1 bis 4:1** – normale Freestyle-Reserve
- **über 8:1** – Race-Setup, sehr direkt, hoher Verbrauch

Ein 5-Zoll-Freestyle mit 650 g Abfluggewicht und 4×1300 g Schub liegt bei etwa 8:1.
Faustregel: Ein Quad sollte **mindestens das Doppelte** seines Gewichts an Schub bringen.
"""),
    ("Bauformen und ihre Einsatzgebiete", """
| Klasse | Propeller | Gewicht | Einsatz |
|---|---|---|---|
| Tinywhoop | 65 mm | 25–35 g | Indoor, Wohnung |
| Cinewhoop | 3,5" mit Ducten | 250–400 g | Aufnahmen nah an Menschen |
| Sub-250 | 3–4" | unter 250 g | Regellichtes Fliegen, Reisen |
| Freestyle 5" | 5" | 600–700 g | Kunstflug, Bando, Wald |
| Longrange 7" | 7" | 900 g+ | Kilometer-Distanz, Landschaft |

Der 5-Zoll-Freestyle ist der Standard, weil Teile verfügbar, günstig und gutmütig
auslegbar sind. Wer klein anfangen will, baut einen Sub-250-Quad oder einen Whoop.
"""),
    ("Warum Gewicht alles bestimmt", """
Gewicht ist die zentrale Größe im gesamten Build:

- Motoren müssen mehr Masse beschleunigen → mehr Strom → größerer ESC → größerer Akku
- Größerer Akku → mehr Gewicht → kleinere Flugzeit
- Mehr Gewicht → höhere Aufprallenergie → stabilerer Rahmen

Ein Gramm am Propellerblatt wiegt etwa so viel wie drei Gramm am Rahmen, weil es
rotatorisch beschleunigt wird. Deshalb sind Kabelwege, Schraubenlängen und
Schrumpfschlauch keine Kosmetik, sondern Flugleistung.
"""),
]

KOMPONENTEN = {
    "frame": ("Rahmen", """
Der Rahmen ist die mechanische Basis und bestimmt alles andere: Propellergröße,
Motorlochbild, Stackmaß, Platz für Akku und Elektronik.

**Worauf es ankommt**
- Carbonstärke der Arme: 5" Freestyle braucht 6 mm, Leichtbau 3 mm
- Motorlochbild: 16×16 bei 5", 12×12 bei 3–3,5", 19×19 bei 7"
- Stackmaß: 30,5×30,5 Standard, 20×20 für Leichtbau
- Aussparungen für Kamera (19 mm oder 20 mm), Antennenführung, Akkugurt

**Typische Fehler**
- Rahmen mit 5,1"-Freigabe kaufen und 5,1"-Props montieren, die an den Armen schleifen
- Zu dünne Arme für 2207-Motoren: Arme brechen bei jedem Einschlag
- Rahmen ohne Ersatzteile: Ein Armbruch macht den ganzen Quad unbrauchbar

Kaufe Rahmen, für die es **einzeln nachbestellbare Arme** gibt.
"""),
    "motor": ("Motoren", """
Ein BLDC-Motor wird durch die ESC-Kommutierung angetrieben. Die Bezeichnung
(z. B. 2207) beschreibt den Statordurchmesser (22 mm) und die Statorhöhe (7 mm).
Mehr Volumen heißt mehr Drehmoment und mehr Strom.

**kV** ist die Drehzahl pro Volt im Leerlauf. Hohe kV an kleiner Spannung, niedrige kV
an hoher Spannung. Falsche kV-Kombination ist der häufigste Build-Fehler:

- 5" an 6S: 1700–1900 kV
- 5" an 4S: 2300–2600 kV
- 3,5" an 4S: 3500–4000 kV
- 7" an 6S: 1200–1350 kV

**Achte auf**: Lochbild, Wellendurchmesser (M5 bei 5", M4 bei 3"), Kabellänge,
Kugellagerqualität und Ersatzteilverfügbarkeit. Motorschrauben dürfen nur 5–6 mm
ins Gehäuse ragen, sonst durchbohren sie die Wicklung.
"""),
    "esc": ("ESC / 4-in-1", """
Der ESC wandelt den Gleichstrom des Akkus in Drehstrom für die Motoren. Als 4-in-1
sitzt er unter dem Flight Controller und versorgt alle vier Motoren.

**Worauf es ankommt**
- Dauerstrom pro Motor mit mindestens 25 % Reserve über dem Motor-Maximalstrom
- Zellenzahl-Freigabe (6S-ESCs an 4S funktionieren, umgekehrt nicht)
- Firmware: BLHeli_32 oder Bluejay, DShot600-fähig
- Kondensator an den Akkupads (Low-ESR, 35 V, 470–1000 µF) gegen Spannungsspitzen

**Typische Fehler**
- ESC zu knapp dimensionieren: Bei Vollgas brennt er durch
- Kondensator weglassen: Spikes zerstören ESC und VTX
- Motorverdrahtung ohne Schrumpfschlauch an den Kabelenden
"""),
    "fc": ("Flight Controller", """
Der FC ist das Gehirn: Gyro, PID-Regler, UART-Verwaltung, BEC, OSD, Blackbox.

**Worauf es ankommt**
- Ausreichend UARTs: Receiver, VTX-Steuerung, GPS, ggf. HD-VTX
- BEC-Spannungen passend zu den Verbrauchern (5 V für RX, 9 V für Digital-VTX)
- Stackmaß identisch mit dem ESC
- Gyro mit guter Vibrationsfestigkeit, Betaflight-Target verfügbar

**Typische Fehler**
- Zu wenige UARTs planen und dann nicht wissen, wohin mit dem Receiver
- FC mit 5-V-BEC überlasten (VTX + RX + Kamera gleichzeitig)
- Board ohne Softmounting direkt auf vibrierenden Rahmen schrauben
"""),
    "prop": ("Propeller", """
Propeller erzeugen den Schub. Durchmesser und Steigung bestimmen Verbrauch und
Ansprechverhalten. 5×4,3×3 heißt: 5" Durchmesser, 4,3" Steigung, 3 Blätter.

- **Mehr Steigung** → schneller, mehr Strom, kürzere Flugzeit
- **Mehr Blätter** → ruhiger, weniger effizient
- **Mehr Durchmesser** → mehr Schub, mehr Trägheit, mehr Einschlagskraft

Props sind Verbrauchsmaterial. Plane von Anfang an ein, sie zu tauschen. Bei
Duct-Frames müssen die Props exakt zur Ductgröße passen, sonst schleifen sie.
"""),
    "battery": ("Akku", """
LiPo-Akkus liefern extrem hohe Ströme. Zellenzahl (S) bestimmt die Spannung
(3,7 V nominal, 4,2 V voll pro Zelle), die Kapazität die Flugzeit.

- **6S** an 5": Standard für Freestyle, mehr Leistung, weniger Strom pro Volt
- **4S** an 5": zahmer, ideal zum Einstieg
- **C-Rate**: 95C und mehr für FPV, sonst bricht die Spannung ein
- **Lagerung**: 3,8 V pro Zelle, kühl und nicht voll geladen

**Sicherheit**: Nie unbeaufsichtigt laden, nach Einschlag auf Beschädigung prüfen,
geblähte Packs entsorgen. Ein LiPo-Brand lässt sich nur mit Sand oder einem
Feuerlöscher der Klasse D kontrollieren.
"""),
    "vtx": ("Video-Sender", """
Der VTX überträgt das Kamerabild. Analog (5,8 GHz) ist latenzarm und günstig,
digital (DJI O3, Walksnail) liefert HD mit deutlich höherer Latenz.

**Analog**: 25–600 mW, Spannungsbereich beachten, immer mit Antenne betreiben.
**Digital**: Air Unit enthält VTX und Kamera, braucht 9-V-BEC oder VBAT und
einen freien UART.

**Typische Fehler**
- VTX ohne Antenne einschalten: Endstufe stirbt innerhalb von Sekunden
- Falsche Polarität an VBAT: sofortiger Totalschaden
- 200-mW-Nano-VTX an VBAT statt 5 V betreiben
"""),
    "cam": ("FPV-Kamera", """
Die Kamera bestimmt das Bild. Wichtig sind niedrige Latenz, gute Lichtempfindlichkeit
und ein Weitwinkelobjektiv (2,1 mm bei Analog). Analoge Kameras liefern CVBS und
passen nur an analoge VTX. Bei Digital-Systemen ist die Kamera Teil des Kits.

**Achte auf**: Spannungsbereich, Gewicht, Objektivbrennweite, mitgeliefertes Kabel.
Für Nachtflüge gibt es echte Nachtsichtkameras – normale Analogkameras rauschen früh.
"""),
    "rx": ("Receiver", """
Der Receiver empfängt die Steuerbefehle. ELRS (ExpressLRS) ist der offene Standard
mit sehr niedriger Latenz und hoher Reichweite. Crossfire ist die kommerzielle
Alternative.

Receiver müssen zum Sendemodul passen – **Band und Protokoll** müssen identisch sein.
Antenne nie ohne Gegenstück betreiben, Kabel nicht knicken. Antennen so montieren,
dass sie im Flug nicht vom Carbon abgeschattet werden.
"""),
    "radio": ("Fernsteuerung", """
Die Funke (Sender) enthält das Sendemodul. Für FPV sind ELRS- und Crossfire-Module
üblich, weil sie Latenz und Reichweite liefern, die WLAN-Funken nicht erreichen.

**Wichtig**: Gute Gimbals, Hall-Sensoren, freie Schalterzuordnung, EdgeTX als
Betriebssystem. Übe zuerst im Simulator mit genau dieser Funke.
"""),
    "goggles": ("Brille", """
Die Brille zeigt das Bild. Analog-Brillen sind günstig und latenzarm, digitale Systeme
liefern HD und Aufnahmen, kosten aber deutlich mehr und haben mehr Latenz.

Brille und VTX müssen **im gleichen Ökosystem** liegen. Analogbrille plus Digital-VTX
geht nur mit Adapter. Achte auf Dioptrienausgleich, Passform und Ersatzakku.
"""),
    "antenna": ("Antennen", """
Antennen sind Teil des Sendewegs und müssen zum Frequenzband und Steckertyp passen:
5,8 GHz für Video, 2,4 GHz oder 915 MHz für Steuerung. SMA und RP-SMA sind
mechanisch unterschiedlich – falsch angeschraubt drehst du den Pin ab.

RHCP-Antennen (zirkular polarisiert) sind Standard bei Video. Nie ohne Antenne
senden, Pigtails nicht auf Zug belasten.
"""),
    "charger": ("Ladegerät", """
Ein ordentliches Ladegerät lädt jeden Kanal einzeln, zeigt Innenwiderstand und
Zellenspannungen an und kann Lagerungsspannung einstellen.

**Wichtig**: Balancer-Anschluss immer mitstecken, Ladestrom auf 1C begrenzen,
DC-Netzteil passend dimensionieren. Ein 4-Kanal-Gerät braucht ein kräftiges Netzteil.
"""),
}

LOETEN = [
    ("Werkzeugliste", """
Ohne diese Ausrüstung wird der Build nichts:

- Lötstation mit Temperaturregelung, 60/40 oder bleifreies Lot
- Dünnes Silikonkabel (AWG 18 für Pigtail, AWG 26 für Signal)
- Dritte Hand oder Helfer mit Krokodilklemmen
- Seitenschneider, Präzisionszange, Kabelabisolierer
- Multimeter für Durchgang und Spannung
- **Rauchstopper** (Smoke Stopper) für den Ersttest
- Schraubensortiment M2/M3, Schraubensicherung, Schrumpfschlauch
- Elektronikreiniger, Zahnbürste, Pinzette

Ein Rauchstopper kostet 15 Euro und rettet bei einem Kurzschluss Board, VTX und
manchmal die Wohnung.
"""),
    ("Löttechnik", """
**Richtig:** Lötkolben auf 350–380 °C, Spitze verzinnt, Pad und Kabel getrennt
vorverzinnen, dann zusammenführen, Lot fließen lassen, Hitze wegnehmen.
Eine gute Lötstelle ist glänzend, glatt und konisch.

**Falsch:** Kaltes Löten auf kaltem Pad, zu lange Hitze (Pads lösen sich), zu viel
Lot (Kurzschluss zum Nachbarpad), kein Flussmittel.

Silikonkabel immer 3–4 mm abisolieren, verdrillen, verzinnen. Motorphasen mit
Schrumpfschlauch sichern. Nach jeder Lötstelle mit der Lupe prüfen: kein
Lotspritzer zu Nachbarpads.
"""),
    ("Reihenfolge und Prüfungen", """
1. Rahmen entgraten, Gewinde prüfen
2. Stack montieren, alle Abstandshalter festziehen
3. Motoren montieren, Schraubenlänge prüfen (max. 5–6 mm im Gehäuse)
4. Motorphasen kürzen und anlöten
5. Pigtail an ESC, Kondensator an die Akkupads
6. **Durchgangsprüfung**: Plus gegen Minus am Pigtail darf keinen Kurzschluss zeigen
7. Rauchstopper dazwischen, Akku stecken, Spannung prüfen
8. VTX, Kamera, Receiver löten
9. Betaflight konfigurieren, Motordrehrichtung prüfen
10. Props montieren, wiegen, Erstflug

Zwischen Schritt 7 und 8: erst nach erfolgreichem Rauchstopper-Test weitermachen.
"""),
    ("Schraubensicherung und Vibration", """
Alle Metall-auf-Metall-Verbindungen brauchen mittelfeste Schraubensicherung. Motoren
werden über Kreuz und in zwei Stufen angezogen, damit sie plan aufliegen.

Der FC gehört auf Gummi-Softmounts, sonst landen Motorvibrationen direkt im Gyro und
die Regelung schwingt auf. Kabelbinder an beweglichen Teilen mit etwas Spiel
verlegen, nicht stramm ziehen.
"""),
]

SOFTWARE = [
    ("Betaflight-Konfiguration", """
Nach dem Zusammenbau:

1. Firmware flashen (Target passend zum Board, Vollchip-Erase)
2. Ports: UART für Receiver auf Serial RX, VTX-Steuerung auf passenden UART
3. Konfiguration: Receiver-Protokoll (CRSF/ELRS), Motorprotokoll DShot600
4. Modi: Arm-Schalter, Flugmodi, Beeper, Turtle Mode
5. OSD einrichten: Spannung, Timer, Warnungen
6. Failsafe: Stage 2 auf Drop, Drop-Zeit 0,4 s
7. Motordrehrichtung und Gyro-Ausrichtung prüfen
8. PID-Tuning erst nach dem Erstflug, Blackbox aktivieren

Ohne korrektes Failsafe fliegt die Drohne bei Funkabbruch weiter.
"""),
    ("Erstflug-Ablauf", """
1. Props ab, im Betaflight Motortest jede Motorrichtung prüfen
2. Props montieren, Akku auf Lagerspannung, Gewicht notieren
3. Freie Fläche, 20 m Abstand zu Personen
4. Arm, kurz auf 30 % Gas: hört sich der Quad sauber an?
5. Ruhiger Schwebeflug auf 1 m, OSD-Werte beobachten
6. Landen, Temperatur von Motoren und ESC prüfen (handwarm ist okay, heiß nicht)
7. Erst nach zwei unauffälligen Akkus mit Kunstflug beginnen

**Abbruchkriterien**: unruhiger Lauf, Wegdrift ohne Trimmung, heiße Komponenten,
OSD-Warnung zu Spannung oder RSSI.
"""),
    ("Fehlersuche", """
| Symptom | Ursache | Lösung |
|---|---|---|
| Kippt beim Gasgeben sofort | Prop-Richtung falsch | Props und Motorrichtung prüfen |
| Zuckt und oszilliert | Zu hohe PIDs, Vibration | PIDs senken, Softmount prüfen |
| Motoren werden extrem heiß | Falsche kV/Prop-Kombination, Timing | Setup prüfen, Timing anpassen |
| Video bricht ab bei Gas | Spannungseinbruch, Kondensator fehlt | Kondensator ergänzen, BEC nutzen |
| Kein Bind | Falsches Protokoll, RX nicht gebunden | Bind-Prozess, UART und Protokoll prüfen |
"""),
]

RECHT = [
    ("EU-Regelwerk in Kurzform", """
Seit 2021 gilt die EU-Durchführungsverordnung 2019/947. Drohnen werden in Klassen
(C0–C4) und Betriebskategorien (A1, A2, A3) eingeteilt.

- **Unter 250 g**: Betrieb in A1 ohne Kenntnisnachweis, aber Registrierung als
  Betreiber ab 250 g (und bei Kamera-Drohnen teils auch darunter)
- **Über 250 g bis 4 kg**: A2 oder A3, Kenntnisnachweis A1/A3 verpflichtet
- **Über 4 kg**: A2 mit Zusatzprüfung oder spezielle Kategorien

Ein 5-Zoll-Freestyle mit 650 g liegt klar über 250 g. Ohne Kenntnisnachweis und
Registrierungsnummer an der Drohne ist der Flug formal nicht zulässig.
"""),
    ("FPV-spezifische Regeln", """
FPV-Flüge mit Brille gelten als Flüge auf Sicht, wenn ein **Luftraumbeobachter**
neben dir steht und den Luftraum beobachtet. Ohne Beobachter ist nur der
Follow-me-Modus zulässig – also nicht der klassische Freestyle-Flug.

Weitere Grenzen: 120 m über Grund, Sichtweite, kein Flug über Menschenmengen,
keine Flughäfen ohne Freigabe, kein Flug über Militäranlagen, Krankenhäusern und
Naturschutzgebieten ohne Prüfung. Lokale Regeln können strenger sein.
"""),
    ("Versicherung und Registrierung", """
Für Drohnen ab 250 g ist eine **Haftpflichtversicherung** Pflicht – viele private
Hausratversicherungen decken Drohnen nur eingeschränkt oder gar nicht. Eine
Drohnen-Haftpflicht ist günstig und deckt Personenschäden.

Registrierung als Betreiber erfolgt beim Luftfahrt-Bundesamt, du bekommst eine
eBetriebsnummer, die an der Drohne angebracht werden muss. Die Nummer gilt
EU-weit.

*Alle Angaben sind eine Orientierung, keine Rechtsberatung. Prüfe vor dem ersten
Flug die aktuellen Regeln deines Landes und deiner Gemeinde.*
"""),
]
