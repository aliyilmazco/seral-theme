<p align="center">
  <img src="../../icon.jpg" alt="Seral Theme 图标" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  适用于 Visual Studio Code 的深色与浅色主题，<br>
  融合 GitHub 的清晰与 Stripe 的紫色。
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="最新版本"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 或更高版本"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="MIT 许可证"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <b>简体中文</b> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>本文为译文。如与<a href="../../README.md">英文 README</a>内容不一致，以英文版为准。</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">更新日志</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">问题反馈</a>
</p>

## Seral Dark

![在 VS Code 中使用 Seral Dark 显示的 Python 文件](../../dark.png)

## Seral Light

![在 VS Code 中使用 Seral Light 显示的 Python 文件](../../light.png)

## 亮点

- **易于阅读。** 主题定义的每种语法颜色与编辑器背景的对比度都不低于 4.5:1，达到 WCAG 对文本的 AA 级要求。
- **单一强调色。** 两个主题都用 Stripe 紫色标示焦点、活动选项卡、徽章和按钮。
- **覆盖整个窗口。** 编辑器、选项卡、菜单、命令面板、终端、差异视图、Git 标记和调试工具栏都使用主题的配色。
- **成对设计。** 两个主题定义了同一套颜色项和规则，切换时只有配色会改变。

## 安装

打开命令面板，选择 **Extensions: Install Extensions** 并搜索 **Seral Theme**，或者运行：

```bash
code --install-extension aliyilmazco.seral-theme
```

然后通过 **Preferences: Color Theme**（`Ctrl+K Ctrl+T`，macOS 上为 `Cmd+K Cmd+T`）选择 **Seral Dark** 或 **Seral Light**。

如果不使用 Marketplace，请从[最新版本](https://github.com/aliyilmazco/seral-theme/releases/latest)下载 `.vsix` 文件，然后在 VS Code 中运行 **Extensions: Install from VSIX...**。

## 配置

跟随操作系统的浅色或深色模式：

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

只修改一种颜色，不影响其他主题：

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## 配色

| 用途 | Seral Dark | Seral Light |
| --- | --- | --- |
| 编辑器背景 | `#021024` | `#ffffff` |
| 文本 | `#f0f6fc` | `#24292f` |
| 侧边栏 | `#0d1117` | `#f6f8fa` |
| 状态栏 | `#0a2540` | `#ffffff` |
| 强调色 | `#635bff` | `#635bff` |
| 导入语句和标题 | `#857fff` | `#564eea` |
| 关键字 | `#ff7b72` | `#cf222e` |
| 函数 | `#ffd700` | `#8250df` |
| 类和类型 | `#ffd60a` | `#953800` |
| 字符串 | `#a5f3fc` | `#0a3069` |
| 数字和常量 | `#ffd60a` | `#0969da` |
| 属性 | `#79c0ff` | `#0969da` |
| 标签 | `#7ee787` | `#116329` |
| JSON 键 | `#ffd700` | `#0969da` |
| 注释 | `#8b949e` | `#656d76` |

## 贡献

欢迎在 [Issues](https://github.com/aliyilmazco/seral-theme/issues) 中反馈问题或提出配色建议。要参与主题开发，请在 VS Code 中打开本仓库，按 `F5` 在新窗口中预览。详情请参阅[贡献指南](../../CONTRIBUTING.md)。

## 许可证

由 [Ali Yilmaz](https://aliyilmaz.co) 以 [MIT 许可证](../../LICENSE)发布。
