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
 assert.match(html, /<a[^>]*class="site-title [^"]*"[^>]*>.*?<span[^>]*>manex-bot 9369<\/span>/s, file);
 const title = html.match(/<a[^>]*class="site-title [^"]*"[^>]*>(.*?)<\/a>/s)?.[1];
 assert.doesNotMatch(title, /<img\b/, file);
 const mentions = html.match(/<a[^>]*href="https:\/\/www\.manexware\.com\/"[^>]*>Manexware<\/a>/g);
 assert.equal(mentions?.length, ['', 'bitacora', 'descargas'].includes(route) ? 2 : 1, file);
 for (const url of ['https://www.manexware.com/', 'https://mangrovex.github.io/']) {
  assert.ok(html.includes(`href="${url}"`), `${file}: ${url}`);
 }
 for (const m of html.matchAll(/(?:href|src)="(\/manex-bot\/[^"#?]*)"/g)) {
  const p=decodeURI(m[1].slice(base.length)).replace(/^\/+/,'');
  const target=path.join(root,p);
  assert.ok(fs.existsSync(target)||fs.existsSync(path.join(target,'index.html')), `${file}: ${m[1]}`);
 }
}
assert.ok(fs.statSync(path.join(root,'downloads/MANEX-BOT_V0.1.zip')).size>1e6);
console.log(`${routes.length} rutas verificadas y referencias locales existentes.`);
for (const name of ['robot','plano','ficha','ingenieria','arquitectura']) {
 const svg=fs.readFileSync(path.join(root,'images',name+'.svg'),'utf8');
 assert.ok(svg.includes('manex-bot 9369'));
 for (const file of ['src/assets/nombre-9369.png', 'public/images/'+name+'.png']) {
  assert.ok(svg.includes(fs.readFileSync(file).toString('base64')),file);
 }
 for (const page of ['galeria','descargas']) {
  assert.ok(fs.readFileSync(path.join(root,page,'index.html'),'utf8').includes('/images/'+name+'.svg'));
 }
}
