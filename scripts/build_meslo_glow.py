#!/usr/bin/env python3
"""
Build the lean 10-face Meslo Glow font family for Zed (macOS CoreText + GPUI).

- Vector base faces (full Unicode): Regular (400), Italic (400i), Bold (700)
- String face (full Unicode + OpenType GSUB calt ALL-CAPS auto-bolding at ~520):
    ExtraLight (CSS 200, usWeightClass=150)
- Multi-tier sbix neon glow faces (Latin-1 subsetted + 5-strike LA PNGs):
    UltraLight (CSS 100, usWeightClass=50)  - strong crisp bloom (keywords, builtins, numbers)
    Light      (CSS 300, usWeightClass=300) - balanced bloom (custom types & modules)
    Medium     (CSS 500, usWeightClass=500) - subtle bloom (escapes, regex)
    MediumItalic (CSS 500i)                 - subtle italic bloom (special variables)
    SemiBold   (CSS 600, usWeightClass=600) - tight shimmer (operators & brackets)
    Black      (CSS 900, usWeightClass=900) - widest prominent bloom (functions & methods)

Run with:
    uv run --with numpy --with scipy --with pillow --with fonttools \\
        python3 scripts/build_meslo_glow.py <meslo_dir> <out_dir>
"""
import array
import copy
import io
import math
import pathlib
import string
import struct
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables.sbixGlyph import Glyph as SbixGlyph
from fontTools.ttLib.tables.sbixStrike import Strike

FAMILY = "Meslo Glow"
VERSION = "1.000"
STRIKES = [24, 28, 32, 36, 48]
SQL_BOLD_T = 0.40


def set_names(font: TTFont, family: str, subfamily: str, ps_name: str, weight: int, is_italic: bool = False):
    name_tbl = font["name"]
    full_name = family if subfamily == "Regular" else f"{family} {subfamily}"
    updates = {
        1: family,
        2: subfamily,
        3: f"{VERSION};GLOW;{ps_name}",
        4: full_name,
        5: f"Version {VERSION}",
        6: ps_name,
        16: family,
        17: subfamily,
    }
    name_tbl.names = [n for n in name_tbl.names if n.nameID not in updates]
    for nid, val in updates.items():
        name_tbl.setName(val, nid, 3, 1, 0x409)
        name_tbl.setName(val, nid, 1, 0, 0)

    os2 = font["OS/2"]
    os2.usWeightClass = weight
    head = font["head"]
    if is_italic:
        os2.fsSelection = (os2.fsSelection & ~0x40) | 0x01
        head.macStyle |= 0x02
    else:
        os2.fsSelection &= ~0x01
        head.macStyle &= ~0x02

    if weight == 700:
        os2.fsSelection = (os2.fsSelection & ~0x40) | 0x20
        head.macStyle |= 0x01
    elif weight == 400 and not is_italic:
        os2.fsSelection = (os2.fsSelection & ~0x21) | 0x40
        head.macStyle &= ~0x03
    else:
        os2.fsSelection &= ~0x60
        head.macStyle &= ~0x01

    for drop in ("DSIG", "meta"):
        if drop in font:
            del font[drop]


def expand_glyf_bbox(font, glyf_tbl, hmtx_tbl, gn: str, pad_u: int):
    g = glyf_tbl[gn]
    g.recalcBounds(glyf_tbl)
    if g.numberOfContours == 0:
        return 0, 0
    if g.isComposite():
        gs = font.getGlyphSet()
        pen = TTGlyphPen(gs)
        gs[gn].draw(pen)
        g = pen.glyph()
        glyf_tbl[gn] = g
        g.recalcBounds(glyf_tbl)

    upm = font["head"].unitsPerEm
    mult = max(2, (pad_u + max(abs(g.xMin), abs(g.yMin)) + upm - 1) // upm)
    new_xmin = -mult * upm
    new_ymin = -mult * upm
    new_xmax = max(g.xMax + pad_u, (mult + 1) * upm)
    new_ymax = max(g.yMax + pad_u, (mult + 1) * upm)

    coords = list(g.coordinates)
    flags = list(g.flags)
    end_pts = list(g.endPtsOfContours)

    coords.append((new_xmin, new_ymin))
    flags.append(1)
    end_pts.append(len(coords) - 1)

    coords.append((new_xmax, new_ymax))
    flags.append(1)
    end_pts.append(len(coords) - 1)

    g.coordinates = GlyphCoordinates(coords)
    g.flags = array.array("B", flags)
    g.endPtsOfContours = end_pts
    g.numberOfContours = len(end_pts)
    g.program = ttProgram.Program()
    g.recalcBounds(glyf_tbl)

    adv, _ = hmtx_tbl[gn]
    hmtx_tbl[gn] = (adv, g.xMin)
    return g.xMin, g.yMin


def make_la_glow_png(px_bytes: bytes, cw: int, ch: int, ox: int, oy: int, ppem: int,
                     moat_r: float, moat_k: float, outer_r: float, outer_gain: float):
    core = np.frombuffer(px_bytes, dtype=np.uint8).reshape((ch, cw)).astype(np.float32) / 255.0
    if core.max() == 0.0:
        return None

    cloud = np.clip(gaussian_filter(core, sigma=ppem * outer_r, mode="constant", cval=0.0) * outer_gain, 0.0, 1.0)
    if moat_k > 0.0:
        moat = np.clip(gaussian_filter(core, sigma=ppem * moat_r, mode="constant", cval=0.0) * moat_k, 0.0, 1.0)
        halo = cloud * (1.0 - moat)
    else:
        halo = cloud

    alpha_u8 = np.round(np.clip(core + halo * (1.0 - core), 0.0, 1.0) * 255.0).astype(np.uint8)
    ys, xs = np.nonzero(alpha_u8)
    if len(ys) == 0:
        return None
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    cropped = alpha_u8[y0:y1, x0:x1]
    h, w = cropped.shape

    la = np.empty((h, w, 2), dtype=np.uint8)
    la[:, :, 0] = 255
    la[:, :, 1] = cropped
    buf = io.BytesIO()
    Image.fromarray(la, "LA").save(buf, format="PNG", optimize=True, compress_level=9)

    bl_x = x0 - ox
    bl_y = oy - y1
    return buf.getvalue(), bl_x, bl_y, w, h


def load_raster_blob(bin_path: pathlib.Path, src_font: TTFont):
    raw = bin_path.read_bytes()
    src_order = src_font.getGlyphOrder()
    pos = 0
    num_strikes, num_gids = struct.unpack_from("<II", raw, pos)
    pos += 8
    strikes_by_name = {}
    all_names = set()
    for _ in range(num_strikes):
        (ppem,) = struct.unpack_from("<I", raw, pos)
        pos += 4
        gmap = {}
        for _ in range(num_gids):
            gid, cw, ch, ox, oy = struct.unpack_from("<Iiiii", raw, pos)
            pos += 20
            px = raw[pos:pos + cw * ch]
            pos += cw * ch
            gname = src_order[gid]
            gmap[gname] = (cw, ch, ox, oy, px)
            all_names.add(gname)
        strikes_by_name[ppem] = gmap
    return strikes_by_name, sorted(all_names)


def subset_latin(font: TTFont, keep_gnames: list[str]):
    opts = Options()
    opts.notdef_outline = True
    opts.name_IDs = ["*"]
    opts.name_legacy = True
    opts.name_languages = ["*"]
    opts.layout_features = ["*"]
    opts.hinting = False
    sub = Subsetter(options=opts)
    sub.populate(unicodes=list(range(0x0020, 0x0100)), glyphs=keep_gnames)
    sub.subset(font)


def build_sbix_weight(src_ttf: pathlib.Path, strikes_by_name: dict, target_gnames: list[str],
                      out_ttf: pathlib.Path, subfamily: str, ps_name: str, weight: int,
                      moat_r: float, moat_k: float, outer_r: float, outer_gain: float,
                      pad_u: int, is_italic: bool = False):
    font = TTFont(src_ttf)
    subset_latin(font, target_gnames)
    set_names(font, FAMILY, subfamily, ps_name, weight, is_italic=is_italic)

    upm = font["head"].unitsPerEm
    glyph_order = font.getGlyphOrder()
    glyf_tbl = font["glyf"]
    hmtx_tbl = font["hmtx"]
    target_set = set(target_gnames) & set(glyph_order)

    expanded_min = {}
    for gn in target_set:
        expanded_min[gn] = expand_glyf_bbox(font, glyf_tbl, hmtx_tbl, gn, pad_u)

    sbix = newTable("sbix")
    sbix.version = 1
    sbix.flags = 1

    for ppem in STRIKES:
        gmap = strikes_by_name[ppem]
        strike = Strike()
        strike.ppem = ppem
        strike.resolution = 72
        strike.glyphs = {}

        for gn in glyph_order:
            sg = SbixGlyph(gn)
            if gn in target_set:
                cw, ch, ox, oy, px = gmap[gn]
                res = make_la_glow_png(px, cw, ch, ox, oy, ppem, moat_r, moat_k, outer_r, outer_gain)
                if res is not None:
                    png_bytes, bl_x, bl_y, _, _ = res
                    g_xmin_u, g_ymin_u = expanded_min[gn]
                    g_xmin_px = round(g_xmin_u * ppem / upm)
                    g_ymin_px = round(g_ymin_u * ppem / upm)
                    sg.originOffsetX = int(bl_x - g_xmin_px)
                    sg.originOffsetY = int(bl_y - g_ymin_px)
                    sg.graphicType = "png "
                    sg.imageData = png_bytes
            strike.glyphs[gn] = sg
        sbix.strikes[ppem] = strike

    font["sbix"] = sbix
    font.save(out_ttf)
    print(f"Saved glow   {out_ttf.name:28s} (usWeight={weight:3d}, {out_ttf.stat().st_size / 1024:6.1f} KB)")


def split_contours(glyph):
    coords = list(glyph.coordinates)
    flags = [f & 1 for f in glyph.flags]
    contours = []
    start = 0
    for end in glyph.endPtsOfContours:
        contours.append((coords[start:end + 1], flags[start:end + 1]))
        start = end + 1
    return contours


def join_contours(glyph_template, contours):
    g = copy.deepcopy(glyph_template)
    coords, flags, ends = [], [], []
    for c_pts, c_fl in contours:
        coords.extend((round(x), round(y)) for x, y in c_pts)
        flags.extend(c_fl)
        ends.append(len(coords) - 1)
    g.coordinates = GlyphCoordinates(coords)
    g.flags = array.array("B", flags)
    g.endPtsOfContours = ends
    g.numberOfContours = len(ends)
    g.program = ttProgram.Program()
    return g


def align_contour(c_reg, c_bld):
    pts_r, fl_r = c_reg
    pts_b, fl_b = c_bld
    n = len(pts_r)
    assert len(pts_b) == n
    best_dist = float("inf")
    best_rot = None
    for shift in range(n):
        rb_fl = fl_b[shift:] + fl_b[:shift]
        if rb_fl != fl_r:
            continue
        rb_pts = pts_b[shift:] + pts_b[:shift]
        dist = sum((ax - bx) ** 2 + (ay - by) ** 2 for (ax, ay), (bx, by) in zip(pts_r, rb_pts))
        if dist < best_dist:
            best_dist = dist
            best_rot = (rb_pts, rb_fl)
    assert best_rot is not None
    return best_rot


def expand_implicit_oncurves(pts, fl):
    out_p, out_f = [], []
    n = len(pts)
    for i in range(n):
        out_p.append(pts[i])
        out_f.append(fl[i])
        nxt = (i + 1) % n
        if fl[i] == 0 and fl[nxt] == 0:
            out_p.append(((pts[i][0] + pts[nxt][0]) / 2.0, (pts[i][1] + pts[nxt][1]) / 2.0))
            out_f.append(1)
    return out_p, out_f


def subdivide_quad_run(pts, fl):
    ep, ef = expand_implicit_oncurves(pts, fl)
    out_p, out_f = [], []
    n = len(ep)
    i = 0
    while i < n:
        if ef[i] == 1 and ef[(i + 1) % n] == 0 and ef[(i + 2) % n] == 1:
            p0, p1, p2 = ep[i], ep[(i + 1) % n], ep[(i + 2) % n]
            q0 = ((p0[0] + p1[0]) / 2.0, (p0[1] + p1[1]) / 2.0)
            q1 = ((p1[0] + p2[0]) / 2.0, (p1[1] + p2[1]) / 2.0)
            mid = ((q0[0] + q1[0]) / 2.0, (q0[1] + q1[1]) / 2.0)
            out_p.extend([p0, q0, mid, q1])
            out_f.extend([1, 0, 1, 0])
            i += 2
        else:
            out_p.append(ep[i])
            out_f.append(ef[i])
            i += 1
    return out_p, out_f


def interpolate_glyph(fr, fb, ch, t):
    gr, gb = fr["glyf"][ch], fb["glyf"][ch]
    cr, cb = split_contours(gr), split_contours(gb)
    assert len(cr) == len(cb)
    out_contours = []
    for (pr, fr_), (pb, fb_) in zip(cr, cb):
        if len(pr) != len(pb):
            epr, efr = expand_implicit_oncurves(pr, fr_)
            epb, efb = expand_implicit_oncurves(pb, fb_)
            if len(epr) == len(epb):
                pr, fr_, pb, fb_ = epr, efr, epb, efb
            else:
                spb, sfb = subdivide_quad_run(pb, fb_)
                assert len(epr) == len(spb)
                pr, fr_, pb, fb_ = epr, efr, spb, sfb
        pb_al, _ = align_contour((pr, fr_), (pb, fb_))
        max_d = max(math.hypot(ax - bx, ay - by) for (ax, ay), (bx, by) in zip(pr, pb_al))
        assert max_d < 350, f"Unexpected alignment delta on {ch}: {max_d:.1f}"
        interp_pts = [(ax + (bx - ax) * t, ay + (by - ay) * t) for (ax, ay), (bx, by) in zip(pr, pb_al)]
        out_contours.append((interp_pts, fr_))
    return join_contours(gr, out_contours)


def build_vector_weight(src_ttf: pathlib.Path, out_ttf: pathlib.Path,
                        subfamily: str, ps_name: str, weight: int, is_italic: bool = False):
    font = TTFont(src_ttf)
    set_names(font, FAMILY, subfamily, ps_name, weight, is_italic=is_italic)
    font.save(out_ttf)
    print(f"Saved vector {out_ttf.name:28s} (usWeight={weight:3d}, {out_ttf.stat().st_size / 1024:6.1f} KB)")


def build_caps_bold_string_weight(src_reg: pathlib.Path, src_bold: pathlib.Path, out_ttf: pathlib.Path,
                                  subfamily: str, ps_name: str, weight: int):
    font = TTFont(src_reg)
    f_bld = TTFont(src_bold)
    for tbl in ("morx", "feat", "hdmx"):
        if tbl in font:
            del font[tbl]

    glyph_order = list(font.getGlyphOrder())
    glyf_r = font["glyf"]
    hmtx_r = font["hmtx"]
    hmtx_b = f_bld["hmtx"]
    uppers = list(string.ascii_uppercase)
    lowers = list(string.ascii_lowercase)

    for ch in uppers + ["underscore"]:
        g_i = interpolate_glyph(font, f_bld, ch, SQL_BOLD_T)
        b_name = f"{ch}.bold"
        glyph_order.append(b_name)
        glyf_r[b_name] = g_i
        adv_r, lsb_r = hmtx_r[ch]
        _, lsb_b = hmtx_b[ch]
        hmtx_r[b_name] = (adv_r, round(lsb_r + (lsb_b - lsb_r) * SQL_BOLD_T))
        if ch != "underscore":
            m_name = f"{ch}.m"
            glyph_order.append(m_name)
            glyf_r[m_name] = copy.deepcopy(glyf_r[ch])
            hmtx_r[m_name] = hmtx_r[ch]

    font.setGlyphOrder(glyph_order)
    fea = f"""
languagesystem DFLT dflt;
languagesystem latn dflt;

@U = [{' '.join(uppers)}];
@B = [{' '.join(ch + '.bold' for ch in uppers)}];
@M = [{' '.join(ch + '.m' for ch in uppers)}];
@L = [{' '.join(lowers)}];

lookup poison_left {{
    sub [@L @M] @U' by @M;
}} poison_left;

lookup poison_right {{
    rsub @U' [@L @M] by @M;
}} poison_right;

lookup promote_bold {{
    sub @B @U' by @B;
    sub @U' @U by @B;
}} promote_bold;

lookup bold_underscore {{
    sub @B underscore' @B by underscore.bold;
}} bold_underscore;

feature calt {{
    lookup poison_left;
    lookup poison_right;
    lookup promote_bold;
    lookup bold_underscore;
}} calt;
"""
    addOpenTypeFeaturesFromString(font, fea)
    set_names(font, FAMILY, subfamily, ps_name, weight, is_italic=False)
    font.save(out_ttf)
    print(f"Saved calt   {out_ttf.name:28s} (usWeight={weight:3d}, {out_ttf.stat().st_size / 1024:6.1f} KB)")


def main():
    if len(sys.argv) != 3:
        print("Usage: build_meslo_glow.py <src_meslo_dir> <out_fonts_dir>")
        sys.exit(1)

    src_dir = pathlib.Path(sys.argv[1]).resolve()
    out_dir = pathlib.Path(sys.argv[2]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    src_reg = src_dir / "MesloLGS-Regular.ttf"
    src_it = src_dir / "MesloLGS-Italic.ttf"
    src_bld = src_dir / "MesloLGS-Bold.ttf"
    swift_src = pathlib.Path(__file__).resolve().parent / "rasterize_gids.swift"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        rast_bin = tmp_dir / "rasterize_gids"
        subprocess.run(["swiftc", "-O", str(swift_src), "-o", str(rast_bin)], check=True)

        ppem_arg = ",".join(str(p) for p in STRIKES)
        blob_reg = tmp_dir / "reg.bin"
        blob_it = tmp_dir / "it.bin"
        subprocess.run([str(rast_bin), str(src_reg), str(blob_reg), ppem_arg], check=True)
        subprocess.run([str(rast_bin), str(src_it), str(blob_it), ppem_arg], check=True)

        strikes_reg, gnames_reg = load_raster_blob(blob_reg, TTFont(src_reg))
        strikes_it, gnames_it = load_raster_blob(blob_it, TTFont(src_it))

        build_vector_weight(src_reg, out_dir / "MesloGlow-Regular.ttf", "Regular", "MesloGlow-Regular", 400, False)
        build_vector_weight(src_it,  out_dir / "MesloGlow-Italic.ttf",  "Italic",  "MesloGlow-Italic",  400, True)
        build_vector_weight(src_bld, out_dir / "MesloGlow-Bold.ttf",    "Bold",    "MesloGlow-Bold",    700, False)

        build_caps_bold_string_weight(
            src_reg, src_bld, out_dir / "MesloGlow-ExtraLight.ttf",
            "ExtraLight", "MesloGlow-ExtraLight", 150,
        )

        build_sbix_weight(
            src_reg, strikes_reg, gnames_reg, out_dir / "MesloGlow-UltraLight.ttf",
            "UltraLight", "MesloGlow-UltraLight", 50,
            moat_r=0.085, moat_k=2.50, outer_r=0.460, outer_gain=1.150, pad_u=3000, is_italic=False,
        )
        build_sbix_weight(
            src_reg, strikes_reg, gnames_reg, out_dir / "MesloGlow-Light.ttf",
            "Light", "MesloGlow-Light", 300,
            moat_r=0.080, moat_k=2.95, outer_r=0.420, outer_gain=0.950, pad_u=2800, is_italic=False,
        )
        build_sbix_weight(
            src_reg, strikes_reg, gnames_reg, out_dir / "MesloGlow-Medium.ttf",
            "Medium", "MesloGlow-Medium", 500,
            moat_r=0.075, moat_k=2.80, outer_r=0.380, outer_gain=0.760, pad_u=2600, is_italic=False,
        )
        build_sbix_weight(
            src_it, strikes_it, gnames_it, out_dir / "MesloGlow-MediumItalic.ttf",
            "Medium Italic", "MesloGlow-MediumItalic", 500,
            moat_r=0.075, moat_k=2.80, outer_r=0.380, outer_gain=0.760, pad_u=2600, is_italic=True,
        )
        build_sbix_weight(
            src_reg, strikes_reg, gnames_reg, out_dir / "MesloGlow-SemiBold.ttf",
            "SemiBold", "MesloGlow-SemiBold", 600,
            moat_r=0.060, moat_k=1.80, outer_r=0.240, outer_gain=0.360, pad_u=1650, is_italic=False,
        )
        build_sbix_weight(
            src_reg, strikes_reg, gnames_reg, out_dir / "MesloGlow-Black.ttf",
            "Black", "MesloGlow-Black", 900,
            moat_r=0.070, moat_k=1.95, outer_r=0.500, outer_gain=1.650, pad_u=3600, is_italic=False,
        )

    total = sum(p.stat().st_size for p in out_dir.glob("MesloGlow-*.ttf"))
    print(f"\nTotal across 10 faces: {total / (1024 * 1024):.2f} MB")


if __name__ == "__main__":
    main()
