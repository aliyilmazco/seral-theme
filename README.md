<p align="center">
  <img src="https://raw.githubusercontent.com/aliyilmazco/seral-theme/main/icon.jpg" alt="Seral Theme icon" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  Dark and light color themes for Visual Studio Code,<br>
  combining GitHub's clarity with Stripe's purple.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="Latest version"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 or newer"></a>
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="MIT license"></a>
</p>

<p align="center">
  <b>English</b> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.tr.md">Türkçe</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.es.md">Español</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.de.md">Deutsch</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.fr.md">Français</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.pt-BR.md">Português (Brasil)</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.ru.md">Русский</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.zh-CN.md">简体中文</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.ja.md">日本語</a> ·
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/docs/i18n/README.ko.md">한국어</a>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/blob/main/CHANGELOG.md">Changelog</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Issues</a>
</p>

## Seral Dark

![Seral Dark showing a Python file in VS Code](https://raw.githubusercontent.com/aliyilmazco/seral-theme/main/dark.png)

## Seral Light

![Seral Light showing a Python file in VS Code](https://raw.githubusercontent.com/aliyilmazco/seral-theme/main/light.png)

## Highlights

- **Readable by design.** Every syntax color the themes define has a contrast ratio of at least 4.5:1 against the editor background, the WCAG AA level for text.
- **One accent color.** Stripe purple marks focus, active tabs, badges and buttons, in both themes.
- **The whole window.** Editor, tabs, menus, command palette, terminal, diff view, Git decorations and debug toolbar are all styled.
- **Matching pair.** Both themes define the same set of colors and rules, so switching between them changes nothing but the palette.

## Installation

Open the Command Palette, choose **Extensions: Install Extensions** and search for **Seral Theme**, or run:

```bash
code --install-extension aliyilmazco.seral-theme
```

Then pick **Seral Dark** or **Seral Light** with **Preferences: Color Theme** (`Ctrl+K Ctrl+T`, or `Cmd+K Cmd+T` on macOS).

To install without the Marketplace, download the `.vsix` file from the [latest release](https://github.com/aliyilmazco/seral-theme/releases/latest) and run **Extensions: Install from VSIX...** in VS Code.

## Configuration

Follow the light or dark mode of the operating system:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

Change a single color without affecting other themes:

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## Palette

| Role | Seral Dark | Seral Light |
| --- | --- | --- |
| Editor background | `#021024` | `#ffffff` |
| Text | `#f0f6fc` | `#24292f` |
| Side bar | `#0d1117` | `#f6f8fa` |
| Status bar | `#0a2540` | `#ffffff` |
| Accent | `#635bff` | `#635bff` |
| Imports and headings | `#857fff` | `#564eea` |
| Keywords | `#ff7b72` | `#cf222e` |
| Functions | `#ffd700` | `#8250df` |
| Classes and types | `#ffd60a` | `#953800` |
| Strings | `#a5f3fc` | `#0a3069` |
| Numbers and constants | `#ffd60a` | `#0969da` |
| Properties | `#79c0ff` | `#0969da` |
| Tags | `#7ee787` | `#116329` |
| JSON keys | `#ffd700` | `#0969da` |
| Comments | `#8b949e` | `#656d76` |

## Contributing

Bug reports and color suggestions are welcome in the [issue tracker](https://github.com/aliyilmazco/seral-theme/issues). To work on the theme, open the repository in VS Code and press `F5` to preview it in a new window. See the [contributing guide](CONTRIBUTING.md) for details.

## License

Released under the [MIT License](LICENSE) by [Ali Yilmaz](https://aliyilmaz.co).
