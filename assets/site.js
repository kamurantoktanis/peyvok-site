// Peyvok web sitesi — dil seçimi (Kurmancî / Türkçe / English).
// Sıra: adres (?lang=ku|tr|en) → daha önce seçilen → telefonun dili → Türkçe.
(function () {
  var DILLER = ['ku', 'tr', 'en'];
  function secilen() {
    var q = new URLSearchParams(location.search).get('lang');
    if (DILLER.indexOf(q) >= 0) return q;
    try { var k = localStorage.getItem('peyvok-dil'); if (DILLER.indexOf(k) >= 0) return k; } catch (e) {}
    var n = (navigator.language || '').slice(0, 2).toLowerCase();
    if (n === 'ku' || n === 'ckb') return 'ku';
    if (n === 'tr') return 'tr';
    return n ? 'en' : 'tr';
  }
  function goster(dil) {
    document.querySelectorAll('[data-lang]').forEach(function (el) { el.hidden = el.getAttribute('data-lang') !== dil; });
    document.querySelectorAll('.langs button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.set === dil ? 'true' : 'false'); });
    document.documentElement.lang = dil;
    var t = document.querySelector('meta[name="title-' + dil + '"]');
    if (t) document.title = t.content;
    // menü bağlantıları seçilen dili korusun
    document.querySelectorAll('a[data-keep]').forEach(function (a) {
      var u = new URL(a.getAttribute('href'), location.href); u.searchParams.set('lang', dil); a.href = u.pathname + u.search + u.hash;
    });
  }
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.langs button').forEach(function (b) {
      b.addEventListener('click', function () {
        try { localStorage.setItem('peyvok-dil', b.dataset.set); } catch (e) {}
        goster(b.dataset.set);
      });
    });
    goster(secilen());
  });
})();
