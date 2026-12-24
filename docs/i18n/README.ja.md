<p align="center">
  <img src="../../icon.jpg" alt="Seral Theme のアイコン" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  GitHub の見やすさと Stripe の紫を組み合わせた、<br>
  Visual Studio Code 用のダークテーマとライトテーマです。
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="最新バージョン"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 以降"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="MIT ライセンス"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <b>日本語</b> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>この文書は翻訳版です。<a href="../../README.md">英語版の README</a> と内容が異なる場合は、英語版が正となります。</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">変更履歴</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Issues</a>
</p>

## Seral Dark

![VS Code で Seral Dark を使って表示した Python ファイル](../../dark.png)

## Seral Light

![VS Code で Seral Light を使って表示した Python ファイル](../../light.png)

## 特長

- **読みやすさを重視。** テーマが定義するすべての構文カラーは、エディターの背景に対するコントラスト比が 4.5:1 以上です。これは WCAG がテキストに求める AA レベルです。
- **アクセントカラーは 1 色。** どちらのテーマでも、フォーカス、アクティブなタブ、バッジ、ボタンを Stripe の紫で示します。
- **ウィンドウ全体に対応。** エディター、タブ、メニュー、コマンドパレット、ターミナル、差分ビュー、Git の装飾、デバッグツールバーのすべてにテーマの色を使います。
- **対になる 2 つのテーマ。** どちらのテーマも同じ項目の色とルールを定義しているため、切り替えても変わるのは配色だけです。

## インストール

コマンドパレットを開き、**Extensions: Install Extensions** を選んで **Seral Theme** を検索するか、次のコマンドを実行します。

```bash
code --install-extension aliyilmazco.seral-theme
```

続いて **Preferences: Color Theme**（`Ctrl+K Ctrl+T`、macOS では `Cmd+K Cmd+T`）で **Seral Dark** または **Seral Light** を選びます。

Marketplace を使わずにインストールするには、[最新リリース](https://github.com/aliyilmazco/seral-theme/releases/latest)から `.vsix` ファイルをダウンロードし、VS Code で **Extensions: Install from VSIX...** を実行します。

## 設定

OS のライトモードまたはダークモードに合わせる場合：

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

ほかのテーマに影響を与えずに 1 色だけ変更する場合：

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## カラーパレット

| 用途 | Seral Dark | Seral Light |
| --- | --- | --- |
| エディターの背景 | `#021024` | `#ffffff` |
| テキスト | `#f0f6fc` | `#24292f` |
| サイドバー | `#0d1117` | `#f6f8fa` |
| ステータスバー | `#0a2540` | `#ffffff` |
| アクセント | `#635bff` | `#635bff` |
| インポートと見出し | `#857fff` | `#564eea` |
| キーワード | `#ff7b72` | `#cf222e` |
| 関数 | `#ffd700` | `#8250df` |
| クラスと型 | `#ffd60a` | `#953800` |
| 文字列 | `#a5f3fc` | `#0a3069` |
| 数値と定数 | `#ffd60a` | `#0969da` |
| プロパティ | `#79c0ff` | `#0969da` |
| タグ | `#7ee787` | `#116329` |
| JSON のキー | `#ffd700` | `#0969da` |
| コメント | `#8b949e` | `#656d76` |

## コントリビュート

バグ報告や配色の提案は [Issues](https://github.com/aliyilmazco/seral-theme/issues) までお寄せください。テーマの開発に参加するには、リポジトリを VS Code で開き、`F5` を押して新しいウィンドウでプレビューします。詳しくは[コントリビューションガイド](../../CONTRIBUTING.md)を参照してください。

## ライセンス

[Ali Yilmaz](https://aliyilmaz.co) が [MIT ライセンス](../../LICENSE)で公開しています。
