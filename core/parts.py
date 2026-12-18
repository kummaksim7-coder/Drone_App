"""Bauteil-Datenbank. Alle Werte sind realistische Richtwerte."""
from __future__ import annotations

FRAMES = {
    "apex5": dict(name="Apex 5\" Freestyle Frame", size=5.0, prop_max=5.1,
                  motor_pattern="16x16", stack="30.5x30.5", arm_mm=6.0,
                  weight=122, price=89.0, ducts=False,
                  notes="Robuster 5-Zoll-Rahmen für Freestyle, 6 mm Arme."),
    "aos55": dict(name="AOS 5.5 V2 Longrange", size=5.5, prop_max=5.5,
                  motor_pattern="16x16", stack="30.5x30.5", arm_mm=6.0,
                  weight=134, price=99.0, ducts=False,
                  notes="Längere Arme für 5.5\"-Props, effizienter."),
    "lr7": dict(name="LR7 Long Range 7\"", size=7.0, prop_max=7.1,
                motor_pattern="19x19", stack="30.5x30.5", arm_mm=6.0,
                weight=168, price=109.0, ducts=False,
                notes="7-Zoll-Rahmen für große Reichweite und schwere Akkus."),
    "toothpick3": dict(name="Toothpick 3\" Leichtrahmen", size=3.0, prop_max=3.05,
                       motor_pattern="12x12", stack="20x20", arm_mm=3.0,
                       weight=46, price=39.0, ducts=False,
                       notes="Sub-250-Gramm-Basis, sehr leicht, empfindlich."),
    "cine35": dict(name="Cinewhoop 3.5\" mit Ducten", size=3.5, prop_max=3.5,
                   motor_pattern="12x12", stack="25.5x25.5", arm_mm=4.0,
                   weight=86, price=59.0, ducts=True,
                   notes="Propellerkäfig für Aufnahmen in der Nähe von Menschen."),
    "whoop65": dict(name="Tinywhoop 65 mm", size=1.6, prop_max=1.7,
                    motor_pattern="0802-3L", stack="25.5x25.5", arm_mm=2.0,
                    weight=26, price=55.0, ducts=True,
                    notes="Indoor-Frame, integrierte Ducte, 1S."),
    "sub250_4": dict(name="Sub-250 4\" Leichtbau", size=4.0, prop_max=4.1,
                     motor_pattern="12x12", stack="20x20", arm_mm=3.0,
                     weight=64, price=69.0, ducts=False,
                     notes="Grenzfall zur 250-g-Klasse, braucht leichte Komponenten."),
}

MOTORS = {
    "2207_1750": dict(name="2207 1750 kV", stator="2207", kv=1750, cells=(4, 6),
                      pattern="16x16", weight=32.0, price=24.0, max_a=34.0,
                      shaft="M5", notes="Klassischer 5\"-6S-Freestyle-Motor."),
    "2207_1900": dict(name="2207 1900 kV", stator="2207", kv=1900, cells=(4, 6),
                      pattern="16x16", weight=32.0, price=24.0, max_a=38.0,
                      shaft="M5", notes="Mehr Drehzahl, mehr Strom, mehr Hitze."),
    "2306_1700": dict(name="2306 1700 kV", stator="2306", kv=1700, cells=(5, 6),
                      pattern="16x16", weight=31.0, price=23.0, max_a=33.0,
                      shaft="M5", notes="Etwas mehr Drehmoment bei 5\"."),
    "2004_2550": dict(name="2004 2550 kV", stator="2004", kv=2550, cells=(4, 4),
                      pattern="12x12", weight=18.0, price=19.0, max_a=20.0,
                      shaft="M4", notes="4\"-Sub-250-Antrieb."),
    "1507_3800": dict(name="1507 3800 kV", stator="1507", kv=3800, cells=(3, 4),
                      pattern="12x12", weight=13.0, price=18.0, max_a=16.0,
                      shaft="M4", notes="3,5\"-Cinewhoop-Antrieb."),
    "1404_4500": dict(name="1404 4500 kV", stator="1404", kv=4500, cells=(3, 4),
                      pattern="12x12", weight=9.5, price=16.0, max_a=14.0,
                      shaft="M4", notes="3\"-Leichtbau, sparsam."),
    "2806_1300": dict(name="2806.5 1300 kV", stator="2806", kv=1300, cells=(6, 6),
                      pattern="19x19", weight=42.0, price=31.0, max_a=42.0,
                      shaft="M5", notes="7\"-Longrange, großes Drehmoment."),
    "0802_22000": dict(name="0802 22000 kV", stator="0802", kv=22000, cells=(1, 1),
                       pattern="0802-3L", weight=2.4, price=13.0, max_a=6.0,
                       shaft="1.0 mm", notes="Whoop-Motor, 1S, nur mit Ducten sinnvoll."),
}

ESCS = {
    "4in1_45": dict(name="4-in-1 ESC 45 A 6S (30,5×30,5)", continuous_a=45, cells_max=6,
                    mount="30.5x30.5", bec="5V/3A", connector="XT60",
                    weight=13.0, price=58.0, fw="BLHeli_32",
                    notes="Solide Reserve für 2207-Motoren an 6S."),
    "4in1_55": dict(name="4-in-1 ESC 55 A 6S (30,5×30,5)", continuous_a=55, cells_max=6,
                    mount="30.5x30.5", bec="5V/3A", connector="XT60",
                    weight=15.0, price=69.0, fw="BLHeli_32",
                    notes="Für hohe kV und aggressive Props."),
    "4in1_60_8s": dict(name="4-in-1 ESC 60 A 8S (30,5×30,5)", continuous_a=60, cells_max=8,
                       mount="30.5x30.5", bec="5V/3A", connector="XT60",
                       weight=17.0, price=84.0, fw="BLHeli_32",
                       notes="8S-fähig, für 7\" und Longrange."),
    "4in1_35_4s": dict(name="4-in-1 ESC 35 A 4S (20×20)", continuous_a=35, cells_max=4,
                       mount="20x20", bec="5V/2A", connector="XT30",
                       weight=7.0, price=44.0, fw="BLHeli_S",
                       notes="Kompakt, nur bis 4S."),
    "aio_5a_1s": dict(name="AIO 5 A 1S (25,5×25,5)", continuous_a=5, cells_max=1,
                      mount="25.5x25.5", bec="5V/1A", connector="PH2.0",
                      weight=3.2, price=52.0, fw="BLHeli_S",
                      notes="Whoop-Board mit integriertem FC."),
    "4in1_25_20": dict(name="4-in-1 ESC 25 A 4S (20×20)", continuous_a=25, cells_max=4,
                       mount="20x20", bec="5V/2A", connector="XT30",
                       weight=6.0, price=38.0, fw="BLHeli_S",
                       notes="3\"-Leichtbau, günstig."),
}

FCS = {
    "f7_30": dict(name="F7 Flight Controller (30,5×30,5)", uarts=6, becs=("5V", "9V"),
                  mount="30.5x30.5", gyro="ICM-42688-P", weight=8.0, price=52.0,
                  target="STM32F7", notes="Viele UARTs für HD-VTX, GPS und RX."),
    "h7_30": dict(name="H7 Flight Controller (30,5×30,5)", uarts=7, becs=("5V", "9V", "12V"),
                  mount="30.5x30.5", gyro="ICM-42688-P", weight=9.0, price=79.0,
                  target="STM32H7", notes="Schnellste Regelrate, für anspruchsvolle Builds."),
    "f4_20": dict(name="F405 Flight Controller (20×20)", uarts=4, becs=("5V",),
                  mount="20x20", gyro="ICM-42688-P", weight=4.5, price=38.0,
                  target="STM32F405", notes="Kompakt, begrenzte UARTs – sorgfältig planen."),
    "aio_1s": dict(name="AIO F4 1S (25,5×25,5)", uarts=3, becs=("5V",),
                   mount="25.5x25.5", gyro="BMI270", weight=3.5, price=58.0,
                   target="STM32F411", notes="Whoop-AIO inkl. ESC."),
    "f7_20": dict(name="F7 Flight Controller (20×20, 9V-BEC)", uarts=5, becs=("5V", "9V"),
                  mount="20x20", gyro="ICM-42688-P", weight=5.0, price=61.0,
                  target="STM32F7", notes="9V-BEC für Digital-VTX an kleinen Frames."),
}

PROPS = {
    "5x43x3": dict(name="5×4.3×3 (Freestyle)", diameter=5.0, pitch=4.3, blades=3,
                   weight=4.2, price=3.5, shaft="M5", notes="Allround, gutes Drehmoment."),
    "5x48x3": dict(name="5×4.8×3 (Race)", diameter=5.0, pitch=4.8, blades=3,
                   weight=4.4, price=3.8, shaft="M5", notes="Schnell, hoher Stromverbrauch."),
    "51x46x3": dict(name="5.1×4.6×3", diameter=5.1, pitch=4.6, blades=3,
                    weight=4.6, price=4.0, shaft="M5", notes="Braucht 5.1\"-Freigabe am Rahmen."),
    "7x4x3": dict(name="7×4×3 (Longrange)", diameter=7.0, pitch=4.0, blades=3,
                  weight=8.5, price=5.5, shaft="M5", notes="Effizient, nur für 7\"-Rahmen."),
    "35x25x3": dict(name="3.5×2.5×3", diameter=3.5, pitch=2.5, blades=3,
                    weight=2.4, price=3.0, shaft="M4", notes="Cinewhoop-Standard."),
    "3x2x3": dict(name="3×2×3", diameter=3.0, pitch=2.0, blades=3,
                  weight=1.5, price=2.8, shaft="M4", notes="Leichtbau 3\"."),
    "4x25x3": dict(name="4×2.5×3", diameter=4.0, pitch=2.5, blades=3,
                   weight=2.9, price=3.2, shaft="M4", notes="Sub-250 4\"."),
    "16x15x3": dict(name="1.6×1.5×3 (65 mm)", diameter=1.6, pitch=1.5, blades=3,
                    weight=0.35, price=2.2, shaft="1.0 mm", notes="Nur mit Ducten."),
}

BATTERIES = {
    "6s_1300": dict(name="6S 1300 mAh 120C XT60", cells=6, capacity=1300, c=120,
                    connector="XT60", weight=205, price=42.0,
                    notes="5\"-Freestyle-Standard, kurze Flugzeit, viel Leistung."),
    "6s_1100": dict(name="6S 1100 mAh 100C XT60", cells=6, capacity=1100, c=100,
                    connector="XT60", weight=178, price=38.0,
                    notes="Leichter, für kurze aggressive Flüge."),
    "6s_2200": dict(name="6S 2200 mAh 80C XT60", cells=6, capacity=2200, c=80,
                    connector="XT60", weight=318, price=54.0,
                    notes="Longrange, lange Flugzeit, schwer."),
    "4s_1500": dict(name="4S 1500 mAh 100C XT60", cells=4, capacity=1500, c=100,
                    connector="XT60", weight=178, price=29.0,
                    notes="Einsteiger-5\", deutlich zahmer als 6S."),
    "4s_850": dict(name="4S 850 mAh 95C XT30", cells=4, capacity=850, c=95,
                   connector="XT30", weight=104, price=22.0,
                   notes="3,5\"-Cinewhoop."),
    "4s_650": dict(name="4S 650 mAh 95C XT30", cells=4, capacity=650, c=95,
                   connector="XT30", weight=82, price=19.0,
                   notes="3\"-Leichtbau."),
    "1s_450": dict(name="1S 450 mAh 90C PH2.0", cells=1, capacity=450, c=90,
                   connector="PH2.0", weight=13, price=9.0,
                   notes="Whoop, sehr kurz, sehr leicht."),
}

VTXS = {
    "analog_600_30": dict(name="Analog VTX 5,8 GHz 600 mW (30,5×30,5)", kind="analog",
                          mw=600, vmin=7.0, vmax=26.0, mount="30.5x30.5",
                          conn="SMA", weight=9.0, price=39.0,
                          notes="Direkt an VBAT, Standard im Analogbau."),
    "analog_400_20": dict(name="Analog VTX 5,8 GHz 400 mW (20×20)", kind="analog",
                          mw=400, vmin=5.0, vmax=13.0, mount="20x20",
                          conn="u.FL", weight=4.0, price=32.0,
                          notes="Klein, für Sub-250."),
    "analog_200_nano": dict(name="Analog Nano VTX 5,8 GHz 200 mW", kind="analog",
                            mw=200, vmin=5.0, vmax=5.5, mount="25.5x25.5",
                            conn="u.FL", weight=2.0, price=26.0,
                            notes="Braucht zwingend 5 V."),
    "dji_o3": dict(name="DJI O3 Air Unit", kind="digital", mw=1000, vmin=7.4, vmax=26.0,
                   mount="30.5x30.5", conn="u.FL", weight=36.0, price=229.0,
                   notes="HD-Video + Aufnahme, braucht 9-V-BEC oder VBAT."),
    "walksnail_pro": dict(name="Walksnail Avatar HD Pro Kit", kind="digital", mw=500,
                          vmin=7.4, vmax=26.0, mount="20x20", conn="u.FL",
                          weight=28.0, price=189.0,
                          notes="Digital-Alternative, eigenes Ökosystem."),
}

CAMS = {
    "analog_1200": dict(name="Analog FPV-Kamera 1200 TVL", kind="analog", vmin=5.0,
                        vmax=36.0, weight=6.0, price=34.0,
                        notes="CVBS, niedrige Latenz, Standard im Analogbau."),
    "analog_micro": dict(name="Analog Micro-Kamera 1000 TVL", kind="analog", vmin=5.0,
                         vmax=5.5, weight=2.5, price=27.0,
                         notes="Nur 5 V, sehr leicht."),
    "dji_cam": dict(name="DJI O3 Kamera (im Air Unit enthalten)", kind="digital",
                    vmin=7.4, vmax=26.0, weight=8.0, price=0.0,
                    notes="Wird mit dem O3 Air Unit geliefert."),
    "walksnail_cam": dict(name="Walksnail Kamera (im Kit enthalten)", kind="digital",
                          vmin=7.4, vmax=26.0, weight=6.0, price=0.0,
                          notes="Wird mit dem Avatar-Kit geliefert."),
}

RXS = {
    "elrs24": dict(name="ELRS 2,4 GHz Receiver", band="2.4", proto="ELRS",
                   weight=1.2, price=18.0, voltage="5V",
                   notes="Sehr niedrige Latenz, hohe Reichweite."),
    "elrs915": dict(name="ELRS 915 MHz Receiver", band="915", proto="ELRS",
                    weight=2.4, price=21.0, voltage="5V",
                    notes="Bessere Hindernisdurchdringung, größere Antennen."),
    "crossfire": dict(name="TBS Crossfire Nano RX", band="915", proto="CRSF",
                      weight=1.5, price=35.0, voltage="5V",
                      notes="Bewährt, eigenes Ökosystem."),
}

RADIOS = {
    "tx_elrs24": dict(name="ELRS 2,4-GHz-TX-Modul", band="2.4", proto="ELRS", price=45.0),
    "tx_elrs915": dict(name="ELRS 915-MHz-TX-Modul", band="915", proto="ELRS", price=52.0),
    "tx_crossfire": dict(name="TBS Crossfire TX", band="915", proto="CRSF", price=229.0),
}

GOGGLES = {
    "gog_analog_box": dict(name="Analog-Box-Brille", eco="analog", price=89.0),
    "gog_analog_bino": dict(name="Analog-Binokularbrille", eco="analog", price=349.0),
    "gog_dji": dict(name="DJI Goggles 2", eco="digital", price=649.0),
    "gog_walksnail": dict(name="Walksnail Goggles X", eco="digital", price=479.0),
}

ANTENNAS = {
    "ant_58_sma": dict(name="5,8-GHz-RHCP-Antenne (SMA)", band="5.8", conn="SMA",
                       price=14.0, notes="Muss zur VTX-Buchse passen."),
    "ant_58_ufl": dict(name="5,8-GHz-RHCP-Pigtail (u.FL)", band="5.8", conn="u.FL",
                       price=9.0, notes="Leicht, aber mechanisch empfindlich."),
    "ant_elrs24": dict(name="ELRS-2,4-GHz-T-Antenne", band="2.4", conn="u.FL",
                       price=6.0, notes="Nie ohne Antenne senden."),
    "ant_elrs915": dict(name="ELRS-915-MHz-Dipol", band="915", conn="u.FL",
                        price=8.0, notes="Größer, bessere Durchdringung."),
}

CHARGERS = {
    "chg_4ch": dict(name="4-Kanal-Ladegerät 4×100 W", price=119.0,
                    notes="Einzelladung pro Kanal, DC-Netzteil nötig."),
    "chg_2ch": dict(name="2-Kanal-Ladegerät 2×200 W", price=149.0,
                    notes="Für große 6S-Packs."),
    "chg_1s": dict(name="1S-6-Port-Ladegerät (USB-C)", price=29.0,
                   notes="Nur für Whoop-Akkus."),
}

REGISTRY = {
    "frame": ("Rahmen", FRAMES),
    "motor": ("Motoren", MOTORS),
    "esc": ("ESC", ESCS),
    "fc": ("Flight Controller", FCS),
    "prop": ("Propeller", PROPS),
    "battery": ("Akku", BATTERIES),
    "vtx": ("Video-Sender", VTXS),
    "cam": ("Kamera", CAMS),
    "rx": ("Receiver", RXS),
    "radio": ("Fernsteuerung", RADIOS),
    "goggles": ("Brille", GOGGLES),
    "antenna": ("Antenne", ANTENNAS),
    "charger": ("Ladegerät", CHARGERS),
}

ORDER = ["frame", "motor", "esc", "fc", "prop", "battery", "vtx", "cam",
         "rx", "radio", "goggles", "antenna", "charger"]


def get(cat: str, key: str | None) -> dict | None:
    if not key:
        return None
    return REGISTRY.get(cat, (None, {}))[1].get(key)
