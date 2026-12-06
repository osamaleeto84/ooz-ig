/* Bridge to the Android or Windows host (window.OozNative). In a plain browser the same calls fall back to the browser. */
(function () {
'use strict';
const host = window.OozNative; let next = 1; const wait = new Map();
window.OozBridgeResult = r => { const w = wait.get(r.id); if (!w) return; wait.delete(r.id); if (r.error) w.reject(new Error(r.error)); else w.resolve(r.result); };
const call = (method, payload) => new Promise((resolve, reject) => { const id = next++; wait.set(id, { resolve, reject }); host.call(JSON.stringify({ id, method, payload: payload || {} })); });
let can = {}; try { can = window.OozNativeCan || (host && typeof host.caps === 'function' ? JSON.parse(host.caps()) : {}); } catch (e) { can = {}; }
const N = { native: !!host, can };
N.copy = async text => { if (host && can.copy) return call('copy', { text }); try { await navigator.clipboard.writeText(text); return true; } catch (e) { return false; } };
N.openUrl = async url => { if (host && can.openUrl) return call('openUrl', { url }); window.open(url, '_blank', 'noopener'); return true; };
// a stable id of this device: Android's id on the phone, a random id kept by the browser elsewhere
N.deviceId = () => {
  try { if (host && can.deviceId && typeof host.deviceId === 'function') { const d = host.deviceId(); if (d) return 'and-' + d; } } catch (e) { }
  let d = ''; try { d = localStorage.getItem('ig.device') || ''; } catch (e) { }
  if (!d) { d = (host ? 'win-' : 'web-') + Array.from(crypto.getRandomValues(new Uint8Array(12)), b => b.toString(16).padStart(2, '0')).join(''); try { localStorage.setItem('ig.device', d); } catch (e) { } }
  return d;
};
N.deviceName = () => { try { if (host && can.deviceName && typeof host.deviceName === 'function') return host.deviceName(); } catch (e) { } return /Android/.test(navigator.userAgent) ? 'Android' : /Windows/.test(navigator.userAgent) ? 'Windows' : 'Browser'; };
window.N = N;
})();
