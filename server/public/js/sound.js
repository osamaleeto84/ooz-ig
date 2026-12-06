/* Clean, short sounds made in the page (Web Audio): soft sine tones with a quick fade, nothing harsh. */
(function () {
'use strict';
let ctx = null, on = true;
try { on = localStorage.getItem('ig.sound') !== '0'; } catch (e) { }
function ac() { if (!ctx) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; ctx = new C(); } if (ctx.state === 'suspended') ctx.resume(); return ctx; }
function tone(freq, start, dur, vol, type) {
  const c = ac(); if (!c) return; const t = c.currentTime + start;
  const o = c.createOscillator(), g = c.createGain(); o.type = type || 'sine'; o.frequency.setValueAtTime(freq, t);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.015); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + dur + 0.05);
}
const S = {
  get on() { return on; },
  set on(v) { on = !!v; try { localStorage.setItem('ig.sound', on ? '1' : '0'); } catch (e) { } },
  tap() { if (on) tone(880, 0, 0.06, 0.05); },
  ok() { if (!on) return; tone(784, 0, 0.18, 0.12); tone(1175, 0.09, 0.28, 0.12); },
  no() { if (!on) return; tone(330, 0, 0.22, 0.10, 'triangle'); tone(262, 0.12, 0.3, 0.09, 'triangle'); },
  done() { if (!on) return; [523, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.11, 0.35, 0.1)); },
};
window.Snd = S;
})();
