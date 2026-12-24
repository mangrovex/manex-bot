---
title: Diseño mecánico
description: Carcasa funcional modular y requisitos de fabricación.
---
**Estado: concepto.** Altura objetivo aproximada: 400 mm, sujeta a mediciones y estabilidad. El STL anterior de 250 mm es únicamente una figura estática.

![Lámina conceptual de despiece](/manex-bot/images/plano.png)

## Módulos previstos

| Zona | Requisito |
|---|---|
| Cabeza | Soportes desmontables para pantallas, micrófono y cámara opcional |
| Cuello | Eje y alojamiento de actuadores; tope de giro y paso de cables |
| Torso | Bandeja extraíble para Raspberry Pi y ESP32; acceso al almacenamiento |
| Pecho | Altavoz aislado del micrófono e isotipo oficial |
| Espalda | Tapa de servicio, entradas y salidas de aire, pasacables |
| Brazos | Articulaciones con protección de pellizcos y desconexión de mantenimiento |
| Base | Apoyo estable, alimentación externa, acceso al interruptor |

## Ingeniería antes de imprimir

1. Congelar referencias de placa, refrigerador, pantallas, conectores y fuente.
2. Medir dimensiones, tornillos, recorridos y radios de curvatura de cables.
3. Construir CAD paramétrico con envolventes, holguras y ubicación del centro de masa.
4. Imprimir cupones de ajuste y realizar prueba de acceso a conectores.
5. Verificar ventilación, resistencia de soportes, temperatura y estabilidad con el conjunto equipado.
6. Generar STL por pieza, 3MF con perfil de impresora y manual de montaje.

PETG y PLA+ son candidatos; la elección depende de temperatura, resistencia y parámetros de impresión. Ninguna lámina generada es un plano certificado.
