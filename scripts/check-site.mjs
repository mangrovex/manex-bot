import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
const root='dist', base='/manex-bot';
const routes=['','bitacora','arquitectura','mecanica','electronica','ia','odoo','seguridad','roadmap','galeria','descargas','contribuir'];
for (const route of routes) {
 const file=path.join(root,route,'index.html');
 assert.ok(fs.existsSync(file),file);
 const html=fs.readFileSync(file,'utf8');
 assert.match(html,/<html[^>]+lang="es"/);
 for (const m of html.matchAll(/(?:href|src)="(\/manex-bot\/[^"#?]*)"/g)) {
  const p=decodeURI(m[1].slice(base.length)).replace(/^\/+/,'');
  const target=path.join(root,p);
  assert.ok(fs.existsSync(target)||fs.existsSync(path.join(target,'index.html')), `${file}: ${m[1]}`);
 }
}
assert.ok(fs.statSync(path.join(root,'downloads/MANEX-BOT_V0.1.zip')).size>1e6);
console.log(`${routes.length} rutas verificadas y referencias locales existentes.`);
