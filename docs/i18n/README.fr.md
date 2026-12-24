<p align="center">
  <img src="../../icon.jpg" alt="Icône de Seral Theme" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  Un thème sombre et un thème clair pour Visual Studio Code,<br>
  qui associent la clarté de GitHub au violet de Stripe.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="Dernière version"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 ou version ultérieure"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="Licence MIT"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <b>Français</b> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>Ceci est une traduction. En cas de divergence, le <a href="../../README.md">README anglais</a> fait foi.</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">Journal des modifications</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Tickets</a>
</p>

## Seral Dark

![Seral Dark avec un fichier Python dans VS Code](../../dark.png)

## Seral Light

![Seral Light avec un fichier Python dans VS Code](../../light.png)

## Points forts

- **Pensé pour la lisibilité.** Chaque couleur de syntaxe définie par les thèmes présente un rapport de contraste d'au moins 4,5:1 avec le fond de l'éditeur, soit le niveau AA des WCAG pour le texte.
- **Une seule couleur d'accent.** Le violet de Stripe signale le focus, les onglets actifs, les badges et les boutons dans les deux thèmes.
- **Toute la fenêtre.** L'éditeur, les onglets, les menus, la palette de commandes, le terminal, la vue des différences, les décorations Git et la barre d'outils de débogage utilisent les couleurs du thème.
- **Deux thèmes assortis.** Les deux thèmes définissent le même ensemble de couleurs et de règles : passer de l'un à l'autre ne change que la palette.

## Installation

Ouvrez la palette de commandes, choisissez **Extensions: Install Extensions** et recherchez **Seral Theme**, ou exécutez :

```bash
code --install-extension aliyilmazco.seral-theme
```

Choisissez ensuite **Seral Dark** ou **Seral Light** avec **Preferences: Color Theme** (`Ctrl+K Ctrl+T`, ou `Cmd+K Cmd+T` sous macOS).

Pour une installation sans le Marketplace, téléchargez le fichier `.vsix` depuis la [dernière version](https://github.com/aliyilmazco/seral-theme/releases/latest) et exécutez **Extensions: Install from VSIX...** dans VS Code.

## Configuration

Pour suivre le mode clair ou sombre du système d'exploitation :

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

Pour modifier une seule couleur sans toucher aux autres thèmes :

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

| Usage | Seral Dark | Seral Light |
| --- | --- | --- |
| Fond de l'éditeur | `#021024` | `#ffffff` |
| Texte | `#f0f6fc` | `#24292f` |
| Barre latérale | `#0d1117` | `#f6f8fa` |
| Barre d'état | `#0a2540` | `#ffffff` |
| Accent | `#635bff` | `#635bff` |
| Imports et titres | `#857fff` | `#564eea` |
| Mots-clés | `#ff7b72` | `#cf222e` |
| Fonctions | `#ffd700` | `#8250df` |
| Classes et types | `#ffd60a` | `#953800` |
| Chaînes | `#a5f3fc` | `#0a3069` |
| Nombres et constantes | `#ffd60a` | `#0969da` |
| Propriétés | `#79c0ff` | `#0969da` |
| Balises | `#7ee787` | `#116329` |
| Clés JSON | `#ffd700` | `#0969da` |
| Commentaires | `#8b949e` | `#656d76` |

## Contribuer

Les rapports de bugs et les suggestions de couleurs sont les bienvenus dans les [tickets](https://github.com/aliyilmazco/seral-theme/issues). Pour travailler sur le thème, ouvrez le dépôt dans VS Code et appuyez sur `F5` pour le prévisualiser dans une nouvelle fenêtre. Consultez le [guide de contribution](../../CONTRIBUTING.md) pour en savoir plus.

## Licence

Publié sous [licence MIT](../../LICENSE) par [Ali Yilmaz](https://aliyilmaz.co).
