<p align="center">
  <img src="../../icon.jpg" alt="Значок Seral Theme" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  Тёмная и светлая цветовые темы для Visual Studio Code,<br>
  в которых ясность GitHub сочетается с фиолетовым цветом Stripe.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="Последняя версия"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 или новее"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="Лицензия MIT"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <b>Русский</b> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>Это перевод. При расхождениях ориентируйтесь на <a href="../../README.md">README на английском</a>.</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">Журнал изменений</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Сообщить о проблеме</a>
</p>

## Seral Dark

![Seral Dark: файл Python в VS Code](../../dark.png)

## Seral Light

![Seral Light: файл Python в VS Code](../../light.png)

## Особенности

- **Легко читать.** Контраст каждого цвета синтаксиса, заданного в темах, с фоном редактора — не ниже 4,5:1. Это уровень AA по WCAG для текста.
- **Один акцентный цвет.** Фиолетовый цвет Stripe в обеих темах выделяет фокус, активные вкладки, значки-счётчики и кнопки.
- **Всё окно целиком.** Редактор, вкладки, меню, палитра команд, терминал, просмотр различий, отметки Git и панель инструментов отладки используют цвета темы.
- **Согласованная пара.** В обеих темах задан один и тот же набор цветов и правил, поэтому при переключении меняется только палитра.

## Установка

Откройте палитру команд, выберите **Extensions: Install Extensions** и найдите **Seral Theme** или выполните команду:

```bash
code --install-extension aliyilmazco.seral-theme
```

Затем выберите **Seral Dark** или **Seral Light** с помощью команды **Preferences: Color Theme** (`Ctrl+K Ctrl+T`, в macOS — `Cmd+K Cmd+T`).

Чтобы установить тему без Marketplace, скачайте файл `.vsix` из [последнего выпуска](https://github.com/aliyilmazco/seral-theme/releases/latest) и выполните команду **Extensions: Install from VSIX...** в VS Code.

## Настройка

Чтобы тема следовала светлому или тёмному режиму операционной системы:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

Чтобы изменить один цвет, не затрагивая другие темы:

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## Палитра

| Назначение | Seral Dark | Seral Light |
| --- | --- | --- |
| Фон редактора | `#021024` | `#ffffff` |
| Текст | `#f0f6fc` | `#24292f` |
| Боковая панель | `#0d1117` | `#f6f8fa` |
| Строка состояния | `#0a2540` | `#ffffff` |
| Акцент | `#635bff` | `#635bff` |
| Импорты и заголовки | `#857fff` | `#564eea` |
| Ключевые слова | `#ff7b72` | `#cf222e` |
| Функции | `#ffd700` | `#8250df` |
| Классы и типы | `#ffd60a` | `#953800` |
| Строки | `#a5f3fc` | `#0a3069` |
| Числа и константы | `#ffd60a` | `#0969da` |
| Свойства | `#79c0ff` | `#0969da` |
| Теги | `#7ee787` | `#116329` |
| Ключи JSON | `#ffd700` | `#0969da` |
| Комментарии | `#8b949e` | `#656d76` |

## Участие в разработке

Сообщения об ошибках и предложения по цветам можно оставить в [разделе Issues](https://github.com/aliyilmazco/seral-theme/issues). Чтобы поработать над темой, откройте репозиторий в VS Code и нажмите `F5`: тема откроется в новом окне. Подробности — в [руководстве для участников](../../CONTRIBUTING.md).

## Лицензия

Распространяется по [лицензии MIT](../../LICENSE). Автор: [Ali Yilmaz](https://aliyilmaz.co).
