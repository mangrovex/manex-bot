import { readFileSync } from 'node:fs';

// Posición del título en cada lámina original de 1536 × 1024.
const titulos = {
  ficha: [535, 35, 277],
  ingenieria: [475, 26, 272],
  arquitectura: [473, 20, 261],
  plano: [451, 19, 269],
  robot: [132, 1552, 760],
};

export function getStaticPaths() {
  return Object.keys(titulos).map(diseno => ({ params: { diseno } }));
}

function png(path) {
  return 'data:image/png;base64,' + readFileSync(path).toString('base64');
}

export function GET({ params: { diseno } }) {
  const [x, y, w] = titulos[diseno];
  const h = w * 83 / 507;
  const [width, height] = diseno === 'robot' ? [1024, 1536] : [1536, 1024];
  const total = diseno === 'robot' ? 1692 : height;
  // Las dos capas viajan en el archivo para poder abrirlo sin conexión.
  return new Response(`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
    width="${width}" height="${total}" viewBox="0 0 ${width} ${total}">
    <title>manex-bot 9369 · ${diseno}</title>
    <image width="${width}" height="${height}" xlink:href="${png('public/images/'+diseno+'.png')}"/>
    <rect x="${x}" y="${y}" width="${w}" height="${h}" fill="white" rx="5"/>
    <image x="${x}" y="${y}" width="${w}" height="${h}" xlink:href="${png('src/assets/nombre-9369.png')}"/>
  </svg>`, { headers: { 'Content-Type': 'image/svg+xml' } });
}
