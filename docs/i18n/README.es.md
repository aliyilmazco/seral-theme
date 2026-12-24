<p align="center">
  <img src="../../icon.jpg" alt="Icono de Seral Theme" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  Un tema oscuro y otro claro para Visual Studio Code<br>
  que combinan la claridad de GitHub con el morado de Stripe.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="Última versión"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 o posterior"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="Licencia MIT"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <b>Español</b> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>Esta es una traducción. Si hay diferencias, la referencia es el <a href="../../README.md">README en inglés</a>.</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">Registro de cambios</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Incidencias</a>
</p>

## Seral Dark

![Seral Dark con un archivo de Python en VS Code](../../dark.png)

## Seral Light

![Seral Light con un archivo de Python en VS Code](../../light.png)

## Características

- **Pensado para leer bien.** Cada color de sintaxis que definen los temas tiene una relación de contraste mínima de 4,5:1 con el fondo del editor, el nivel AA de las WCAG para texto.
- **Un solo color de acento.** El morado de Stripe señala el foco, las pestañas activas, las insignias y los botones en ambos temas.
- **Toda la ventana.** El editor, las pestañas, los menús, la paleta de comandos, el terminal, la vista de diferencias, las decoraciones de Git y la barra de herramientas de depuración usan los colores del tema.
- **Una pareja coherente.** Ambos temas definen el mismo conjunto de colores y reglas, así que al pasar de uno a otro solo cambia la paleta.

## Instalación

Abre la paleta de comandos, elige **Extensions: Install Extensions** y busca **Seral Theme**, o ejecuta:

```bash
code --install-extension aliyilmazco.seral-theme
```

Después, elige **Seral Dark** o **Seral Light** con **Preferences: Color Theme** (`Ctrl+K Ctrl+T`, o `Cmd+K Cmd+T` en macOS).

Para instalarlo sin el Marketplace, descarga el archivo `.vsix` de la [última versión](https://github.com/aliyilmazco/seral-theme/releases/latest) y ejecuta **Extensions: Install from VSIX...** en VS Code.

## Configuración

Para seguir el modo claro u oscuro del sistema operativo:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

Para cambiar un solo color sin afectar a otros temas:

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## Paleta

| Uso | Seral Dark | Seral Light |
| --- | --- | --- |
| Fondo del editor | `#021024` | `#ffffff` |
| Texto | `#f0f6fc` | `#24292f` |
| Barra lateral | `#0d1117` | `#f6f8fa` |
| Barra de estado | `#0a2540` | `#ffffff` |
| Acento | `#635bff` | `#635bff` |
| Importaciones y encabezados | `#857fff` | `#564eea` |
| Palabras clave | `#ff7b72` | `#cf222e` |
| Funciones | `#ffd700` | `#8250df` |
| Clases y tipos | `#ffd60a` | `#953800` |
| Cadenas | `#a5f3fc` | `#0a3069` |
| Números y constantes | `#ffd60a` | `#0969da` |
| Propiedades | `#79c0ff` | `#0969da` |
| Etiquetas | `#7ee787` | `#116329` |
| Claves JSON | `#ffd700` | `#0969da` |
| Comentarios | `#8b949e` | `#656d76` |

## Contribuir

Los informes de errores y las sugerencias de color son bienvenidos en la [página de incidencias](https://github.com/aliyilmazco/seral-theme/issues). Para trabajar en el tema, abre el repositorio en VS Code y pulsa `F5` para previsualizarlo en una ventana nueva. Consulta la [guía de contribución](../../CONTRIBUTING.md) para más detalles.

## Licencia

Publicado bajo la [licencia MIT](../../LICENSE) por [Ali Yilmaz](https://aliyilmaz.co).
