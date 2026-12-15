# Peyvok web sitesi

Peyvok'un tanıtım, gizlilik politikası, kullanım koşulları ve destek sayfaları.
GitHub Pages üzerinde ücretsiz yayımlanır; sunucu gerekmez.

## Klasörler

| Yol | Ne |
| --- | --- |
| `_icerik/` | Sayfaların metni (her dosyada Kurmancî, Türkçe, İngilizce bölüm) — **değişiklik buradan yapılır** |
| `build.py` | `_icerik/` içeriğini ortak üst şerit ve alt bilgiyle birleştirip sayfaları üretir |
| `index.html`, `privacy/`, `terms/`, `support/`, `404.html` | Üretilmiş, yayındaki sayfalar (elle düzenlenmez) |
| `assets/` | Stil, dil seçimi betiği, simgeler, ana sayfa görseli |

## Güncelleme

1. `_icerik/` içindeki dosyayı düzenle (yürürlük tarihini de güncelle).
2. `python3 build.py`
3. Değişiklikleri GitHub'a gönder; site birkaç dakikada güncellenir.

## Yayına almadan önce yapılacaklar

- [ ] Alan adı alındıktan sonra: `build.py` içindeki `TABAN` değerini `"/"` yap, `python3 build.py`, köke `CNAME` dosyası (içinde yalnız alan adı), GitHub → Settings → Pages → Custom domain, alan adı firmasında DNS kayıtları.
- [x] `app-ads.txt` eklendi (yayıncı kimliği pub-5361860508404167). AdMob bu dosyayı mağaza sayfasındaki web sitesinin **alan adı kökünde** arar: kendi alan adına geçince kendiliğinden doğru yerde olur; o zamana kadar kamurantoktanis.github.io kökü için ayrı bir 'kamurantoktanis.github.io' deposu gerekir.
- [ ] Mağaza bağlantıları çıkınca ana sayfadaki "yakında" düğmeleri gerçek bağlantılarla değiştirilecek.
- [ ] Uygulamadaki `PRIVACY_URL` (peyvok-app/src/config.ts) yeni adrese çevrilecek.

## Adresler

Şu anki adres: https://kamurantoktanis.github.io/peyvok-site/

| Sayfa | Yol | Kullanıldığı yer |
| --- | --- | --- |
| Ana sayfa | `/` | Apple "Marketing URL", Google "Website" |
| Gizlilik | `/privacy/` | Uygulama → Mîheng, Apple ve Google gizlilik alanı, AdMob |
| Koşullar | `/terms/` | Uygulama → Mîheng ve Dikan, App Store açıklaması |
| Destek | `/support/` | Apple "Support URL" |

Dil, adres sonuna `?lang=ku`, `?lang=tr` veya `?lang=en` eklenerek de seçilebilir (örn. mağazadaki gizlilik bağlantısı için).
