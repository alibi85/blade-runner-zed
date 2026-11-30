# Blade Runner for Zed

A neon-noir dark theme family for [Zed](https://zed.dev), crafted with optical `sbix` multi-tier neon bloom typography (**Meslo Glow**), exact-SQL OpenType `calt` auto-bolding, and full Zed UI & multi-language grammar coverage.

![Blade Runner (Glow) Preview](assets/preview.png)

### Git Diff

![Blade Runner (Glow) Diff Preview](assets/preview-diff.png)

### Markdown

![Blade Runner (Glow) Markdown Preview](assets/preview-markdown.png)

## Variants

- **`Blade Runner`** — Works out of the box with any font (including Zed's built-in `.ZedMono`, JetBrains Mono, Menlo, Meslo, etc.) using standard typographic weights and the full filament-lifted noir palette.
- **`Blade Runner (Glow)`** — Multi-tier optical neon bloom engineered for the included **Meslo Glow** font family on macOS, plus exact-keyword OpenType `calt` auto-bolding for SQL inside strings.

## How `Blade Runner (Glow)` Works

Zed renders text natively on the GPU and does not expose CSS `text-shadow` or custom shaders to themes. Instead, `Blade Runner (Glow)` pairs with **Meslo Glow** (`fonts/`, 12 faces, `7.29 MB` total, or reproducibly built from source in ~15 seconds):

- **Multi-tier `sbix` optical bloom (7 glow faces):** CSS `font_weight` + `font_style` slots map to distinct moat + Gaussian bloom profiles baked into single-channel alpha `sbix` glyph strikes (`LA` PNGs across 5 Retina sizes `24–48 ppem`), so GPUI automatically tints both the razor-sharp glyph core and its surrounding halo with each token's theme color:
  - `900` (`Black`) — Widest bloom (functions, methods, headings, CSS IDs)
  - `100` (`UltraLight`) — Crisp strong bloom (keywords, built-in types, numbers, builtins)
  - `300` (`Light`) — Balanced bloom (custom types, modules, namespaces, CSS classes)
  - `500` / `500i` (`Medium` / `MediumItalic`) — Subtle bloom (escapes, regex, inline code, attributes, special variables)
  - `600` / `600i` (`SemiBold` / `SemiBoldItalic`) — Tight shimmer (operators, brackets, italic emphasis)
- **Zero-glow vector core (4 faces — safe for standard themes):** `400` (`Regular`), `400i` (`Italic`), `700` (`Bold`), and `700i` (`BoldItalic`) remain 100% crisp zero-glow vector outlines (with Apple AAT `morx`/`feat` proportional `fi`/`fl` ligatures stripped for strict monospace alignment), so standard themes using `400`/`700` weights stay crisp and glow-free (themes that explicitly request `100`/`300`/`500`/`600`/`900` weights will inherit those glow slots while `Meslo Glow` is active).
- **Exact-SQL OpenType `GSUB calt` (`weight: 200`, `ExtraLight`):** Strings render in crisp vector outlines with a curated 188-keyword SQL dictionary (`SELECT`, `FROM`, `WHERE`, `JOIN`, `BOOL_OR`, `COALESCE`, `ORDER BY`, `RETURNING`, etc.) using contour-interpolated `~520` glyphs while leaving acronyms (`API`, `JSON`, `HTTP`, `UTC`, `ID`, `UUID`), CamelCase (`AccountID`), and string literals (`'PENDING'`) untouched.
- **Extended Unicode & full Zed UI parity:** All 7 `sbix` faces retain Meslo LG vector outlines for Latin-1 plus General Punctuation (`—`, `–`, `…`, `•`), Arrows (`→`, `←`, `⇒`), Math Operators (`≠`, `≤`, `≥`), and Box Drawing; the theme covers all 187 Zed UI tokens (minimap, panels, Git diff hunks, Vim/Helix badges, debugger, 8-player collaboration, monotonic terminal ANSI) and 84 syntax captures audited across 18 built-in Zed languages, including subtle translucent `background_color` accents on Markdown inline code, regexes, and diffs.

> **Platform note:** `Blade Runner` works identically on macOS, Linux, and Windows. `Blade Runner (Glow)` (`sbix` optical bloom) is designed for **macOS** CoreText/GPUI.

## Installation

### Standard (`Blade Runner` — any OS, any font)

Install **Blade Runner** from Zed Extensions (`zed: extensions`)—or test locally via `zed: install dev extension`—and select **`Blade Runner`** as your theme.

### Enabling Neon Glow (`Blade Runner (Glow)` — macOS)

1. Install the 12 lean `Meslo Glow` `.ttf` files (`7.29 MB` total, Apache-2.0 derivative of [Meslo LG](https://github.com/andreberg/Meslo-Font)) into your macOS user Fonts folder:

   ```bash
   cp fonts/MesloGlow-*.ttf ~/Library/Fonts/
   ```

   *(Prefer building the fonts yourself instead of using pre-built binaries? See [Build Fonts From Source](#build-fonts-from-source-macos) below.)*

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

3. Fully quit (`Cmd+Q`) and reopen Zed once after installing the font so macOS CoreText loads all 12 faces.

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
