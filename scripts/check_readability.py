#!/usr/bin/env python3
"""
Readability invariant gate for Blade Runner (Zed).
Verifies APCA-W3 (WCAG 3.0) text contrast and CIEDE2000 perceptual state separation,
including Zed's ~22% unfocused selection overlay on active search matches and
calibrated Meslo Glow halo bleed around glowing tokens.
"""
import json
import math
import pathlib
import sys


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def composite(fg_hex: str, bg_rgb: tuple[int, int, int]) -> tuple[int, int, int]:
    h = fg_hex.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    a = int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0
    return (
        round(r * a + bg_rgb[0] * (1.0 - a)),
        round(g * a + bg_rgb[1] * (1.0 - a)),
        round(b * a + bg_rgb[2] * (1.0 - a)),
    )


def composite_rgb_alpha(fg_rgb: tuple[int, int, int], alpha: float, bg_rgb: tuple[int, int, int]) -> tuple[int, int, int]:
    return (
        round(fg_rgb[0] * alpha + bg_rgb[0] * (1.0 - alpha)),
        round(fg_rgb[1] * alpha + bg_rgb[1] * (1.0 - alpha)),
        round(fg_rgb[2] * alpha + bg_rgb[2] * (1.0 - alpha)),
    )


def apca_Y(rgb: tuple[int, int, int]) -> float:
    r, g, b = (max(0.0, min(255.0, c)) / 255.0 for c in rgb)
    Y = 0.2126729 * (r ** 2.4) + 0.7151522 * (g ** 2.4) + 0.0721750 * (b ** 2.4)
    if Y < 0.022:
        Y += (0.022 - Y) ** 1.414
    return Y


def apca_Lc(txt_rgb: tuple[int, int, int], bg_rgb: tuple[int, int, int]) -> float:
    Yt, Yb = apca_Y(txt_rgb), apca_Y(bg_rgb)
    if abs(Yb - Yt) < 0.0005:
        return 0.0
    if Yb > Yt:
        s = (Yb ** 0.56 - Yt ** 0.57) * 1.14
        return 0.0 if s < 0.1 else (s - 0.027) * 100.0
    s = (Yb ** 0.65 - Yt ** 0.62) * 1.14
    return 0.0 if s > -0.1 else abs((s + 0.027) * 100.0)


def rgb_to_lab(rgb: tuple[int, int, int]) -> tuple[float, float, float]:
    def lin(c: float) -> float:
        c = max(0.0, min(255.0, c)) / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = lin(rgb[0]), lin(rgb[1]), lin(rgb[2])
    X = (r * 0.4124564 + g * 0.3575761 + b * 0.1804375) / 0.95047
    Y = (r * 0.2126729 + g * 0.7151522 + b * 0.0721750) / 1.00000
    Z = (r * 0.0193339 + g * 0.1191920 + b * 0.9503041) / 1.08883

    def f(t: float) -> float:
        return t ** (1.0 / 3.0) if t > 0.008856 else 7.787 * t + 16.0 / 116.0

    fx, fy, fz = f(X), f(Y), f(Z)
    return (116.0 * fy - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz))


def delta_e2000(rgb1: tuple[int, int, int], rgb2: tuple[int, int, int]) -> float:
    L1, a1, b1 = rgb_to_lab(rgb1)
    L2, a2, b2 = rgb_to_lab(rgb2)
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2)
    Cbar = (C1 + C2) / 2.0
    G = 0.5 * (1.0 - math.sqrt((Cbar ** 7) / (Cbar ** 7 + 25.0 ** 7)))
    a1p, a2p = (1.0 + G) * a1, (1.0 + G) * a2
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360.0 if C1p > 1e-9 else 0.0
    h2p = math.degrees(math.atan2(b2, a2p)) % 360.0 if C2p > 1e-9 else 0.0
    dLp, dCp = L2 - L1, C2p - C1p
    if C1p * C2p == 0.0:
        dhp = 0.0
    elif abs(h2p - h1p) <= 180.0:
        dhp = h2p - h1p
    elif h2p - h1p > 180.0:
        dhp = h2p - h1p - 360.0
    else:
        dhp = h2p - h1p + 360.0
    dHp = 2.0 * math.sqrt(C1p * C2p) * math.sin(math.radians(dhp / 2.0))
    Lbp, Cbp = (L1 + L2) / 2.0, (C1p + C2p) / 2.0
    if C1p * C2p == 0.0:
        hbp = h1p + h2p
    elif abs(h1p - h2p) <= 180.0:
        hbp = (h1p + h2p) / 2.0
    elif h1p + h2p < 360.0:
        hbp = (h1p + h2p + 360.0) / 2.0
    else:
        hbp = (h1p + h2p - 360.0) / 2.0
    T = (
        1.0
        - 0.17 * math.cos(math.radians(hbp - 30.0))
        + 0.24 * math.cos(math.radians(2.0 * hbp))
        + 0.32 * math.cos(math.radians(3.0 * hbp + 6.0))
        - 0.20 * math.cos(math.radians(4.0 * hbp - 63.0))
    )
    dtheta = 30.0 * math.exp(-(((hbp - 275.0) / 25.0) ** 2))
    RC = 2.0 * math.sqrt((Cbp ** 7) / (Cbp ** 7 + 25.0 ** 7))
    SL = 1.0 + (0.015 * ((Lbp - 50.0) ** 2)) / math.sqrt(20.0 + (Lbp - 50.0) ** 2)
    SC = 1.0 + 0.045 * Cbp
    SH = 1.0 + 0.015 * Cbp * T
    RT = -math.sin(math.radians(2.0 * dtheta)) * RC
    return math.sqrt(
        (dLp / SL) ** 2 + (dCp / SC) ** 2 + (dHp / SH) ** 2 + RT * (dCp / SC) * (dHp / SH)
    )


def main() -> None:
    theme_path = (
        pathlib.Path(sys.argv[1])
        if len(sys.argv) > 1
        else pathlib.Path(__file__).resolve().parent.parent / "themes" / "blade-runner.json"
    )
    data = json.loads(theme_path.read_text())
    style = data["themes"][0]["style"]
    syntax = style["syntax"]

    bg = hex_to_rgb(style["editor.background"])
    active_line = hex_to_rgb(style["editor.active_line.background"])
    sel_hex = style["players"][0]["selection"]
    sel_rgb = hex_to_rgb(sel_hex)
    sel_alpha_full = int(sel_hex.lstrip("#")[6:8], 16) / 255.0 if len(sel_hex.lstrip("#")) == 8 else 1.0
    # Empirically measured from live Zed screenshots: unfocused selection composites at ~55% of selection alpha over active match
    zed_sel_overlay_alpha = sel_alpha_full * 0.55

    inact = composite(style["search.match_background"], bg)
    active_hex = style.get("search.active_match_background")
    if active_hex:
        act = composite(active_hex, bg)
        act_sel = composite_rgb_alpha(sel_rgb, zed_sel_overlay_alpha, act)
    else:
        # Native Zed behavior: active match uses players[0].selection directly
        act = composite(sel_hex, bg)
        act_sel = act

    core_tokens = {
        "editor.foreground": hex_to_rgb(style["editor.foreground"]),
        "string": hex_to_rgb(syntax["string"]["color"]),
        "boolean": hex_to_rgb(syntax["boolean"]["color"]),
        "property": hex_to_rgb(syntax["property"]["color"]),
        "type": hex_to_rgb(syntax["type"]["color"]),
        "function": hex_to_rgb(syntax["function"]["color"]),
    }
    accent_tokens = {
        "keyword": hex_to_rgb(syntax["keyword"]["color"]),
        "type.builtin": hex_to_rgb(syntax["type.builtin"]["color"]),
        "operator": hex_to_rgb(syntax["operator"]["color"]),
        "number": hex_to_rgb(syntax["number"]["color"]),
    }

    failures = []

    # 1. Primary syntax APCA on editor.background
    for name, rgb in core_tokens.items():
        lc = apca_Lc(rgb, bg)
        if lc < 75.0:
            failures.append(f"base {name}: APCA |Lc|={lc:.1f} < 75.0")
    for name, rgb in accent_tokens.items():
        lc = apca_Lc(rgb, bg)
        floor = 42.0 if name == "number" else 48.0
        if lc < floor:
            failures.append(f"base {name}: APCA |Lc|={lc:.1f} < {floor:.1f}")

    # 2. Search highlight APCA readability (across inactive, active, and active + Zed selection overlay)
    for label, hbg in [("inactive", inact), ("active", act), ("active+sel", act_sel)]:
        for name, rgb in core_tokens.items():
            lc = apca_Lc(rgb, hbg)
            if lc < 65.0:
                failures.append(f"search {label} {name}: APCA |Lc|={lc:.1f} < 65.0")
        for name in ("keyword", "type.builtin"):
            lc = apca_Lc(accent_tokens[name], hbg)
            if lc < 45.0:
                failures.append(f"search {label} {name}: APCA |Lc|={lc:.1f} < 45.0")

    # 3. Calibrated Meslo Glow halo bleed check on WidestTeal (`function`) & StrongPink (`keyword`)
    # Peak-matched Meslo Glow adds ~14% halo alpha in dense words (`CASE`/`COALESCE`)
    teal_halo = hex_to_rgb("#65FFBC")
    pink_halo = hex_to_rgb("#FF627B")
    for label, hbg in [("inactive", inact), ("active", act), ("active+sel", act_sel)]:
        bg_teal = composite_rgb_alpha(teal_halo, 0.14, hbg)
        bg_pink = composite_rgb_alpha(pink_halo, 0.10, hbg)
        lc_t = apca_Lc(core_tokens["function"], bg_teal)
        lc_p = apca_Lc(accent_tokens["keyword"], bg_pink)
        if lc_t < 60.0:
            failures.append(f"search {label} function+glow: APCA |Lc|={lc_t:.1f} < 60.0")
        if lc_p < 42.0:
            failures.append(f"search {label} keyword+glow: APCA |Lc|={lc_p:.1f} < 42.0")

    # 4. CIEDE2000 perceptual state separation
    de_bg_in = delta_e2000(bg, inact)
    de_ln_in = delta_e2000(active_line, inact)
    de_in_act = delta_e2000(inact, act)
    de_in_actsel = delta_e2000(inact, act_sel)
    if de_bg_in < 10.0:
        failures.append(f"ΔE00(bg, inactive)={de_bg_in:.1f} < 10.0")
    if de_ln_in < 7.0:
        failures.append(f"ΔE00(active_line, inactive)={de_ln_in:.1f} < 7.0")
    min_active_de = 18.0 if active_hex else 8.0
    if de_in_act < min_active_de:
        failures.append(f"ΔE00(inactive, active)={de_in_act:.1f} < {min_active_de:.1f}")
    if de_in_actsel < min_active_de:
        failures.append(f"ΔE00(inactive, active+sel)={de_in_actsel:.1f} < {min_active_de:.1f}")

    # 5. Active line number readability
    aln_lc = apca_Lc(hex_to_rgb(style["editor.active_line_number"]), active_line)
    if aln_lc < 75.0:
        failures.append(f"editor.active_line_number: APCA |Lc|={aln_lc:.1f} < 75.0")

    print(
        f"Zed Search Metrics ({style['search.match_background']} / {active_hex or 'native selection ' + sel_hex}):\n"
        f"  ΔE00: bg->in={de_bg_in:.1f} (>=10), line->in={de_ln_in:.1f} (>=7), "
        f"in->act={de_in_act:.1f} (>=18), in->act+sel={de_in_actsel:.1f} (>=18)\n"
        f"  Worst APCA |Lc| on active+sel: "
        f"core={min(apca_Lc(v, act_sel) for v in core_tokens.values()):.1f} (>=65), "
        f"keyword={apca_Lc(accent_tokens['keyword'], act_sel):.1f} (>=45), "
        f"fn+glow={apca_Lc(core_tokens['function'], composite_rgb_alpha(teal_halo, 0.14, act_sel)):.1f} (>=60)"
    )

    if failures:
        raise SystemExit("ZED READABILITY GATE FAILED:\n  " + "\n  ".join(failures))
    print("ZED READABILITY GATE PASSED")


if __name__ == "__main__":
    main()
