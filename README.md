# Blade Runner for Zed

A neon-noir dark theme for [Zed](https://zed.dev), with optional neon glow typography on macOS — companion to [Blade Runner for Neovim, MacVim & Ghostty](https://github.com/alibi85/blade-runner.nvim).

![Blade Runner](assets/preview.png)

## Previews

### Git Diff

![Git Diff](assets/preview-diff.png)

### Markdown

![Markdown](assets/preview-markdown.png)

## Installation

1. Install and launch [Zed](https://zed.dev/download)
2. Open Extensions (<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd>)
3. Search for **Blade Runner** and click **Install**

## Optional Neon Glow (macOS)

The glow is built directly into the **Meslo Glow** font — no plugins, patches, or shaders required. Without it, Zed renders the crisp standard palette on macOS, Linux, and Windows.

1. Download [**Meslo Glow**](https://github.com/alibi85/meslo-glow/releases/latest/download/MesloGlow.zip) and install all twelve `.ttf` files (via Font Book or `~/Library/Fonts/`)
2. Restart Zed (<kbd>Cmd</kbd>+<kbd>Q</kbd>)
3. Open Settings (<kbd>Cmd</kbd>+<kbd>,</kbd>) → **Appearance → Buffer Font** → select **Meslo Glow**

## Syntax Palette

| Scope | No Glow | Glow | HEX |
| --- | :---: | :---: | --- |
| Background | <img src="assets/palette/background.svg" alt="Background #141A28" width="124" height="36"> | <img src="assets/palette/background.svg" alt="Background #141A28" width="124" height="36"> | `#141A28` |
| Function / Method | <img src="assets/palette/function.svg" alt="render() standard" width="124" height="36"> | <img src="assets/palette/function-glow.svg" alt="render() glow" width="124" height="36"> | `#72E7CC` |
| Keyword | <img src="assets/palette/keyword.svg" alt="return standard" width="124" height="36"> | <img src="assets/palette/keyword-glow.svg" alt="return glow" width="124" height="36"> | `#FF83A8` |
| Built-in Type | <img src="assets/palette/builtin.svg" alt="string standard" width="124" height="36"> | <img src="assets/palette/builtin-glow.svg" alt="string glow" width="124" height="36"> | `#FF876D` |
| Number | <img src="assets/palette/number.svg" alt="2019 standard" width="124" height="36"> | <img src="assets/palette/number-glow.svg" alt="2019 glow" width="124" height="36"> | `#FF5266` |
| Type / Interface | <img src="assets/palette/type.svg" alt="Replicant standard" width="124" height="36"> | <img src="assets/palette/type-glow.svg" alt="Replicant glow" width="124" height="36"> | `#FFD088` |
| String | <img src="assets/palette/string.svg" alt="SELECT id standard" width="124" height="36"> | <img src="assets/palette/string-glow.svg" alt="SELECT id glow" width="124" height="36"> | `#FCEEA8` |
| Attribute / Escape | <img src="assets/palette/attribute.svg" alt="@inline standard" width="124" height="36"> | <img src="assets/palette/attribute-glow.svg" alt="@inline glow" width="124" height="36"> | `#FEF998` |
| Operator / Bracket | <img src="assets/palette/operator.svg" alt=":= { } standard" width="124" height="36"> | <img src="assets/palette/operator-glow.svg" alt=":= { } glow" width="124" height="36"> | `#55A2FF` |
| Property / Field | <img src="assets/palette/property.svg" alt=".nexus" width="124" height="36"> | <img src="assets/palette/property.svg" alt=".nexus" width="124" height="36"> | `#AEE6FC` |
| Foreground / Var | <img src="assets/palette/foreground.svg" alt="deckard" width="124" height="36"> | <img src="assets/palette/foreground.svg" alt="deckard" width="124" height="36"> | `#E8EEF5` |
| Comment | <img src="assets/palette/comment.svg" alt="// replicant" width="124" height="36"> | <img src="assets/palette/comment.svg" alt="// replicant" width="124" height="36"> | `#606870` |
| Link Text | <img src="assets/palette/link-text.svg" alt="[docs]" width="124" height="36"> | <img src="assets/palette/link-text.svg" alt="[docs]" width="124" height="36"> | `#FF6090` |
| Link URI | <img src="assets/palette/link-uri.svg" alt="zed.dev" width="124" height="36"> | <img src="assets/palette/link-uri.svg" alt="zed.dev" width="124" height="36"> | `#20C8B0` |

&nbsp;

<p align="center">
  <img src="assets/footer.svg" alt="Blade Runner" width="600" height="68" /><br>
  <a href="LICENSE"><picture><source media="(prefers-color-scheme: light)" srcset="assets/badge-mit-light.png"><img src="assets/badge-mit.png" alt="Theme License: MIT" width="98" height="26" /></picture></a>&nbsp;<a href="https://github.com/alibi85/meslo-glow/blob/main/LICENSE"><picture><source media="(prefers-color-scheme: light)" srcset="assets/badge-apache-light.png"><img src="assets/badge-apache.png" alt="Meslo Glow License: Apache-2.0" width="182" height="26" /></picture></a>
</p>

<p align="center">
  <sub>Meslo Glow is derived from <a href="https://github.com/andreberg/Meslo-Font">Meslo LG</a> · Companion to <a href="https://github.com/alibi85/blade-runner.nvim">Blade Runner for Neovim, MacVim &amp; Ghostty</a></sub>
</p>
