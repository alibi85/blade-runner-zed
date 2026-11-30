# Blade Runner for Zed

A neon-noir dark theme for [Zed](https://zed.dev), with optional neon glow typography on macOS.

## Syntax Palette

| Scope | Any Font | Meslo Glow | HEX |
| --- | :---: | :---: | --- |
| Background | <img src="assets/palette/background.png" alt="Background #141A28" width="156" height="34"> | <img src="assets/palette/background.png" alt="Background #141A28" width="156" height="34"> | `#141A28` |
| Function / Method | <img src="assets/palette/function.png" alt="render() standard" width="156" height="34"> | <img src="assets/palette/function-glow.png" alt="render() glow" width="156" height="34"> | `#72E7CC` |
| Keyword | <img src="assets/palette/keyword.png" alt="return standard" width="156" height="34"> | <img src="assets/palette/keyword-glow.png" alt="return glow" width="156" height="34"> | `#FF83A8` |
| Built-in Type | <img src="assets/palette/builtin.png" alt="string standard" width="156" height="34"> | <img src="assets/palette/builtin-glow.png" alt="string glow" width="156" height="34"> | `#FF876D` |
| Number | <img src="assets/palette/number.png" alt="2019 standard" width="156" height="34"> | <img src="assets/palette/number-glow.png" alt="2049 glow" width="156" height="34"> | `#FF5266` |
| Type / Interface | <img src="assets/palette/type.png" alt="Replicant standard" width="156" height="34"> | <img src="assets/palette/type-glow.png" alt="Replicant glow" width="156" height="34"> | `#FFD088` |
| String | <img src="assets/palette/string.png" alt="SELECT id standard" width="156" height="34"> | <img src="assets/palette/string-glow.png" alt="SELECT id glow" width="156" height="34"> | `#FCEEA8` |
| Attribute / Escape | <img src="assets/palette/attribute.png" alt="@inline standard" width="156" height="34"> | <img src="assets/palette/attribute-glow.png" alt="@inline glow" width="156" height="34"> | `#FEF998` |
| Operator / Bracket | <img src="assets/palette/operator.png" alt=":= { } standard" width="156" height="34"> | <img src="assets/palette/operator-glow.png" alt=":= { } glow" width="156" height="34"> | `#55A2FF` |
| Property / Field | <img src="assets/palette/property.png" alt=".nexus" width="156" height="34"> | <img src="assets/palette/property.png" alt=".nexus" width="156" height="34"> | `#AEE6FC` |
| Foreground / Var | <img src="assets/palette/foreground.png" alt="deckard" width="156" height="34"> | <img src="assets/palette/foreground.png" alt="deckard" width="156" height="34"> | `#E8EEF5` |
| Comment | <img src="assets/palette/comment.png" alt="// replicant" width="156" height="34"> | <img src="assets/palette/comment.png" alt="// replicant" width="156" height="34"> | `#606870` |
| Link Text | <img src="assets/palette/link-text.png" alt="[docs]" width="156" height="34"> | <img src="assets/palette/link-text.png" alt="[docs]" width="156" height="34"> | `#FF6090` |
| Link URI | <img src="assets/palette/link-uri.png" alt="zed.dev" width="156" height="34"> | <img src="assets/palette/link-uri.png" alt="zed.dev" width="156" height="34"> | `#20C8B0` |

## Preview

![Blade Runner](assets/preview.png)

### Git Diff

![Git Diff](assets/preview-diff.png)

### Markdown

![Markdown](assets/preview-markdown.png)

## Installation

1. Install and launch [Zed](https://zed.dev/download)
2. Open Extensions (<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd>)
3. Search for **Blade Runner** and click **Install**

## How do I enable the glow seen in the screenshot? (macOS)

The glow is built directly into the **Meslo Glow** font—no plugins, patches, or shaders required.

4. Download [**Meslo Glow**](https://github.com/alibi85/blade-runner-zed/releases/latest/download/MesloGlow.zip) and install all 12 `.ttf` files (via Font Book or `~/Library/Fonts/`)
5. Restart Zed (<kbd>Cmd</kbd>+<kbd>Q</kbd>)
6. Open Settings (<kbd>Cmd</kbd>+<kbd>,</kbd>) → **Appearance → Buffer Font** → select **Meslo Glow**

&nbsp;

<p align="center">
  <img src="assets/footer.svg" alt="Blade Runner" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/static/v1.svg?style=for-the-badge&label=Theme&message=MIT&colorA=1B2335&colorB=72E7CC" alt="Theme License: MIT" /></a>
  <a href="LICENSE-MESLO"><img src="https://img.shields.io/static/v1.svg?style=for-the-badge&label=Meslo%20Glow&message=Apache-2.0&colorA=1B2335&colorB=FF83A8" alt="Meslo Glow License: Apache-2.0" /></a>
</p>

<p align="center">
  <sub>Meslo Glow is derived from <a href="https://github.com/andreberg/Meslo-Font">Meslo LG</a></sub>
</p>

<details>
<summary><sub>Building Meslo Glow from source (optional, macOS)</sub></summary>

Requires Xcode Command Line Tools (`swiftc`) and [`uv`](https://docs.astral.sh/uv/):

```bash
curl -fsSL -o /tmp/MesloLG.zip \
  "https://github.com/andreberg/Meslo-Font/raw/master/dist/v1.2.1/Meslo%20LG%20v1.2.1.zip"
unzip -q -o /tmp/MesloLG.zip -d /tmp/meslo

uv run --with numpy --with scipy --with pillow --with fonttools \
  python3 scripts/build_meslo_glow.py "/tmp/meslo/Meslo LG v1.2.1" fonts/
```

</details>
