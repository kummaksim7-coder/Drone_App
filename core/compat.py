"""Regelwerk zur Bauteil-Kompatibilität, Gewichts- und Schubberechnung."""
from __future__ import annotations

import math

from core import parts

ERR, WARN, INFO = "error", "warn", "info"
PENALTY = {ERR: 12, WARN: 4, INFO: 0}


def _sel(build: dict, cat: str) -> dict | None:
    return parts.get(cat, build.get(cat))


def evaluate(build: dict) -> dict:
    """Prüft einen Build und liefert Issues, Score, Gewicht, Schub und Kosten."""
    issues: list[dict] = []

    def add(sev: str, code: str, msg: str, fix: str = "") -> None:
        issues.append({"sev": sev, "code": code, "msg": msg, "fix": fix})

    frame = _sel(build, "frame")
    motor = _sel(build, "motor")
    esc = _sel(build, "esc")
    fc = _sel(build, "fc")
    prop = _sel(build, "prop")
    bat = _sel(build, "battery")
    vtx = _sel(build, "vtx")
    cam = _sel(build, "cam")
    rx = _sel(build, "rx")
    radio = _sel(build, "radio")
    gog = _sel(build, "goggles")
    ant = _sel(build, "antenna")

    # --- Rahmen / Propeller ---
    if frame and prop:
        if prop["diameter"] > frame["prop_max"]:
            add(ERR, "prop_size",
                f"Prop {prop['name']} ({prop['diameter']}\") ist größer als die "
                f"Rahmenfreigabe von {frame['prop_max']}\". Die Blätter schlagen an.",
                "Kleineren Prop oder größeren Rahmen wählen.")
        elif frame["prop_max"] - prop["diameter"] < 0.05:
            add(INFO, "prop_tight", "Sehr wenig Luft zwischen Prop und Rahmen – auf Verzug achten.")

    if frame and frame["ducts"] and prop and prop["diameter"] > frame["size"] + 0.15:
        add(WARN, "duct", "Props für Duct-Frames müssen exakt zur Ductgröße passen.")

    # --- Motor / Rahmen ---
    if frame and motor:
        if motor["pattern"] != frame["motor_pattern"]:
            add(ERR, "motor_pattern",
                f"Motorlochbild {motor['pattern']} passt nicht zum Rahmen ({frame['motor_pattern']}).",
                "Anderen Motor wählen oder Adapterplatte einplanen.")
        if motor["pattern"] in ("19x19",) and frame["arm_mm"] < 6.0:
            add(WARN, "arm", "Große Motoren brauchen mindestens 6 mm Arme.")

    # --- Motor / Akku (Zellenzahl und kV) ---
    if motor and bat:
        lo, hi = motor["cells"]
        if bat["cells"] < lo or bat["cells"] > hi:
            add(ERR, "cells",
                f"{motor['name']} ist für {lo}–{hi}S ausgelegt, der Akku hat {bat['cells']}S.",
                "Zellenzahl anpassen oder Motor mit passendem kV wählen.")

    # --- Motor / Prop (kV-Fenster) ---
    if motor and prop:
        rpm_index = motor["kv"] * (bat["cells"] if bat else 4)
        if prop["diameter"] >= 5.0 and rpm_index > 12500:
            add(WARN, "kv_high", "Hohe Drehzahl mit großem Prop: hoher Strom, ESC-Reserve prüfen.")
        if prop["diameter"] >= 7.0 and rpm_index > 9000:
            add(WARN, "kv_high_7", "Für 7\" ist die Drehzahl zu hoch – Wirkungsgrad sinkt stark.")
        if prop["diameter"] <= 3.5 and rpm_index < 12000:
            add(WARN, "kv_low", "Für kleine Props ist die Drehzahl zu niedrig, zu wenig Schub.")

    # --- ESC / Motorstrom ---
    if esc and motor:
        needed = motor["max_a"] * 1.25
        if esc["continuous_a"] < motor["max_a"]:
            add(ERR, "esc_current",
                f"ESC {esc['continuous_a']} A liegt unter dem Motor-Maximalstrom "
                f"von {motor['max_a']} A pro Motor.",
                f"Mindestens {math.ceil(needed)} A Dauerstrom wählen.")
        elif esc["continuous_a"] < needed:
            add(WARN, "esc_headroom", "Kaum Reserve zwischen ESC-Dauerstrom und Motorlast.")

    # --- ESC / Akku ---
    if esc and bat and bat["cells"] > esc["cells_max"]:
        add(ERR, "esc_voltage",
            f"ESC ist nur bis {esc['cells_max']}S zugelassen, Akku hat {bat['cells']}S.")
    if esc and bat and esc["connector"] != bat["connector"]:
        add(WARN, "connector",
            f"Steckverbinder unterschiedlich ({esc['connector']} vs. {bat['connector']}).",
            "Pigtail umlöten oder Adapter verwenden.")

    # --- FC / ESC Stack ---
    if fc and esc and fc["mount"] != esc["mount"]:
        add(ERR, "stack", "FC und ESC haben unterschiedliche Stackmaße – sie lassen sich nicht verschrauben.")
    if fc and fc["target"] == "STM32F411" and vtx and vtx["kind"] == "digital":
        add(WARN, "aio_hd", "F411-Boards sind für Digital-VTX oft zu langsam und UART-arm.")

    # --- VTX / Kamera ---
    if vtx and cam:
        if vtx["kind"] != cam["kind"]:
            add(ERR, "video_std",
                f"{cam['name']} ({cam['kind']}) passt nicht zu {vtx['name']} ({vtx['kind']}).",
                "Gleiche Videoart wählen oder passendes Air-Unit-Kit verwenden.")
    if vtx and fc:
        if vtx["vmin"] <= 5.5 and "5V" not in fc["becs"]:
            add(ERR, "vtx_5v", "VTX braucht 5 V, der FC liefert keinen 5-V-BEC.")
        if vtx["vmin"] > 6.0 and vtx["vmin"] < 9.0 and "9V" not in fc["becs"]:
            add(WARN, "vtx_9v", "VTX will 9 V – sonst direkt an VBAT löten.")
        needed_uarts = 1 + (1 if rx else 0) + (1 if vtx["kind"] == "digital" else 0)
        if fc["uarts"] < needed_uarts:
            add(ERR, "uarts", f"Zu wenige UARTs: {needed_uarts} benötigt, {fc['uarts']} vorhanden.")

    # --- VTX / Brille / Antenne ---
    if vtx and gog:
        if vtx["kind"] == "analog" and gog["eco"] != "analog":
            add(ERR, "eco", "Analoger VTX braucht eine Analogbrille oder einen Analog-Adapter.")
        if vtx["kind"] == "digital" and gog["eco"] == "analog":
            add(ERR, "eco", "Digitaler VTX lässt sich nicht mit einer reinen Analogbrille empfangen.")
    if ant and vtx and ant["band"] != "5.8":
        add(ERR, "ant_band", "Falsches Frequenzband der Antenne für den VTX.")
    if ant and vtx and ant["conn"] != vtx["conn"]:
        add(ERR, "ant_conn", "Antennenanschluss passt nicht zur VTX-Buchse (SMA vs. u.FL).")

    # --- Funkstrecke ---
    if rx and radio:
        if rx["band"] != radio["band"]:
            add(ERR, "link_band", "Receiver und Sendemodul arbeiten auf unterschiedlichen Bändern.")
        if rx["proto"] != radio["proto"]:
            add(ERR, "link_proto", "Receiver- und Sendeprotokoll sind nicht kompatibel.")
    if rx and fc and rx["voltage"] == "5V" and "5V" not in fc["becs"]:
        add(ERR, "rx_power", "Receiver braucht 5 V, der FC liefert sie nicht.")

    # --- Kennzahlen ---
    weight = 0.0
    cost = 0.0
    for cat in parts.ORDER:
        item = _sel(build, cat)
        if not item:
            continue
        if cat == "motor":
            weight += item["weight"] * 4
            cost += item["price"] * 4
        else:
            weight += item.get("weight", 0.0)
            cost += item.get("price", 0.0)
    weight += 18.0  # Schrauben, Kabel, Schrumpfschlauch, Kabelbinder

    thrust_per_motor = 0.0
    if motor and prop:
        stator_vol = float(motor["stator"][:2]) * float(motor["stator"][2:])
        stator_factor = (stator_vol / 154.0) ** 0.4
        rpm_index = motor["kv"] * (bat["cells"] if bat else 4)
        thrust_per_motor = (12.86 * prop["diameter"] ** 2.2 * stator_factor
                            * (rpm_index / 10500.0) ** 0.7)
    total_thrust = thrust_per_motor * 4
    twr = total_thrust / weight if weight else 0.0

    if weight and weight > 250:
        add(INFO, "weight_250", f"Abfluggewicht ca. {weight:.0f} g – über 250 g, "
                                "Registrierung und Kenntnisnachweis nötig.")
    if twr and twr < 1.5:
        add(WARN, "twr_low", f"Schub-Gewichts-Verhältnis {twr:.2f} – träge, kaum Reserve.")
    if twr and twr > 8.0:
        add(INFO, "twr_high", f"Schub-Gewichts-Verhältnis {twr:.2f} – sehr aggressiv.")

    errors = sum(1 for i in issues if i["sev"] == ERR)
    warns = sum(1 for i in issues if i["sev"] == WARN)
    score = max(0, 100 - errors * PENALTY[ERR] - warns * PENALTY[WARN])

    return {
        "issues": issues,
        "errors": errors,
        "warns": warns,
        "score": score,
        "weight": weight,
        "cost": cost,
        "thrust": total_thrust,
        "twr": twr,
        "complete": all(build.get(c) for c in ("frame", "motor", "esc", "fc", "prop",
                                               "battery", "vtx", "cam", "rx", "radio",
                                               "goggles", "antenna")),
    }


def verdict(score: int) -> tuple[str, str]:
    if score >= 95:
        return "Flugfähig", "ok"
    if score >= 80:
        return "Flugfähig mit Hinweisen", "warn"
    if score >= 55:
        return "Überarbeitung nötig", "warn"
    return "Nicht flugfähig", "err"
