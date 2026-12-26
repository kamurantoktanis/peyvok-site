#!/usr/bin/env python3
"""Peyvok web sitesi üretici.

Sayfaların içeriği _icerik/ klasöründe durur (her dosyada Kurmancî, Türkçe ve
İngilizce bölümler). Bu betik ortak üst şeridi ve alt bilgiyi ekleyip yayına
hazır HTML dosyalarını üretir:

    python3 build.py

Sonra değişen dosyalar GitHub'a gönderilir; GitHub Pages siteyi kendisi yayımlar.
"""
from pathlib import Path

KOK = Path(__file__).parent
SURUM = "2026-12-26b"  # css/js önbellek anahtarı; stil değişince güncelle
# Sitenin kök yolu (GitHub Pages proje sitesi: kamurantoktanis.github.io/peyvok-site/)
TABAN = "/peyvok-site/"

SAYFALAR = [
    # (içerik dosyası, çıktı yolu, menü anahtarı, başlıklar ku/tr/en, açıklama)
    ("index.html", "index.html", "home",
     ("Peyvok — Lîstika peyvan a Kurmancî", "Peyvok — Kurmancî kelime oyunu", "Peyvok — Kurmanji word game"),
     "Peyvok: Kurmancî (Kurmanji Kurdish) word-connect game for iPhone, iPad and Android."),
    ("privacy.html", "privacy/index.html", "privacy",
     ("Peyvok — Polîtîkaya Nepenîtiyê", "Peyvok — Gizlilik politikası", "Peyvok — Privacy policy"),
     "Peyvok privacy policy."),
    ("terms.html", "terms/index.html", "terms",
     ("Peyvok — Şertên bikaranînê", "Peyvok — Kullanım koşulları", "Peyvok — Terms of use"),
     "Peyvok terms of use."),
    ("support.html", "support/index.html", "support",
     ("Peyvok — Alîkarî", "Peyvok — Destek", "Peyvok — Support"),
     "Peyvok support and frequently asked questions."),
    ("credits.html", "credits/index.html", "credits",
     ("Peyvok — Çavkanî", "Peyvok — Kaynaklar", "Peyvok — Credits"),
     "Music and image credits for Peyvok."),
    ("404.html", "404.html", None,
     ("Peyvok — Rûpel nehat dîtin", "Peyvok — Sayfa bulunamadı", "Peyvok — Page not found"),
     "Page not found."),
]

MENU = [("privacy", "privacy/", ("Nepenîtî", "Gizlilik", "Privacy")),
        ("terms", "terms/", ("Şert", "Koşullar", "Terms")),
        ("support", "support/", ("Alîkarî", "Destek", "Support"))]


def etiket(ku, tr, en):
    return (f'<span data-lang="ku">{ku}</span><span data-lang="tr">{tr}</span>'
            f'<span data-lang="en">{en}</span>')

SABLON = """<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t_tr}</title>
<meta name="title-ku" content="{t_ku}"><meta name="title-tr" content="{t_tr}"><meta name="title-en" content="{t_en}">
<meta name="description" content="{aciklama}">
<meta name="theme-color" content="#c23a63">
<link rel="icon" type="image/png" href="{taban}favicon.png?v={surum}">
<link rel="apple-touch-icon" href="{taban}assets/apple-touch-icon.png?v={surum}">
<link rel="stylesheet" href="{taban}assets/site.css?v={surum}">
<script src="{taban}assets/site.js?v={surum}" defer></script>
</head>
<body>
<header class="band"><div class="wrap">
 <a class="brand" href="{taban}" data-keep><img src="{taban}assets/icon-192.png?v={surum}" alt="" width="48" height="48"><span class="name">Peyvok</span></a>
 <nav aria-label="Menü">{menu}</nav>
</div></header>
<main class="wrap">
<div class="langs" role="group" aria-label="Ziman · Dil · Language">
 <button type="button" data-set="ku" aria-pressed="false">Kurmancî</button>
 <button type="button" data-set="tr" aria-pressed="false">Türkçe</button>
 <button type="button" data-set="en" aria-pressed="false">English</button>
</div>
{icerik}
</main>
<footer><div class="wrap">
 © 2026 Peyvok · <a href="mailto:peyvokapp@gmail.com">peyvokapp@gmail.com</a> ·
 {alt}
</div></footer>
</body>
</html>
"""


def main():
    for kaynak, cikti, anahtar, (t_ku, t_tr, t_en), aciklama in SAYFALAR:
        icerik = (KOK / "_icerik" / kaynak).read_text(encoding="utf-8").strip()
        icerik = icerik.replace('src="/assets/', f'src="{TABAN}assets/').replace('href="/"', f'href="{TABAN}"')
        menu = " ".join(
            f'<a href="{TABAN}{yol}" data-keep{" aria-current=page" if k == anahtar else ""}>{etiket(*ad)}</a>'
            for k, yol, ad in MENU)
        html = SABLON.format(t_ku=t_ku, t_tr=t_tr, t_en=t_en, aciklama=aciklama,
                             surum=SURUM, menu=menu, icerik=icerik,
                             alt=" · ".join(f'<a href="{TABAN}{yol}" data-keep>{etiket(*ad)}</a>' for _, yol, ad in MENU),
                             taban=TABAN)
        yol = KOK / cikti
        yol.parent.mkdir(parents=True, exist_ok=True)
        yol.write_text(html, encoding="utf-8")
        print("yazıldı:", cikti)


if __name__ == "__main__":
    main()
