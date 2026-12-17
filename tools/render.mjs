// Renderiza una escena HTML determinista a MP4 9:16 y le une el audio.
// Uso: node tools/render.mjs escena.html [voz.mp3] salida.mp4
// La escena debe definir window.DURATION (segundos) y window.render(t).
import { spawn, execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import path from 'node:path';

// Playwright: local si existe, si no el global (ya instalado en la sesión cloud).
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); }
catch { ({ chromium } = createRequire(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), '_.js'))('playwright')); }

const args = process.argv.slice(2);
if (args.length < 2) {
  console.error('Uso: node tools/render.mjs escena.html [voz.mp3] salida.mp4');
  process.exit(1);
}
const scene = path.resolve(args[0]);
const out = path.resolve(args[args.length - 1]);
const audio = args.length === 3 ? path.resolve(args[1]) : null;
const FPS = Number(process.env.FPS || 30), W = 1080, H = 1920;
const T0 = Number(process.env.T0 || 0); // inicio (s) para pruebas parciales

let duration = Number(process.env.DURATION || 0);
if (audio && !duration) {
  duration = Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', audio]).toString()) + 0.4;
}

const browser = await chromium.launch({ args: ['--no-sandbox', '--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: W, height: H } });
page.on('pageerror', (e) => console.error('PAGEERROR', e.message));
page.on('console', (m) => m.type() === 'error' && console.error('CONSOLE', m.text()));
await page.goto('file://' + scene);
await page.waitForFunction(() => typeof window.render === 'function');
if (!duration) duration = await page.evaluate(() => window.DURATION || 20);

const ffArgs = ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-'];
if (audio) ffArgs.push('-i', audio);
ffArgs.push('-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-r', String(FPS));
if (audio) ffArgs.push('-c:a', 'aac', '-shortest');
ffArgs.push(out);
const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'inherit', 'inherit'] });

const frames = Math.ceil(duration * FPS);
let closed = false;
const done = new Promise((r) => ff.on('close', () => { closed = true; r(); }));
ff.stdin.on('error', () => {});
for (let i = 0; i < frames && !closed; i++) {
  await page.evaluate((t) => window.render(t), T0 + i / FPS);
  const png = await page.screenshot({ type: 'png' });
  if (closed) break; // ffmpeg ya terminó (-shortest con el audio)
  if (!ff.stdin.write(png)) await Promise.race([new Promise((r) => ff.stdin.once('drain', r)), done]);
}
if (!closed) ff.stdin.end();
await done;
await browser.close();
console.log(`OK ${out} (${duration.toFixed(1)} s, ${frames} frames)`);
