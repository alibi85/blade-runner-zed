# Blade Runner for Zed

A neon-noir dark theme family for [Zed](https://zed.dev), crafted with optical `sbix` multi-tier neon bloom typography (**Meslo Glow**), exact-SQL OpenType `calt` auto-bolding, and full Zed UI & multi-language grammar coverage.

## Syntax Palette

Both variants share the same `#141A28` canvas and hex palette; `Blade Runner (Glow)` adds per-tier optical `sbix` bloom and SQL `calt` auto-bolding on top.

| Scope | Blade Runner | Blade Runner (Glow) | HEX | Glow Tier |
| --- | :---: | :---: | --- | --- |
| Background | <img src="assets/palette/background.png" alt="Background #141A28" width="156" height="34"> | <img src="assets/palette/background.png" alt="Background #141A28" width="156" height="34"> | `#141A28` | Canvas |
| Function / Method | <img src="assets/palette/function.png" alt="render() standard" width="156" height="34"> | <img src="assets/palette/function-glow.png" alt="render() glow" width="156" height="34"> | `#72E7CC` | `900` · Widest |
| Keyword | <img src="assets/palette/keyword.png" alt="return standard" width="156" height="34"> | <img src="assets/palette/keyword-glow.png" alt="return glow" width="156" height="34"> | `#FF83A8` | `100` · Strong |
| Built-in Type | <img src="assets/palette/builtin.png" alt="string standard" width="156" height="34"> | <img src="assets/palette/builtin-glow.png" alt="string glow" width="156" height="34"> | `#FF876D` | `100` · Strong |
| Number | <img src="assets/palette/number.png" alt="2049 standard" width="156" height="34"> | <img src="assets/palette/number-glow.png" alt="2049 glow" width="156" height="34"> | `#FF5266` | `100` · Strong |
| Type / Interface | <img src="assets/palette/type.png" alt="Replicant standard" width="156" height="34"> | <img src="assets/palette/type-glow.png" alt="Replicant glow" width="156" height="34"> | `#FFD088` | `300` · Balanced |
| String (SQL `calt`) | <img src="assets/palette/string.png" alt="SELECT id standard" width="156" height="34"> | <img src="assets/palette/string-glow.png" alt="SELECT id SQL calt" width="156" height="34"> | `#FCEEA8` | `200` · SQL `calt` |
| Attribute / Escape | <img src="assets/palette/attribute.png" alt="@inline standard" width="156" height="34"> | <img src="assets/palette/attribute-glow.png" alt="@inline glow" width="156" height="34"> | `#FEF998` | `500` · Subtle |
| Operator / Bracket | <img src="assets/palette/operator.png" alt=":= { } standard" width="156" height="34"> | <img src="assets/palette/operator-glow.png" alt=":= { } glow" width="156" height="34"> | `#55A2FF` | `600` · Shimmer |
| Property / Field | <img src="assets/palette/property.png" alt=".nexus" width="156" height="34"> | <img src="assets/palette/property.png" alt=".nexus" width="156" height="34"> | `#AEE6FC` | `400` · Crisp |
| Foreground / Var | <img src="assets/palette/foreground.png" alt="deckard" width="156" height="34"> | <img src="assets/palette/foreground.png" alt="deckard" width="156" height="34"> | `#E8EEF5` | `400` · Crisp |
| Comment | <img src="assets/palette/comment.png" alt="// replicant" width="156" height="34"> | <img src="assets/palette/comment.png" alt="// replicant" width="156" height="34"> | `#606870` | `400i` · Crisp |
| Link Text | <img src="assets/palette/link-text.png" alt="[docs]" width="156" height="34"> | <img src="assets/palette/link-text.png" alt="[docs]" width="156" height="34"> | `#FF6090` | `400` · Crisp |
| Link URI | <img src="assets/palette/link-uri.png" alt="zed.dev" width="156" height="34"> | <img src="assets/palette/link-uri.png" alt="zed.dev" width="156" height="34"> | `#20C8B0` | `400` · Crisp |

## Preview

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
- **Zero-glow vector core (4 faces):** `400` (`Regular`), `400i` (`Italic`), `700` (`Bold`), and `700i` (`BoldItalic`) remain 100% crisp vector outlines (with Apple AAT `morx`/`feat` proportional `fi`/`fl` ligatures stripped for strict monospace alignment), keeping standard body text razor-sharp.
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
