"""SVG and Streamlit-native chart builders for MathOdyssey (no external plot libraries needed)."""

from __future__ import annotations

import math
from typing import Any

from math_odyssey.curriculum import MODULES, STAGES


def build_knowledge_graph_svg(
    solved_ids: set[str],
    challenge_solved_ids: set[str],
    current_module_id: str | None = None,
    weak_ids: set[str] | None = None,
) -> str:
    """Render the multi-stage Knowledge Graph DAG as a responsive inline SVG."""
    from math_odyssey.engine import get_module_mastery, get_modules_by_stage

    weak_ids = weak_ids or set()
    num_stages = len(STAGES)
    col_step = 264
    width = max(1080, num_stages * col_step)
    height = 580
    col_x = [int(col_step * (i + 0.5)) for i in range(num_stages)]
    node_w = 196
    node_h = 56

    positions: dict[str, tuple[float, float]] = {}
    stage_colors = {
        "초등 수학 (4~6학년)": "#D97706",
        "중등 수학": "#2563EB",
        "고등 수학": "#7C3AED",
        "대학 기초 수학": "#0D9488",
        "심화 대학 수학": "#DB2777",
    }

    for col_idx, stage in enumerate(STAGES):
        mods = get_modules_by_stage(stage)
        count = len(mods)
        top_margin = 95
        avail_h = height - top_margin - 40
        step_y = avail_h / max(1, count)
        for row_idx, mod in enumerate(mods):
            cx = col_x[col_idx]
            cy = top_margin + row_idx * step_y + step_y * 0.45
            positions[mod["id"]] = (cx, cy)

    parts: list[str] = [
        f'<svg viewBox="0 0 {width} {height}" width="100%" '
        'xmlns="http://www.w3.org/2000/svg" '
        'style="background:#0F172A;border-radius:14px;font-family:system-ui,-apple-system,sans-serif;">',
        "<defs>",
        '<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B" /></marker>',
        "</defs>",
    ]

    # Stage headers
    for col_idx, stage in enumerate(STAGES):
        cx = col_x[col_idx]
        color = stage_colors[stage]
        parts.append(
            f'<rect x="{cx - 95}" y="18" width="190" height="34" rx="8" '
            f'fill="{color}" fill-opacity="0.2" stroke="{color}" stroke-width="1.5"/>'
        )
        parts.append(
            f'<text x="{cx}" y="40" text-anchor="middle" fill="#F8FAFC" '
            f'font-size="14" font-weight="700">{stage}</text>'
        )

    # Edges (prerequisite -> dependent)
    for mid, mod in MODULES.items():
        if mid not in positions:
            continue
        x2, y2 = positions[mid]
        for pre in mod.get("prerequisites", []):
            if pre not in positions:
                continue
            x1, y1 = positions[pre]
            sx = x1 + node_w / 2
            sy = y1
            ex = x2 - node_w / 2 - 4
            ey = y2
            ctrl_x = (sx + ex) / 2
            highlight = mid == current_module_id or pre == current_module_id
            stroke = "#38BDF8" if highlight else "#475569"
            sw = "2.5" if highlight else "1.5"
            op = "0.95" if highlight else "0.55"
            parts.append(
                f'<path d="M {sx:.1f} {sy:.1f} C {ctrl_x:.1f} {sy:.1f}, '
                f'{ctrl_x:.1f} {ey:.1f}, {ex:.1f} {ey:.1f}" '
                f'fill="none" stroke="{stroke}" stroke-width="{sw}" '
                f'stroke-opacity="{op}" marker-end="url(#arrow)"/>'
            )

    # Nodes
    for mid, mod in MODULES.items():
        cx, cy = positions[mid]
        x = cx - node_w / 2
        y = cy - node_h / 2
        mastery = get_module_mastery(mid, solved_ids, challenge_solved_ids)
        is_current = mid == current_module_id
        is_weak = mid in weak_ids

        if is_current:
            fill = "#1E3A8A"
            stroke = "#38BDF8"
            sw = "2.5"
        elif is_weak:
            fill = "#451A1A"
            stroke = "#F87171"
            sw = "2"
        elif mastery >= 1.0:
            fill = "#064E3B"
            stroke = "#34D399"
            sw = "2"
        elif mastery > 0:
            fill = "#1E293B"
            stroke = "#FBBF24"
            sw = "1.8"
        else:
            fill = "#1E293B"
            stroke = "#475569"
            sw = "1.2"

        pct = int(round(mastery * 100))
        badge = "⚡" if is_weak else ("✅" if mastery >= 1.0 else f"{pct}%")
        short_title = mod["title"]
        parts.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{node_w}" height="{node_h}" '
            f'rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        )
        parts.append(
            f'<text x="{x + 12:.1f}" y="{cy - 4:.1f}" fill="#F8FAFC" '
            f'font-size="12" font-weight="600">{short_title}</text>'
        )
        parts.append(
            f'<text x="{x + 12:.1f}" y="{cy + 15:.1f}" fill="#94A3B8" '
            f'font-size="11">{mod["category"]} · {badge}</text>'
        )

    parts.append("</svg>")
    return "".join(parts)


def build_pythagoras_svg(a: float, b: float) -> str:
    """Render a right triangle with sides a, b and hypotenuse c."""
    c = math.hypot(a, b)
    max_dim = max(a, b, 1.0)
    scale = 160.0 / max_dim
    w_px = a * scale
    h_px = b * scale
    ox = 70.0
    oy = 210.0
    p1 = (ox, oy)
    p2 = (ox + w_px, oy)
    p3 = (ox, oy - h_px)

    return (
        '<svg viewBox="0 0 360 250" width="100%" style="max-width:440px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        f'<polygon points="{p1[0]},{p1[1]} {p2[0]},{p2[1]} {p3[0]},{p3[1]}" '
        'fill="#1D4ED8" fill-opacity="0.35" stroke="#60A5FA" stroke-width="3"/>'
        f'<rect x="{ox}" y="{oy - 14}" width="14" height="14" '
        'fill="none" stroke="#93C5FD" stroke-width="1.5"/>'
        f'<text x="{ox + w_px / 2}" y="{oy + 22}" text-anchor="middle" '
        f'fill="#F8FAFC" font-size="14">a = {a:.1f}</text>'
        f'<text x="{ox - 12}" y="{oy - h_px / 2}" text-anchor="end" '
        f'fill="#F8FAFC" font-size="14">b = {b:.1f}</text>'
        f'<text x="{ox + w_px / 2 + 16}" y="{oy - h_px / 2 - 8}" '
        f'fill="#34D399" font-size="14" font-weight="700">c = {c:.2f}</text>'
        "</svg>"
    )


def build_trig_svg(angle_deg: float) -> str:
    """Render unit circle + right triangle for angle theta."""
    rad = math.radians(angle_deg)
    cx, cy, r = 160.0, 140.0, 95.0
    px = cx + r * math.cos(rad)
    py = cy - r * math.sin(rad)

    return (
        '<svg viewBox="0 0 340 270" width="100%" style="max-width:420px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        f'<line x1="30" y1="{cy}" x2="300" y2="{cy}" stroke="#475569" stroke-width="1"/>'
        f'<line x1="{cx}" y1="20" x2="{cx}" y2="250" stroke="#475569" stroke-width="1"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#64748B" '
        'stroke-width="1.5" stroke-dasharray="4 4"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{cy}" stroke="#38BDF8" stroke-width="3"/>'
        f'<line x1="{px:.1f}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#F472B6" stroke-width="3"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#34D399" stroke-width="3"/>'
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="#FBBF24"/>'
        f'<text x="{(cx + px) / 2:.1f}" y="{cy + 18}" text-anchor="middle" '
        f'fill="#38BDF8" font-size="12">cos = {math.cos(rad):.3f}</text>'
        f'<text x="{px + 8:.1f}" y="{(cy + py) / 2:.1f}" '
        f'fill="#F472B6" font-size="12">sin = {math.sin(rad):.3f}</text>'
        f'<text x="20" y="24" fill="#F8FAFC" font-size="13" font-weight="600">'
        f'θ = {angle_deg:.0f}°</text>'
        "</svg>"
    )


def build_vector_svg(ax: float, ay: float, bx: float, by: float) -> str:
    """Render 2D vectors a, b, and a + b on a coordinate plane."""
    cx, cy = 170.0, 150.0
    max_coord = max(abs(ax), abs(ay), abs(bx), abs(by), abs(ax + bx), abs(ay + by), 4.0)
    scale = 115.0 / max_coord

    def pt(vx: float, vy: float) -> tuple[float, float]:
        return (cx + vx * scale, cy - vy * scale)

    pa = pt(ax, ay)
    pb = pt(bx, by)
    ps = pt(ax + bx, ay + by)

    return (
        '<svg viewBox="0 0 340 300" width="100%" style="max-width:420px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        "<defs>"
        '<marker id="va" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M0 1 L10 5 L0 9 z" fill="#38BDF8"/></marker>'
        '<marker id="vb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M0 1 L10 5 L0 9 z" fill="#F472B6"/></marker>'
        '<marker id="vs" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M0 1 L10 5 L0 9 z" fill="#34D399"/></marker>'
        "</defs>"
        f'<line x1="20" y1="{cy}" x2="320" y2="{cy}" stroke="#334155" stroke-width="1.2"/>'
        f'<line x1="{cx}" y1="20" x2="{cx}" y2="280" stroke="#334155" stroke-width="1.2"/>'
        f'<line x1="{pa[0]:.1f}" y1="{pa[1]:.1f}" x2="{ps[0]:.1f}" y2="{ps[1]:.1f}" '
        'stroke="#475569" stroke-dasharray="4 4"/>'
        f'<line x1="{pb[0]:.1f}" y1="{pb[1]:.1f}" x2="{ps[0]:.1f}" y2="{ps[1]:.1f}" '
        'stroke="#475569" stroke-dasharray="4 4"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{pa[0]:.1f}" y2="{pa[1]:.1f}" '
        'stroke="#38BDF8" stroke-width="3" marker-end="url(#va)"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{pb[0]:.1f}" y2="{pb[1]:.1f}" '
        'stroke="#F472B6" stroke-width="3" marker-end="url(#vb)"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{ps[0]:.1f}" y2="{ps[1]:.1f}" '
        'stroke="#34D399" stroke-width="3" marker-end="url(#vs)"/>'
        '<text x="16" y="24" fill="#38BDF8" font-size="12">a</text>'
        '<text x="34" y="24" fill="#F472B6" font-size="12">b</text>'
        '<text x="52" y="24" fill="#34D399" font-size="12">a+b</text>'
        "</svg>"
    )


def build_matrix_transform_svg(a: float, b: float, c: float, d: float) -> str:
    """Visualize the transformation of the unit square [0,1]^2 under [[a,b],[c,d]]."""
    cx, cy = 170.0, 160.0
    max_v = max(abs(a), abs(b), abs(c), abs(d), abs(a + b), abs(c + d), 2.5)
    scale = 110.0 / max_v

    def pt(x: float, y: float) -> tuple[float, float]:
        return (cx + x * scale, cy - y * scale)

    o = pt(0, 0)
    i_t = pt(a, c)
    j_t = pt(b, d)
    sum_t = pt(a + b, c + d)
    u1 = pt(1, 0)
    u2 = pt(1, 1)
    u3 = pt(0, 1)

    return (
        '<svg viewBox="0 0 340 300" width="100%" style="max-width:420px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        f'<line x1="20" y1="{cy}" x2="320" y2="{cy}" stroke="#334155" stroke-width="1"/>'
        f'<line x1="{cx}" y1="20" x2="{cx}" y2="280" stroke="#334155" stroke-width="1"/>'
        f'<polygon points="{o[0]},{o[1]} {u1[0]},{u1[1]} {u2[0]},{u2[1]} {u3[0]},{u3[1]}" '
        'fill="#64748B" fill-opacity="0.2" stroke="#94A3B8" stroke-dasharray="4 3"/>'
        f'<polygon points="{o[0]:.1f},{o[1]:.1f} {i_t[0]:.1f},{i_t[1]:.1f} '
        f'{sum_t[0]:.1f},{sum_t[1]:.1f} {j_t[0]:.1f},{j_t[1]:.1f}" '
        'fill="#14B8A6" fill-opacity="0.35" stroke="#2DD4BF" stroke-width="2.5"/>'
        f'<line x1="{o[0]}" y1="{o[1]}" x2="{i_t[0]:.1f}" y2="{i_t[1]:.1f}" stroke="#38BDF8" stroke-width="3"/>'
        f'<line x1="{o[0]}" y1="{o[1]}" x2="{j_t[0]:.1f}" y2="{j_t[1]:.1f}" stroke="#F472B6" stroke-width="3"/>'
        f'<text x="16" y="24" fill="#F8FAFC" font-size="12">점선: 단위정사각형 / 청록: 변환 후 (넓이 배율 |det|={abs(a*d-b*c):.2f})</text>'
        "</svg>"
    )


def build_complex_plane_svg(r: float, theta_deg: float, power_n: int) -> str:
    """Visualize z = r*e^(i*theta) and z^n on the complex plane."""
    cx, cy = 170.0, 150.0
    max_r = max(r, r**power_n, 2.0)
    scale = 115.0 / max_r

    rad1 = math.radians(theta_deg)
    radn = rad1 * power_n
    z1 = (cx + r * math.cos(rad1) * scale, cy - r * math.sin(rad1) * scale)
    rn = r**power_n
    zn = (cx + rn * math.cos(radn) * scale, cy - rn * math.sin(radn) * scale)

    return (
        '<svg viewBox="0 0 340 300" width="100%" style="max-width:420px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        f'<line x1="20" y1="{cy}" x2="320" y2="{cy}" stroke="#334155" stroke-width="1"/>'
        f'<line x1="{cx}" y1="20" x2="{cx}" y2="280" stroke="#334155" stroke-width="1"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{scale:.1f}" fill="none" stroke="#475569" stroke-dasharray="3 3"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{z1[0]:.1f}" y2="{z1[1]:.1f}" stroke="#38BDF8" stroke-width="2.5"/>'
        f'<circle cx="{z1[0]:.1f}" cy="{z1[1]:.1f}" r="5" fill="#38BDF8"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{zn[0]:.1f}" y2="{zn[1]:.1f}" stroke="#F472B6" stroke-width="2.5"/>'
        f'<circle cx="{zn[0]:.1f}" cy="{zn[1]:.1f}" r="5" fill="#F472B6"/>'
        '<text x="305" y="144" fill="#94A3B8" font-size="11">Re</text>'
        '<text x="176" y="30" fill="#94A3B8" font-size="11">Im</text>'
        f'<text x="16" y="24" fill="#38BDF8" font-size="12">z (r={r:.2f}, θ={theta_deg:.0f}°)</text>'
        f'<text x="16" y="42" fill="#F472B6" font-size="12">z^{power_n} (r^{power_n}={rn:.2f}, {power_n}θ={power_n*theta_deg:.0f}°)</text>'
        "</svg>"
    )


def build_topology_svg(genus: int) -> str:
    """Render schematic surface of genus 0, 1, or 2 and Euler characteristic."""
    chi = 2 - 2 * genus
    holes_svg = ""
    for i in range(genus):
        hx = 170 + (i - (genus - 1) / 2.0) * 75
        holes_svg += (
            f'<ellipse cx="{hx:.1f}" cy="110" rx="22" ry="13" '
            'fill="#0F172A" stroke="#38BDF8" stroke-width="2.5"/>'
        )
    names = {0: "구 (Sphere)", 1: "원환면 (Torus)", 2: "2중 원환면 (Double Torus)"}
    label = names.get(genus, f"종수 {genus} 곡면")
    return (
        '<svg viewBox="0 0 340 220" width="100%" style="max-width:420px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        '<ellipse cx="170" cy="110" rx="125" ry="62" '
        'fill="#6366F1" fill-opacity="0.35" stroke="#818CF8" stroke-width="3"/>'
        f"{holes_svg}"
        f'<text x="170" y="32" text-anchor="middle" fill="#F8FAFC" font-size="14" font-weight="700">'
        f'{label} · g = {genus}</text>'
        f'<text x="170" y="198" text-anchor="middle" fill="#34D399" font-size="14" font-weight="700">'
        f'오일러 지표 χ = 2 - 2g = {chi}</text>'
        "</svg>"
    )


def build_fraction_bar_svg(n1: int, d1: int, n2: int, d2: int) -> str:
    """Render two visual fraction bar models side by side."""
    bar_w = 260.0
    x0 = 60.0

    def draw_bar(y: float, num: int, den: int, color: str, label: str) -> str:
        den = max(1, den)
        num = max(0, min(num, den))
        seg_w = bar_w / den
        rects = [
            f'<text x="16" y="{y + 20:.1f}" fill="#F8FAFC" font-size="13" font-weight="600">{label}</text>'
        ]
        for i in range(den):
            fill = color if i < num else "#1E293B"
            rects.append(
                f'<rect x="{x0 + i * seg_w:.1f}" y="{y:.1f}" width="{seg_w:.1f}" height="28" '
                f'fill="{fill}" stroke="#94A3B8" stroke-width="1"/>'
            )
        return "".join(rects)

    return (
        '<svg viewBox="0 0 340 130" width="100%" style="max-width:440px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        f"{draw_bar(24.0, n1, d1, '#38BDF8', f'{n1}/{d1}')}"
        f"{draw_bar(76.0, n2, d2, '#F472B6', f'{n2}/{d2}')}"
        "</svg>"
    )


def build_elem_area_svg(shape: str, dim1: float, dim2: float = 0.0, dim3: float = 0.0) -> str:
    """Render triangle, trapezoid, or circle schematic for elementary area lab."""
    if shape == "circle":
        r_px = 45.0 + min(dim1, 10.0) * 4.5
        return (
            '<svg viewBox="0 0 340 220" width="100%" style="max-width:420px;'
            'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
            'xmlns="http://www.w3.org/2000/svg">'
            f'<circle cx="170" cy="110" r="{r_px:.1f}" fill="#F59E0B" fill-opacity="0.3" stroke="#FBBF24" stroke-width="3"/>'
            f'<line x1="170" y1="110" x2="{170 + r_px:.1f}" y2="110" stroke="#38BDF8" stroke-width="2.5"/>'
            f'<text x="{170 + r_px / 2:.1f}" y="102" text-anchor="middle" fill="#38BDF8" font-size="13">r = {dim1:.1f}</text>'
            "</svg>"
        )
    if shape == "triangle":
        return (
            '<svg viewBox="0 0 340 220" width="100%" style="max-width:420px;'
            'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
            'xmlns="http://www.w3.org/2000/svg">'
            '<polygon points="60,180 280,180 190,45" fill="#3B82F6" fill-opacity="0.35" stroke="#60A5FA" stroke-width="3"/>'
            '<line x1="190" y1="45" x2="190" y2="180" stroke="#34D399" stroke-width="2" stroke-dasharray="4 3"/>'
            f'<text x="170" y="202" text-anchor="middle" fill="#F8FAFC" font-size="13">밑변 = {dim1:.1f}</text>'
            f'<text x="198" y="115" fill="#34D399" font-size="13">높이 = {dim2:.1f}</text>'
            "</svg>"
        )
    # trapezoid
    return (
        '<svg viewBox="0 0 340 220" width="100%" style="max-width:420px;'
        'background:#0F172A;border-radius:12px;font-family:system-ui,sans-serif;" '
        'xmlns="http://www.w3.org/2000/svg">'
        '<polygon points="105,50 235,50 285,180 55,180" fill="#10B981" fill-opacity="0.3" stroke="#34D399" stroke-width="3"/>'
        '<line x1="105" y1="50" x2="105" y2="180" stroke="#FBBF24" stroke-width="2" stroke-dasharray="4 3"/>'
        f'<text x="170" y="38" text-anchor="middle" fill="#F8FAFC" font-size="13">윗변 = {dim1:.1f}</text>'
        f'<text x="170" y="202" text-anchor="middle" fill="#F8FAFC" font-size="13">아랫변 = {dim2:.1f}</text>'
        f'<text x="112" y="120" fill="#FBBF24" font-size="13">높이 = {dim3:.1f}</text>'
        "</svg>"
    )
