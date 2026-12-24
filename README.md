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

1. Download [**Meslo Glow**](https://github.com/alibi85/meslo-glow/releases/latest/download/MesloGlow.zip) and install all 17 `.ttf` files (via Font Book or `~/Library/Fonts/`)
2. Restart Zed (<kbd>Cmd</kbd>+<kbd>Q</kbd>)
3. Open Settings (<kbd>Cmd</kbd>+<kbd>,</kbd>) → **Appearance → Buffer Font** → select **Meslo Glow**

## Syntax Palette

| Scope | No Glow / Glow | HEX |
| --- | :---: | --- |
| Background | <img src="assets/palette/background.svg" alt="Background #141A28" width="198" height="32"> | `#141A28` |
| Function / Method | <img src="assets/palette/function.svg" alt="render() no glow vs glow" width="198" height="32"> | `#72E7CC` |
| Keyword | <img src="assets/palette/keyword.svg" alt="return no glow vs glow" width="198" height="32"> | `#FF83A8` |
| Built-in Type | <img src="assets/palette/builtin.svg" alt="string no glow vs glow" width="198" height="32"> | `#FF876D` |
| Number | <img src="assets/palette/number.svg" alt="2019 no glow vs glow" width="198" height="32"> | `#FF5266` |
| Type / Interface | <img src="assets/palette/type.svg" alt="Tyrell no glow vs glow" width="198" height="32"> | `#FFD088` |
| String | <img src="assets/palette/string.svg" alt="SELECT string" width="198" height="32"> | `#FCEEA8` |
| Attribute / Escape | <img src="assets/palette/attribute.svg" alt="@inline no glow vs glow" width="198" height="32"> | `#FEF998` |
| Operator / Bracket | <img src="assets/palette/operator.svg" alt=":= { } no glow vs glow" width="198" height="32"> | `#55A2FF` |
| Property / Field | <img src="assets/palette/property.svg" alt=".nexus" width="198" height="32"> | `#AEE6FC` |
| Foreground / Var | <img src="assets/palette/foreground.svg" alt="deckard" width="198" height="32"> | `#E8EEF5` |
| Comment | <img src="assets/palette/comment.svg" alt="// note" width="198" height="32"> | `#606870` |
| Link Text | <img src="assets/palette/link-text.svg" alt="[docs]" width="198" height="32"> | `#FF6090` |
| Link URI | <img src="assets/palette/link-uri.svg" alt="zed.dev" width="198" height="32"> | `#20C8B0` |

&nbsp;

<p align="center">
  <img src="assets/footer.svg" alt="Blade Runner" width="600" height="68" /><br>
  <a href="LICENSE"><picture><source media="(prefers-color-scheme: light)" srcset="assets/badge-mit-light.png"><img src="assets/badge-mit.png" alt="Theme License: MIT" width="98" height="26" /></picture></a>&nbsp;<a href="https://github.com/alibi85/meslo-glow/blob/main/LICENSE"><picture><source media="(prefers-color-scheme: light)" srcset="assets/badge-apache-light.png"><img src="assets/badge-apache.png" alt="Meslo Glow License: Apache-2.0" width="182" height="26" /></picture></a>
</p>

<p align="center">
  <sub>Meslo Glow is derived from <a href="https://github.com/andreberg/Meslo-Font">Meslo LG</a> · Also available for <a href="https://github.com/alibi85/blade-runner.nvim">Neovim &amp; Ghostty</a> · <a href="https://github.com/alibi85/blade-runner-vscode">VS Code</a> · <a href="https://github.com/alibi85/blade-runner-jetbrains">JetBrains</a> · <a href="https://github.com/alibi85/blade-runner-obsidian">Obsidian</a><br>Blade Runner is based on the great <a href="https://github.com/AhmedAbdulrahman/aylin-vscode-theme">Aylin</a> theme.</sub>
</p>
