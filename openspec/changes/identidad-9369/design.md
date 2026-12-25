## Context
Las láminas incluyen texto técnico y la figura tiene fondo transparente.

## Goals / Non-Goals
Mantener proporciones y versiones sin modificar los originales ni los archivos de fabricación.

## Decisions
Astro compone SVG autónomos con la ilustración y el rótulo originales. Las coordenadas se definen por lámina. En la figura se amplía el lienzo bajo las suelas.

## Risks / Trade-offs
La codificación base64 aumenta el tamaño de descarga. Revisar el encuadre si cambia alguna lámina.
