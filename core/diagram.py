"""Erzeugt eine Explosionszeichnung (Draufsicht) des aktuellen Builds als SVG."""
from __future__ import annotations

import math

from core import parts

W = H = 520
CX = CY = 260

COLORS = {
    "frame": "#2E4A5C", "motor": "#00E5FF", "prop": "#1B3A48",
    "esc": "#F3D96E", "fc": "#6EF3B6", "battery": "#FF8A8A",
    "vtx": "#B58CFF", "cam": "#FFB86B", "rx": "#6EC9F3",
    "antenna": "#B58CFF", "goggles": "#4A5560", "radio": "#4A5560",
}


def _label(x: float, y: float, text: str, color: str) -> str:
    safe = text.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" font-size="11" '
            f'font-family="monospace" text-anchor="middle">{safe}</text>')


def build_svg(build: dict) -> str:
    frame = parts.get("frame", build.get("frame"))
    motor = parts.get("motor", build.get("motor"))
    esc = parts.get("esc", build.get("esc"))
    fc = parts.get("fc", build.get("fc"))
    prop = parts.get("prop", build.get("prop"))
    bat = parts.get("battery", build.get("battery"))
    vtx = parts.get("vtx", build.get("vtx"))
    cam = parts.get("cam", build.get("cam"))
    rx = parts.get("rx", build.get("rx"))
    ant = parts.get("antenna", build.get("antenna"))

    parts_svg: list[str] = []
    radius = 150.0 if (frame and frame["size"] >= 6) else 128.0
    if frame and frame["size"] < 2:
        radius = 95.0

    if frame:
        parts_svg.append(
            f'<circle cx="{CX}" cy="{CY}" r="{radius + 34:.0f}" fill="none" '
            f'stroke="{COLORS["frame"]}" stroke-width="3" stroke-dasharray="6 5"/>'
        )
        for ang in (45, 135, 225, 315):
            a = math.radians(ang)
            parts_svg.append(
                f'<line x1="{CX}" y1="{CY}" x2="{CX + (radius + 26) * math.cos(a):.0f}" '
                f'y2="{CY - (radius + 26) * math.sin(a):.0f}" '
                f'stroke="{COLORS["frame"]}" stroke-width="7" stroke-linecap="round"/>'
            )
        parts_svg.append(_label(CX, H - 14,
                                f'{frame["name"]} · {frame["size"]}\"', COLORS["frame"]))

    positions = []
    for ang in (45, 135, 225, 315):
        a = math.radians(ang)
        positions.append((CX + radius * math.cos(a), CY - radius * math.sin(a)))

    if prop:
        pr = prop["diameter"] * 22
        for x, y in positions:
            parts_svg.append(
                f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{pr:.0f}" fill="{COLORS["prop"]}" '
                f'fill-opacity="0.35" stroke="{COLORS["prop"]}" stroke-width="2"/>'
            )
            parts_svg.append(
                f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{pr * 0.18:.0f}" fill="none" '
                f'stroke="{COLORS["prop"]}" stroke-width="1.5" stroke-dasharray="3 3"/>'
            )
        parts_svg.append(_label(CX, H - 32, f'Props {prop["name"]}', COLORS["prop"]))

    if motor:
        for x, y in positions:
            parts_svg.append(
                f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{COLORS["motor"]}" '
                f'fill-opacity="0.9"/>'
            )
            parts_svg.append(
                f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#0B0F14"/>'
            )
        parts_svg.append(_label(CX, H - 50, f'4 × {motor["name"]}', COLORS["motor"]))

    if esc:
        parts_svg.append(
            f'<rect x="{CX - 32}" y="{CY - 32}" width="64" height="64" rx="8" '
            f'fill="{COLORS["esc"]}" fill-opacity="0.85"/>'
        )
        parts_svg.append(_label(CX, CY + 52, "ESC", "#0B0F14"))

    if fc:
        parts_svg.append(
            f'<rect x="{CX - 24}" y="{CY - 24}" width="48" height="48" rx="6" '
            f'fill="{COLORS["fc"]}" fill-opacity="0.9"/>'
        )
        parts_svg.append(_label(CX, CY + 4, "FC", "#0B0F14"))

    if bat:
        parts_svg.append(
            f'<rect x="{CX - 46}" y="{CY - 96}" width="92" height="58" rx="8" '
            f'fill="{COLORS["battery"]}" fill-opacity="0.8"/>'
        )
        parts_svg.append(_label(CX, CY - 62, "AKKU", "#0B0F14"))

    if cam:
        parts_svg.append(
            f'<rect x="{CX - 20}" y="26" width="40" height="26" rx="5" '
            f'fill="{COLORS["cam"]}"/>'
        )
        parts_svg.append(_label(CX, 20, "KAMERA", COLORS["cam"]))

    if vtx:
        parts_svg.append(
            f'<rect x="{CX - 22}" y="{H - 96}" width="44" height="26" rx="5" '
            f'fill="{COLORS["vtx"]}"/>'
        )
        parts_svg.append(_label(CX, H - 102, "VTX", COLORS["vtx"]))

    if ant:
        parts_svg.append(
            f'<line x1="{CX}" y1="{H - 70}" x2="{CX}" y2="{H - 118}" '
            f'stroke="{COLORS["antenna"]}" stroke-width="4"/>'
        )
        parts_svg.append(
            f'<circle cx="{CX}" cy="{H - 122}" r="6" fill="{COLORS["antenna"]}"/>'
        )

    if rx:
        parts_svg.append(
            f'<rect x="{CX + 62}" y="{CY + 62}" width="34" height="20" rx="4" '
            f'fill="{COLORS["rx"]}"/>'
        )
        parts_svg.append(_label(CX + 79, CY + 96, "RX", COLORS["rx"]))

    if not any(build.get(c) for c in parts.ORDER):
        parts_svg.append(_label(CX, CY, "Noch keine Bauteile gewählt", "#5A7183"))

    return (
        f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:520px" '
        f'xmlns="http://www.w3.org/2000/svg">'
        f'<rect width="{W}" height="{H}" rx="16" fill="#0B0F14" stroke="#16323F"/>'
        + "".join(parts_svg)
        + "</svg>"
    )
