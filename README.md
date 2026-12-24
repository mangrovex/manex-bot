# MANEX-BOT | Documentación pública

Portal en español del proyecto de robótica empresarial de Manexware. Objetivo: publicar en https://mangrovex.github.io/manex-bot/ (no confirmado en producción).

## Desarrollo en Mac / PyCharm

Requisitos: Node.js 24 y npm.

```bash
npm ci
npm run dev
npm run build
npm test
npm run preview
```

Abrir la URL de desarrollo mostrada por Astro con el prefijo /manex-bot/. Las páginas se mantienen en src/content/docs y los recursos públicos en public. Las imágenes originales y el logo se conservan sin redibujarlos.

## Publicación en GitHub Pages

La consulta al repositorio exacto mangrovex/manex-bot devolvió 404. No se modificaron repositorios externos. Antes de publicar, confirmar si existe y si la cuenta tiene acceso de escritura y administración. Si no existe, crearlo en la cuenta correcta y seleccionar visibilidad pública para Pages público. Si existe, clonar primero y conservar el historial; integrar estos archivos en una rama y revisar conflictos.

Para un repositorio nuevo vacío:

```bash
git init -b main
git add .
git commit -m "docs: portal inicial de MANEX-BOT"
git remote add origin https://github.com/mangrovex/manex-bot.git
git push -u origin main
```

En Settings > Pages > Build and deployment > Source, elegir GitHub Actions. Ejecutar el workflow desde Actions si el primer push ocurrió antes de elegir esa fuente. Verificar la URL reportada por el workflow y las rutas e imágenes. Revisar visibilidad, propiedad intelectual y permisos de Pages antes de publicar. No usar force push ni cambiar permisos de repositorios existentes.

## Estado del producto

El ZIP V0.1 es una geometría conceptual de 250 mm, no una carcasa funcional. El objetivo de 400 mm es una hipótesis de diseño. No existe hardware ensamblado ni IA validada físicamente. Consultar la bitácora, el roadmap y AGENTS.md.
