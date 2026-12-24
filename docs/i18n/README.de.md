<p align="center">
  <img src="../../icon.jpg" alt="Seral-Theme-Symbol" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  Ein dunkles und ein helles Farbtheme für Visual Studio Code:<br>
  die Klarheit von GitHub, kombiniert mit dem Violett von Stripe.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="Neueste Version"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 oder neuer"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="MIT-Lizenz"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.es.md">Español</a> ·
  <b>Deutsch</b> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>Dies ist eine Übersetzung. Bei Abweichungen ist das <a href="../../README.md">englische README</a> maßgeblich.</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">Änderungsprotokoll</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Issues</a>
</p>

## Seral Dark

![Seral Dark mit einer Python-Datei in VS Code](../../dark.png)

## Seral Light

![Seral Light mit einer Python-Datei in VS Code](../../light.png)

## Highlights

- **Auf Lesbarkeit ausgelegt.** Jede Syntaxfarbe, die die Themes definieren, hat gegenüber dem Editorhintergrund ein Kontrastverhältnis von mindestens 4,5:1. Das entspricht der WCAG-Stufe AA für Text.
- **Eine einzige Akzentfarbe.** Das Violett von Stripe kennzeichnet in beiden Themes den Fokus, aktive Tabs, Badges und Schaltflächen.
- **Das ganze Fenster.** Editor, Tabs, Menüs, Befehlspalette, Terminal, Diff-Ansicht, Git-Markierungen und Debug-Symbolleiste verwenden die Farben des Themes.
- **Ein abgestimmtes Paar.** Beide Themes definieren dieselben Farbschlüssel und Regeln; beim Wechsel ändert sich also nur die Palette.

## Installation

Öffnen Sie die Befehlspalette, wählen Sie **Extensions: Install Extensions** und suchen Sie nach **Seral Theme**, oder führen Sie diesen Befehl aus:

```bash
code --install-extension aliyilmazco.seral-theme
```

Wählen Sie anschließend mit **Preferences: Color Theme** (`Ctrl+K Ctrl+T`, unter macOS `Cmd+K Cmd+T`) **Seral Dark** oder **Seral Light** aus.

Für die Installation ohne den Marketplace laden Sie die `.vsix`-Datei aus dem [neuesten Release](https://github.com/aliyilmazco/seral-theme/releases/latest) herunter und führen in VS Code **Extensions: Install from VSIX...** aus.

## Konfiguration

Dem hellen oder dunklen Modus des Betriebssystems folgen:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

Eine einzelne Farbe ändern, ohne andere Themes zu beeinflussen:

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## Farbpalette

| Verwendung | Seral Dark | Seral Light |
| --- | --- | --- |
| Editorhintergrund | `#021024` | `#ffffff` |
| Text | `#f0f6fc` | `#24292f` |
| Seitenleiste | `#0d1117` | `#f6f8fa` |
| Statusleiste | `#0a2540` | `#ffffff` |
| Akzent | `#635bff` | `#635bff` |
| Importe und Überschriften | `#857fff` | `#564eea` |
| Schlüsselwörter | `#ff7b72` | `#cf222e` |
| Funktionen | `#ffd700` | `#8250df` |
| Klassen und Typen | `#ffd60a` | `#953800` |
| Zeichenketten | `#a5f3fc` | `#0a3069` |
| Zahlen und Konstanten | `#ffd60a` | `#0969da` |
| Eigenschaften | `#79c0ff` | `#0969da` |
| Tags | `#7ee787` | `#116329` |
| JSON-Schlüssel | `#ffd700` | `#0969da` |
| Kommentare | `#8b949e` | `#656d76` |

## Mitwirken

Fehlerberichte und Farbvorschläge sind im [Issue-Tracker](https://github.com/aliyilmazco/seral-theme/issues) willkommen. Um am Theme zu arbeiten, öffnen Sie das Repository in VS Code und drücken Sie `F5`; die Vorschau erscheint in einem neuen Fenster. Näheres steht im [Leitfaden für Beiträge](../../CONTRIBUTING.md).

## Lizenz

Veröffentlicht unter der [MIT-Lizenz](../../LICENSE) von [Ali Yilmaz](https://aliyilmaz.co).
