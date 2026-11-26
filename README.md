# Blade Runner for Zed

A neon-noir **Blade Runner** dark theme family for [Zed](https://zed.dev), shipping with both a zero-setup standard variant and a native GPU-tinted optical bloom variant (`Blade Runner (Glow)`) rendered through CoreText/GPUI—no CSS injections, no Electron overhead.

## Variants

- **`Blade Runner`** — Works out of the box with any font (including Zed's built-in `.ZedMono`, JetBrains Mono, Menlo, Meslo, etc.) using standard typographic weights and the full filament-lifted noir palette.
- **`Blade Runner (Glow)`** — Multi-tier optical neon bloom engineered for the included **Meslo Glow** font family on macOS, plus crisp OpenType `calt` auto-bolding for SQL keywords inside strings.

## How `Blade Runner (Glow)` Works

Zed renders text natively on the GPU and does not expose CSS `text-shadow` or custom shaders to themes. Instead, `Blade Runner (Glow)` pairs with **Meslo Glow** (`fonts/`, `6.25 MB` total, or reproducibly built from source in ~15 seconds):

- **Multi-tier `sbix` optical bloom:** CSS `font_weight` slots are mapped to distinct moat + Gaussian bloom profiles baked into single-channel alpha `sbix` glyph strikes (`LA` PNGs across 5 Retina sizes `24–48 ppem`), so GPUI automatically tints both the razor-sharp glyph core and its surrounding halo with each token's theme color:
  - `900` — Widest bloom (functions, methods, headings)
  - `100` — Crisp strong bloom (keywords, built-in types, numbers, builtins)
  - `300` — Balanced bloom (custom types, modules, namespaces)
  - `500` — Subtle bloom (escapes, regex, italic specials)
  - `600` — Tight shimmer (operators & brackets)
  - `400` / `700` — Crisp vector text, zero glow (variables, fields, comments, prose)
- **OpenType `calt` SQL auto-bolding (`weight: 200`):** Strings render in crisp vector outlines with an OpenType `GSUB` `calt` feature that subtly bolds standalone `ALL_CAPS` words (`SELECT`, `FROM`, `WHERE`, `BOOL_OR`) using contour-interpolated `~520` glyphs while leaving CamelCase (`AccountID`, `Invoice`) and single letters untouched.
- **Filament-lifted palette:** Glowing syntax tokens are peak-normalized with a calibrated white mix so glyph strokes read hot while their translucent halos dissolve smoothly into the `#141A28` midnight canvas.

> **Platform note:** `Blade Runner` works identically on macOS, Linux, and Windows. `Blade Runner (Glow)` (`sbix` optical bloom) is designed for **macOS** CoreText/GPUI.

## Installation

### Standard (`Blade Runner` — any OS, any font)

Install **Blade Runner** from Zed Extensions (`zed: extensions`)—or test locally via `zed: install dev extension`—and select **`Blade Runner`** as your theme.

### Enabling Neon Glow (`Blade Runner (Glow)` — macOS)

1. Install the 10 lean `Meslo Glow` `.ttf` files (`6.25 MB` total, Apache-2.0 derivative of [Meslo LG](https://github.com/andreberg/Meslo-Font)) into your macOS user Fonts folder:

   ```bash
   cp fonts/MesloGlow-*.ttf ~/Library/Fonts/
   ```

   *(Prefer building the fonts yourself instead of using pre-built binaries? See [Build Fonts From Source](#build-fonts-from-source) below.)*

2. Configure Zed (`settings.json`):

   ```json
   {
     "theme": {
       "mode": "dark",
       "dark": "Blade Runner (Glow)"
     },
     "buffer_font_family": "Meslo Glow",
     "buffer_font_size": 12.0,
     "buffer_line_height": {
       "custom": 1.5
     },
     "use_display_p3": true
   }
   ```

3. Fully quit (`Cmd+Q`) and reopen Zed once after installing the font so macOS CoreText loads all 10 weights.

## Build Fonts From Source (macOS)

Every `.ttf` in `fonts/` is reproducibly generated from upstream Apache-2.0 `Meslo LG v1.2.1` using the two auditable scripts in `scripts/` (`rasterize_gids.swift` + `build_meslo_glow.py`). Requires macOS Xcode Command Line Tools (`swiftc`) and [`uv`](https://docs.astral.sh/uv/):

```bash
curl -fsSL -o /tmp/MesloLG.zip \
  "https://github.com/andreberg/Meslo-Font/raw/master/dist/v1.2.1/Meslo%20LG%20v1.2.1.zip"
unzip -q -o /tmp/MesloLG.zip -d /tmp/meslo

uv run --with numpy --with scipy --with pillow --with fonttools \
  python3 scripts/build_meslo_glow.py "/tmp/meslo/Meslo LG v1.2.1" fonts/
```

## License

- Theme, scripts, and documentation: **MIT** (`LICENSE`)
- `Meslo Glow` font files: **Apache-2.0** (`LICENSE-MESLO`), derived from [Meslo LG](https://github.com/andreberg/Meslo-Font) by André Berg.
