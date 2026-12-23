(() => {
  const key = 'mitkarte.web.metricool.v1';
  const lang = document.documentElement.lang;
  const [title, body, allow, decline, enabled, disabled, policy, suffix] = {
    tr: ['Ziyaret ölçümü', 'Hangi sayfaların ilgi gördüğünü anlamak için Metricool kullanmamıza izin verir misin? Seçimini burada değiştirebilirsin.', 'İzin ver', 'Reddet', 'İzin verildi', 'Kapalı', 'Gizlilik', ''],
    en: ['Website analytics', 'May we use Metricool to see which pages people visit? You can change your choice here.', 'Allow', 'Decline', 'Allowed', 'Off', 'Privacy', '-en'],
    de: ['Besuchsmessung', 'Dürfen wir mit Metricool messen, welche Seiten besucht werden? Du kannst deine Wahl hier ändern.', 'Erlauben', 'Ablehnen', 'Erlaubt', 'Aus', 'Datenschutz', '-de']
  }[lang];
  function read() {
    try { return localStorage.getItem(key); } catch { return null; }
  }
  const box = document.createElement('section');
  box.id = 'web-preferences';
  box.setAttribute('aria-label', title);
  box.innerHTML = '<strong></strong><p></p><a></a><div><button type="button"></button><button type="button"></button></div><output></output>';
  box.querySelector('strong').textContent = title;
  box.querySelector('p').textContent = body;
  box.querySelector('a').href = 'privacy' + suffix + '.html#web-analytics';
  box.querySelector('a').textContent = policy;
  document.querySelector('footer').before(box);
  const [yes, no] = box.querySelectorAll('button');
  yes.textContent = allow;
  no.textContent = decline;
  let loaded = false;
  function eligible() {
    return location.origin === 'https://mitkarte.app' &&
      /^\/(?:index(?:-en|-de)?\.html)?$/.test(location.pathname) &&
      !location.search && /^(#(cards|lumi|notes|exam|story))?$/.test(location.hash);
  }
  function apply(value) {
    yes.setAttribute('aria-pressed', String(value === 'yes'));
    no.setAttribute('aria-pressed', String(value === 'no'));
    box.querySelector('output').textContent = value === 'yes' ? enabled : disabled;
    if (loaded && (value !== 'yes' || !eligible())) return location.reload();
    if (loaded || value !== 'yes' || !eligible()) return;
    loaded = true;
    const script = document.createElement('script');
    script.src = 'https://tracker.metricool.com/resources/be.js';
    script.referrerPolicy = 'no-referrer';
    script.onload = () => {
      if (read() === 'yes' && eligible()) {
        window.beTracker?.t({hash:'e8ad60551c3854e3b4c12eeba8e36fd1'});
      }
    };
    document.head.appendChild(script);
  }
  function choose(value) {
    try { localStorage.setItem(key, value); }
    catch {
      box.querySelector('output').textContent = {tr:'Tercih kaydedilemedi.',en:'Choice could not be saved.',de:'Auswahl konnte nicht gespeichert werden.'}[lang];
      return;
    }
    apply(read());
  }
  yes.onclick = () => choose('yes');
  no.onclick = () => choose('no');
  addEventListener('storage', () => apply(read()));
  addEventListener('pageshow', () => apply(read()));
  addEventListener('hashchange', () => { if (loaded && !eligible()) location.reload(); });
  apply(read());
})();
