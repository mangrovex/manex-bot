---
title: Electrónica
description: Lista preliminar de componentes y pruebas de banco.
---
**Estado: propuesta; componentes no adquiridos ni ensamblados.**

| Componente candidato | Función | Validación pendiente |
|---|---|---|
| Raspberry Pi 5, 8 GB | Coordinador Linux | Refrigeración y consumo |
| ESP32-S3 | Control de periféricos | Interfaz serial y watchdog |
| Micrófono USB tipo array | Captura de voz | Ruido, eco, distancia |
| Pantallas GC9A01 (2) | Ojos digitales | Tamaño, interfaz y corriente |
| Servos | Cabeza y brazos | Par, corriente, recorrido |
| Altavoz y amplificador | Voz de respuesta | Compatibilidad y realimentación |
| Cámara opcional | Visión | Consentimiento e indicador |
| LEDs y controles | Estado y privacidad | Desconexión física del micro |
| Alimentación externa | Energía | Potencia, protecciones y cables |

## Alimentación y control

Separar las ramas de potencia de actuadores y lógica; dimensionar fuentes, cables y protecciones después de medir picos y régimen. No alimentar servos directamente desde los pines de la Raspberry Pi. No conectar la red eléctrica a una carcasa impresa: utilizar adaptadores externos certificados, según las especificaciones del fabricante.

Se propone comunicación USB serial con el ESP32, y parada segura de movimiento ante timeout o pérdida de energía. Cualquier movimiento físico debe probarse primero sin carga y con limitación de recorrido.

## Secuencia de validación

Arranque estable → captura y reproducción de audio → ojos digitales → control independiente de servos → mediciones de corriente y calor → integración mecánica.
