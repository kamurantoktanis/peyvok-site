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

- [x] `app-ads.txt` (yayıncı kimliği pub-5361860508404167). AdMob bu dosyayı alan adı kökünde arar: asıl kopya **kamurantoktanis/kamurantoktanis.github.io** deposunda (https://kamurantoktanis.github.io/app-ads.txt). Buradaki kopya yedektir.
- [ ] Mağaza bağlantıları çıkınca ana sayfadaki "yakında" düğmeleri gerçek bağlantılarla değiştirilecek.
- [ ] Uygulamadaki `PRIVACY_URL` (peyvok-app/src/config.ts) yeni adrese çevrilecek.

## Adresler

Kalıcı adres (karar 15 Aralık 2026, alan adı alınmayacak): https://kamurantoktanis.github.io/peyvok-site/

| Sayfa | Yol | Kullanıldığı yer |
| --- | --- | --- |
| Ana sayfa | `/` | Apple "Marketing URL", Google "Website" |
| Gizlilik | `/privacy/` | Uygulama → Mîheng, Apple ve Google gizlilik alanı, AdMob |
| Koşullar | `/terms/` | Uygulama → Mîheng ve Dikan, App Store açıklaması |
| Destek | `/support/` | Apple "Support URL" |

Dil, adres sonuna `?lang=ku`, `?lang=tr` veya `?lang=en` eklenerek de seçilebilir (örn. mağazadaki gizlilik bağlantısı için).
