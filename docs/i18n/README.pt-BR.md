<p align="center">
  <img src="../../icon.jpg" alt="Ícone do Seral Theme" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  Um tema escuro e um tema claro para o Visual Studio Code<br>
  que combinam a clareza do GitHub com o roxo da Stripe.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="Versão mais recente"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 ou mais recente"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="Licença MIT"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.fr.md">Français</a> ·
  <b>Português (Brasil)</b> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>Esta é uma tradução. Em caso de divergência, a referência é o <a href="../../README.md">README em inglês</a>.</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">Registro de alterações</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Issues</a>
</p>

## Seral Dark

![Seral Dark com um arquivo Python no VS Code](../../dark.png)

## Seral Light

![Seral Light com um arquivo Python no VS Code](../../light.png)

## Destaques

- **Feito para facilitar a leitura.** Cada cor de sintaxe definida pelos temas tem uma taxa de contraste de pelo menos 4,5:1 em relação ao fundo do editor, o nível AA das WCAG para texto.
- **Uma única cor de destaque.** O roxo da Stripe marca o foco, as abas ativas, os selos e os botões nos dois temas.
- **A janela inteira.** Editor, abas, menus, paleta de comandos, terminal, visualização de diferenças, decorações do Git e barra de ferramentas de depuração usam as cores do tema.
- **Um par coerente.** Os dois temas definem o mesmo conjunto de cores e regras, então alternar entre eles muda apenas a paleta.

## Instalação

Abra a Paleta de Comandos, escolha **Extensions: Install Extensions** e pesquise por **Seral Theme**, ou execute:

```bash
code --install-extension aliyilmazco.seral-theme
```

Depois, escolha **Seral Dark** ou **Seral Light** com **Preferences: Color Theme** (`Ctrl+K Ctrl+T`, ou `Cmd+K Cmd+T` no macOS).

Para instalar sem o Marketplace, baixe o arquivo `.vsix` da [versão mais recente](https://github.com/aliyilmazco/seral-theme/releases/latest) e execute **Extensions: Install from VSIX...** no VS Code.

## Configuração

Para seguir o modo claro ou escuro do sistema operacional:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

Para mudar uma única cor sem afetar outros temas:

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
| Fundo do editor | `#021024` | `#ffffff` |
| Texto | `#f0f6fc` | `#24292f` |
| Barra lateral | `#0d1117` | `#f6f8fa` |
| Barra de status | `#0a2540` | `#ffffff` |
| Destaque | `#635bff` | `#635bff` |
| Importações e títulos | `#857fff` | `#564eea` |
| Palavras-chave | `#ff7b72` | `#cf222e` |
| Funções | `#ffd700` | `#8250df` |
| Classes e tipos | `#ffd60a` | `#953800` |
| Strings | `#a5f3fc` | `#0a3069` |
| Números e constantes | `#ffd60a` | `#0969da` |
| Propriedades | `#79c0ff` | `#0969da` |
| Tags | `#7ee787` | `#116329` |
| Chaves JSON | `#ffd700` | `#0969da` |
| Comentários | `#8b949e` | `#656d76` |

## Contribuindo

Relatos de bugs e sugestões de cores são bem-vindos nas [issues](https://github.com/aliyilmazco/seral-theme/issues). Para trabalhar no tema, abra o repositório no VS Code e pressione `F5` para visualizá-lo em uma nova janela. Veja o [guia de contribuição](../../CONTRIBUTING.md) para mais detalhes.

## Licença

Publicado sob a [licença MIT](../../LICENSE) por [Ali Yilmaz](https://aliyilmaz.co).
