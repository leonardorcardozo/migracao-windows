#!/usr/bin/env node
// Renderiza um reel em HTML (1080x1920) para MP4, quadro a quadro.
// Sem dependências: usa o Google Chrome (headless, via DevTools Protocol) e o ffmpeg.
//
// Uso:
//   node render.mjs reel.html [--out reel.mp4] [--fps 30] [--duration 20]
//                             [--audio trilha.mp3] [--cover 1.2] [--preview]
//
// O HTML precisa definir window.REEL = { duration: <segundos> } (ou use --duration).
// O tempo é controlado assim: todas as animações CSS/Web Animations são pausadas e
// posicionadas em t; se a página tiver window.REEL.seek(t), ela também é chamada
// (para contadores, canvas etc.). Não use setTimeout/setInterval para animar.

import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve, dirname, basename, extname } from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
if (!args[0] || args[0].startsWith('--')) {
  console.error('uso: node render.mjs reel.html [--out reel.mp4] [--fps 30] [--duration s] [--audio arq] [--cover s] [--preview]');
  process.exit(2);
}
const opt = (name, def) => { const i = args.indexOf('--' + name); return i > -1 ? args[i + 1] : def; };
const flag = (name) => args.includes('--' + name);

const input = resolve(args[0]);
if (!existsSync(input)) { console.error('arquivo não encontrado: ' + input); process.exit(2); }
const out = resolve(opt('out', join(dirname(input), basename(input, extname(input)) + '.mp4')));
const preview = flag('preview');
const fps = Number(opt('fps', preview ? 10 : 30));
const audio = opt('audio', null);
const W = 1080, H = 1920;
const CHROME = process.env.CHROME_BIN || ['google-chrome', 'chromium', 'chromium-browser', 'google-chrome-stable'].find(Boolean);

const profile = mkdtempSync(join(tmpdir(), 'reels-chrome-'));
const chrome = spawn(CHROME, [
  '--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`,
  '--hide-scrollbars', '--mute-audio', '--disable-gpu', '--force-device-scale-factor=1',
  '--allow-file-access-from-files', `--window-size=${W},${H}`, 'about:blank',
], { stdio: ['ignore', 'ignore', 'pipe'] });

const cleanup = () => { try { chrome.kill('SIGKILL'); } catch {} try { rmSync(profile, { recursive: true, force: true }); } catch {} };
process.on('exit', cleanup);
process.on('SIGINT', () => process.exit(130));

const wsBrowser = await new Promise((ok, fail) => {
  let buf = '';
  const t = setTimeout(() => fail(new Error('o Chrome não abriu em 20 s')), 20000);
  chrome.stderr.on('data', (d) => {
    buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/);
    if (m) { clearTimeout(t); ok(m[1]); }
  });
  chrome.on('exit', (c) => fail(new Error('o Chrome fechou (código ' + c + ')')));
});
const port = new URL(wsBrowser).port;
const targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
const page = targets.find((t) => t.type === 'page');

const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((ok, fail) => { ws.onopen = ok; ws.onerror = fail; });
let seq = 0; const pending = new Map(); const listeners = new Map();
ws.onmessage = (e) => {
  const msg = JSON.parse(e.data);
  if (msg.id && pending.has(msg.id)) {
    const { ok, fail } = pending.get(msg.id); pending.delete(msg.id);
    msg.error ? fail(new Error(msg.error.message)) : ok(msg.result);
  } else if (msg.method && listeners.has(msg.method)) listeners.get(msg.method)(msg.params);
};
const send = (method, params = {}) => new Promise((ok, fail) => {
  const id = ++seq; pending.set(id, { ok, fail }); ws.send(JSON.stringify({ id, method, params }));
});
const evaluate = async (expression) => {
  const r = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error('erro na página: ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
  return r.result.value;
};

await send('Page.enable');
await send('Runtime.enable');
const errors = [];
listeners.set('Runtime.exceptionThrown', (p) => errors.push(p.exceptionDetails?.exception?.description || p.exceptionDetails?.text));
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
const loaded = new Promise((ok) => listeners.set('Page.loadEventFired', ok));
await send('Page.navigate', { url: pathToFileURL(input).href });
await loaded;
await evaluate('document.fonts.ready.then(() => true)');

const duration = Number(opt('duration', 0)) || await evaluate('(window.REEL && window.REEL.duration) || 0');
if (!duration) { console.error('defina window.REEL = { duration: N } no HTML ou passe --duration'); process.exit(2); }

// Pausa tudo e cria a função de posicionar o tempo.
await evaluate(`(() => {
  window.__seek = async (t) => {
    for (const a of document.getAnimations()) { a.pause(); a.currentTime = t * 1000; }
    if (window.REEL && typeof window.REEL.seek === 'function') window.REEL.seek(t);
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  };
  return true;
})()`);

const frames = Math.round(duration * fps);
const ffArgs = ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-'];
if (audio) ffArgs.push('-i', resolve(audio), '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest');
ffArgs.push('-c:v', 'libx264', '-preset', preview ? 'veryfast' : 'medium', '-crf', preview ? '28' : '18',
  '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', String(fps), '-movflags', '+faststart', out);
const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'inherit', 'inherit'] });
const ffDone = new Promise((ok, fail) => ff.on('exit', (c) => (c === 0 ? ok() : fail(new Error('ffmpeg saiu com código ' + c)))));

const t0 = Date.now();
for (let i = 0; i < frames; i++) {
  await evaluate(`window.__seek(${(i / fps).toFixed(5)})`);
  const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: preview ? 80 : 95, captureBeyondViewport: false });
  if (!ff.stdin.write(Buffer.from(shot.data, 'base64'))) await new Promise((r) => ff.stdin.once('drain', r));
  if (i % fps === 0) process.stderr.write(`\rquadro ${i}/${frames}`);
}
ff.stdin.end();
await ffDone;
process.stderr.write(`\rquadro ${frames}/${frames}\n`);

// Capa (primeiro quadro ou o tempo pedido).
const coverAt = Number(opt('cover', 0));
await evaluate(`window.__seek(${coverAt})`);
const cover = await send('Page.captureScreenshot', { format: 'jpeg', quality: 95 });
const coverPath = out.replace(/\.mp4$/i, '') + '-capa.jpg';
writeFileSync(coverPath, Buffer.from(cover.data, 'base64'));

if (errors.length) console.error('avisos da página:\n- ' + errors.slice(0, 5).join('\n- '));
console.log(JSON.stringify({ video: out, capa: coverPath, duracao_s: duration, fps, quadros: frames, segundos_de_render: Math.round((Date.now() - t0) / 1000) }));
ws.close();
process.exit(0);
