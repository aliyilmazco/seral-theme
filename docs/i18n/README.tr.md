<p align="center">
  <img src="../../icon.jpg" alt="Seral Theme simgesi" width="96" height="96">
</p>

<h1 align="center">Seral Theme</h1>

<p align="center">
  Visual Studio Code için, GitHub'ın netliğini<br>
  Stripe'ın moruyla birleştiren koyu ve açık renk temaları.
</p>

<p align="center">
  <a href="https://github.com/aliyilmazco/seral-theme/releases/latest"><img src="https://img.shields.io/github/v/release/aliyilmazco/seral-theme?label=version&color=635bff" alt="Son sürüm"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme"><img src="https://img.shields.io/badge/VS%20Code-1.74%2B-0a2540" alt="VS Code 1.74 veya üzeri"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-0a2540" alt="MIT lisansı"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <b>Türkçe</b> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center"><i>Bu belge bir çeviridir; farklılık olması durumunda <a href="../../README.md">İngilizce README</a> esas alınır.</i></p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=aliyilmazco.seral-theme">Marketplace</a> &nbsp;·&nbsp;
  <a href="../../CHANGELOG.md">Değişiklik günlüğü</a> &nbsp;·&nbsp;
  <a href="https://github.com/aliyilmazco/seral-theme/issues">Sorun bildirimi</a>
</p>

## Seral Dark

![Seral Dark temasıyla VS Code'da açılmış bir Python dosyası](../../dark.png)

## Seral Light

![Seral Light temasıyla VS Code'da açılmış bir Python dosyası](../../light.png)

## Öne çıkanlar

- **Okunabilirlik önce gelir.** Temaların tanımladığı her sözdizimi renginin editör arka planıyla kontrast oranı en az 4,5:1'dir; bu oran, WCAG'nin metinler için öngördüğü AA düzeyini karşılar.
- **Tek vurgu rengi.** Odak, etkin sekmeler, rozetler ve düğmeler iki temada da Stripe moruyla gösterilir.
- **Pencerenin tamamı.** Editör, sekmeler, menüler, komut paleti, terminal, diff görünümü, Git işaretleri ve hata ayıklama araç çubuğu temanın renklerini kullanır.
- **Birbirini tamamlayan iki tema.** İki temada da aynı renk anahtarları ve kurallar tanımlıdır; birinden ötekine geçtiğinizde yalnızca palet değişir.

## Kurulum

Komut Paleti'ni açın, **Extensions: Install Extensions** komutunu seçip **Seral Theme** araması yapın ya da şu komutu çalıştırın:

```bash
code --install-extension aliyilmazco.seral-theme
```

Ardından **Preferences: Color Theme** komutuyla (`Ctrl+K Ctrl+T`, macOS'ta `Cmd+K Cmd+T`) **Seral Dark** ya da **Seral Light** temasını seçin.

Marketplace'i kullanmadan kurmak için `.vsix` dosyasını [son sürümden](https://github.com/aliyilmazco/seral-theme/releases/latest) indirin ve VS Code'da **Extensions: Install from VSIX...** komutunu çalıştırın.

## Yapılandırma

İşletim sisteminin açık ya da koyu moduna uymak için:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Seral Dark (GitHub × Stripe)",
  "workbench.preferredLightColorTheme": "Seral Light (GitHub × Stripe)"
}
```

Diğer temaları etkilemeden tek bir rengi değiştirmek için:

```json
{
  "workbench.colorCustomizations": {
    "[Seral Dark (GitHub × Stripe)]": {
      "editor.background": "#0d1117"
    }
  }
}
```

## Renk paleti

| Kullanım | Seral Dark | Seral Light |
| --- | --- | --- |
| Editör arka planı | `#021024` | `#ffffff` |
| Metin | `#f0f6fc` | `#24292f` |
| Kenar çubuğu | `#0d1117` | `#f6f8fa` |
| Durum çubuğu | `#0a2540` | `#ffffff` |
| Vurgu | `#635bff` | `#635bff` |
| Import'lar ve başlıklar | `#857fff` | `#564eea` |
| Anahtar sözcükler | `#ff7b72` | `#cf222e` |
| Fonksiyonlar | `#ffd700` | `#8250df` |
| Sınıflar ve türler | `#ffd60a` | `#953800` |
| String'ler | `#a5f3fc` | `#0a3069` |
| Sayılar ve sabitler | `#ffd60a` | `#0969da` |
| Özellikler | `#79c0ff` | `#0969da` |
| Etiketler | `#7ee787` | `#116329` |
| JSON anahtarları | `#ffd700` | `#0969da` |
| Yorumlar | `#8b949e` | `#656d76` |

## Katkıda bulunma

Hata bildirimlerinizi ve renk önerilerinizi [issue sayfasında](https://github.com/aliyilmazco/seral-theme/issues) bekliyoruz. Tema üzerinde çalışmak için depoyu VS Code'da açın ve `F5` tuşuna basarak temayı yeni bir pencerede önizleyin. Ayrıntılar için [katkı rehberine](../../CONTRIBUTING.md) bakabilirsiniz.

## Lisans

[Ali Yilmaz](https://aliyilmaz.co) tarafından [MIT lisansıyla](../../LICENSE) yayımlanmıştır.
