# Blade Runner for Zed

A neon-noir dark theme for [Zed](https://zed.dev), with a standard variant and an optional macOS glow variant.

## Syntax Palette

| Scope | Blade Runner | Blade Runner (Glow) | HEX | Effect |
| --- | :---: | :---: | --- | --- |
| Background | <img src="assets/palette/background.png" alt="Background #141A28" width="156" height="34"> | <img src="assets/palette/background.png" alt="Background #141A28" width="156" height="34"> | `#141A28` | Canvas |
| Function / Method | <img src="assets/palette/function.png" alt="render() standard" width="156" height="34"> | <img src="assets/palette/function-glow.png" alt="render() glow" width="156" height="34"> | `#72E7CC` | Widest glow |
| Keyword | <img src="assets/palette/keyword.png" alt="return standard" width="156" height="34"> | <img src="assets/palette/keyword-glow.png" alt="return glow" width="156" height="34"> | `#FF83A8` | Strong glow |
| Built-in Type | <img src="assets/palette/builtin.png" alt="string standard" width="156" height="34"> | <img src="assets/palette/builtin-glow.png" alt="string glow" width="156" height="34"> | `#FF876D` | Strong glow |
| Number | <img src="assets/palette/number.png" alt="2049 standard" width="156" height="34"> | <img src="assets/palette/number-glow.png" alt="2049 glow" width="156" height="34"> | `#FF5266` | Strong glow |
| Type / Interface | <img src="assets/palette/type.png" alt="Replicant standard" width="156" height="34"> | <img src="assets/palette/type-glow.png" alt="Replicant glow" width="156" height="34"> | `#FFD088` | Balanced glow |
| String | <img src="assets/palette/string.png" alt="SELECT id standard" width="156" height="34"> | <img src="assets/palette/string-glow.png" alt="SELECT id SQL bold" width="156" height="34"> | `#FCEEA8` | SQL bold |
| Attribute / Escape | <img src="assets/palette/attribute.png" alt="@inline standard" width="156" height="34"> | <img src="assets/palette/attribute-glow.png" alt="@inline glow" width="156" height="34"> | `#FEF998` | Subtle glow |
| Operator / Bracket | <img src="assets/palette/operator.png" alt=":= { } standard" width="156" height="34"> | <img src="assets/palette/operator-glow.png" alt=":= { } glow" width="156" height="34"> | `#55A2FF` | Shimmer |
| Property / Field | <img src="assets/palette/property.png" alt=".nexus" width="156" height="34"> | <img src="assets/palette/property.png" alt=".nexus" width="156" height="34"> | `#AEE6FC` | Crisp |
| Foreground / Var | <img src="assets/palette/foreground.png" alt="deckard" width="156" height="34"> | <img src="assets/palette/foreground.png" alt="deckard" width="156" height="34"> | `#E8EEF5` | Crisp |
| Comment | <img src="assets/palette/comment.png" alt="// replicant" width="156" height="34"> | <img src="assets/palette/comment.png" alt="// replicant" width="156" height="34"> | `#606870` | Crisp italic |
| Link Text | <img src="assets/palette/link-text.png" alt="[docs]" width="156" height="34"> | <img src="assets/palette/link-text.png" alt="[docs]" width="156" height="34"> | `#FF6090` | Crisp |
| Link URI | <img src="assets/palette/link-uri.png" alt="zed.dev" width="156" height="34"> | <img src="assets/palette/link-uri.png" alt="zed.dev" width="156" height="34"> | `#20C8B0` | Crisp |

## Preview

![Blade Runner (Glow)](assets/preview.png)

### Git Diff

![Git Diff](assets/preview-diff.png)

### Markdown

![Markdown](assets/preview-markdown.png)

## Installation

### `Blade Runner`

Install **Blade Runner** from Zed Extensions (`zed: extensions`) and select **`Blade Runner`**. Works on macOS, Linux, and Windows with any font.

### `Blade Runner (Glow)` (macOS)

1. Install the included **Meslo Glow** fonts:

   ```bash
   cp fonts/MesloGlow-*.ttf ~/Library/Fonts/
   ```

2. Update `settings.json`:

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

3. Restart Zed (`Cmd+Q`) so macOS loads the font.

<details>
<summary>Build Meslo Glow from source (macOS)</summary>

Requires Xcode Command Line Tools (`swiftc`) and [`uv`](https://docs.astral.sh/uv/):

```bash
curl -fsSL -o /tmp/MesloLG.zip \
  "https://github.com/andreberg/Meslo-Font/raw/master/dist/v1.2.1/Meslo%20LG%20v1.2.1.zip"
unzip -q -o /tmp/MesloLG.zip -d /tmp/meslo

uv run --with numpy --with scipy --with pillow --with fonttools \
  python3 scripts/build_meslo_glow.py "/tmp/meslo/Meslo LG v1.2.1" fonts/
```

</details>

## License

- Theme and scripts: [MIT](LICENSE)
- `Meslo Glow` fonts: [Apache-2.0](LICENSE-MESLO), derived from [Meslo LG](https://github.com/andreberg/Meslo-Font)
