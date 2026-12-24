<p align="center">
  <img src="../../icon.jpg" alt="Seral Theme 아이콘" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  GitHub의 명료함과 Stripe의 보라색을 결합한<br>
  Visual Studio Code용 다크 테마와 라이트 테마입니다.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="최신 버전"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 이상"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="MIT 라이선스"></a>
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
  <a href="README.ja.md">日本語</a> ·
  <b>한국어</b>
</p>

<p align="center"><i>이 문서는 번역본입니다. 내용이 다를 경우 <a href="../../README.md">영어 README</a>가 기준입니다.</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">변경 기록</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">이슈</a>
</p>

## Seral Dark

![VS Code에서 Seral Dark로 표시한 Python 파일](../../dark.png)

## Seral Light

![VS Code에서 Seral Light로 표시한 Python 파일](../../light.png)

## 주요 특징

- **읽기 쉬운 색.** 테마가 정의하는 모든 구문 색은 편집기 배경과의 명암비가 4.5:1 이상입니다. 이는 WCAG가 텍스트에 요구하는 AA 수준입니다.
- **하나의 강조색.** 두 테마 모두 포커스, 활성 탭, 배지, 버튼을 Stripe의 보라색으로 표시합니다.
- **창 전체에 적용.** 편집기, 탭, 메뉴, 명령 팔레트, 터미널, 비교 보기, Git 표시, 디버그 도구 모음이 모두 테마의 색을 사용합니다.
- **짝을 이루는 두 테마.** 두 테마는 같은 항목의 색과 규칙을 정의하므로, 서로 전환해도 바뀌는 것은 색상표뿐입니다.

## 설치

명령 팔레트를 열고 **Extensions: Install Extensions**를 선택한 다음 **Seral Theme** 확장을 검색하거나, 다음 명령을 실행합니다.

```bash
code --install-extension aliyilmazco.seral-theme
```

그런 다음 **Preferences: Color Theme**(`Ctrl+K Ctrl+T`, macOS에서는 `Cmd+K Cmd+T`)에서 **Seral Dark** 또는 **Seral Light**를 선택합니다.

Marketplace 없이 설치하려면 [최신 릴리스](https://github.com/aliyilmazco/seral-theme/releases/latest)에서 `.vsix` 파일을 내려받은 뒤 VS Code에서 **Extensions: Install from VSIX...** 명령을 실행합니다.

## 설정

운영 체제의 라이트 모드 또는 다크 모드를 따르려면:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

다른 테마에 영향을 주지 않고 색 하나만 바꾸려면:

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## 색상표

| 용도 | Seral Dark | Seral Light |
| --- | --- | --- |
| 편집기 배경 | `#021024` | `#ffffff` |
| 텍스트 | `#f0f6fc` | `#24292f` |
| 사이드바 | `#0d1117` | `#f6f8fa` |
| 상태 표시줄 | `#0a2540` | `#ffffff` |
| 강조색 | `#635bff` | `#635bff` |
| import 문과 제목 | `#857fff` | `#564eea` |
| 키워드 | `#ff7b72` | `#cf222e` |
| 함수 | `#ffd700` | `#8250df` |
| 클래스와 타입 | `#ffd60a` | `#953800` |
| 문자열 | `#a5f3fc` | `#0a3069` |
| 숫자와 상수 | `#ffd60a` | `#0969da` |
| 속성 | `#79c0ff` | `#0969da` |
| 태그 | `#7ee787` | `#116329` |
| JSON 키 | `#ffd700` | `#0969da` |
| 주석 | `#8b949e` | `#656d76` |

## 기여하기

버그 제보와 색상 제안은 [이슈](https://github.com/aliyilmazco/seral-theme/issues)로 언제든 환영합니다. 테마를 개발하려면 저장소를 VS Code에서 열고 `F5`를 눌러 새 창에서 미리 보세요. 자세한 내용은 [기여 가이드](../../CONTRIBUTING.md)를 참고하세요.

## 라이선스

[Ali Yilmaz](https://aliyilmaz.co)가 [MIT 라이선스](../../LICENSE)로 배포합니다.
