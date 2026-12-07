/* OozWatch: new-item alerts for the Ooz admin apps.
   In the Android app (window.OozNotify) the phone checks the server about every 15 minutes, even when the app is closed,
   and shows a notification when a watched number grows. While the app or web page is open it also checks every minute.
   In a browser, system notifications show only while the page is open (after the owner allows them). */
(function () {
'use strict';
const nat = () => window.OozNotify && typeof window.OozNotify.config === 'function';
const num = (o, path) => { for (const k of path.split('.')) { if (!o || typeof o !== 'object') return 0; o = o[k]; } return typeof o === 'number' ? o : Number(o) || 0; };
function make(opts) {
  // opts: { key: storage prefix, items: [{path, title, text}], request: () => ({url, headers, body}) | null }
  const LSK = opts.key + '.seen';
  let last = null; try { last = JSON.parse(localStorage.getItem(LSK) || 'null'); } catch (e) { }
  const W = {
    native: nat,
    browserOk: () => !nat() && 'Notification' in window,
    browserOn: () => 'Notification' in window && Notification.permission === 'granted',
    async askBrowser() { if (!('Notification' in window)) return false; return (await Notification.requestPermission()) === 'granted'; },
    arm() {
      if (!nat()) return;
      const r = opts.request(); if (!r) return W.off();
      try { window.OozNotify.config(JSON.stringify({ url: new URL(r.url, location.href).href, headers: r.headers || {}, body: r.body, items: opts.items })); } catch (e) { }
    },
    off() { if (nat()) try { window.OozNotify.config(''); } catch (e) { } try { localStorage.removeItem(LSK); } catch (e) { } last = null; },
    // call with every server answer that holds the watched numbers; returns the items that grew since last time
    saw(resp) {
      const vals = {}; for (const it of opts.items) vals[it.path] = num(resp, it.path);
      const grown = last ? opts.items.filter(it => vals[it.path] > (last[it.path] || 0)).map(it => ({ title: it.title, text: it.text.replace('{n}', vals[it.path]) })) : [];
      last = vals; try { localStorage.setItem(LSK, JSON.stringify(vals)); } catch (e) { }
      if (nat()) try { window.OozNotify.seen(JSON.stringify(vals)); } catch (e) { }
      if (grown.length && !nat() && document.hidden && W.browserOn()) for (const g of grown) try { new Notification(g.title, { body: g.text, icon: opts.icon, tag: opts.key + g.title, lang: 'ar', dir: 'rtl' }); } catch (e) { }
      return grown;
    },
    // check every minute while open; onGrow(grown) runs when something new arrived
    poll(fetchFn, onGrow, ms) {
      clearInterval(W._t);
      W._t = setInterval(async () => { try { const r = await fetchFn(); if (!r) return; const g = W.saw(r); if (g.length) onGrow(g); } catch (e) { } }, ms || 60000);
    },
  };
  return W;
}
window.OozWatch = { make };
})();
