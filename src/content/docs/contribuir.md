---
title: Cómo contribuir
description: Flujo de documentación y revisión.
---
El portal es una bitácora estática construida con Astro y Starlight. El destino previsto es `mangrovex/manex-bot`.

1. Crear una rama de trabajo a partir de la rama principal.
2. Revisar `AGENTS.md` y crear una propuesta OpenSpec cuando cambie el alcance.
3. Añadir o modificar páginas Markdown/MDX en `src/content/docs/`.
4. Ejecutar `npm ci`, `npm run build` y `npm test`.
5. Abrir una PR, revisar evidencia, imágenes, enlaces y seguridad.
6. Tras revisión y publicación, anotar el avance en la bitácora.

Los hitos deben indicar la naturaleza de su evidencia: conceptual, generado, probado en banco o validado en montaje. Las referencias conceptuales no son documentación certificada.
