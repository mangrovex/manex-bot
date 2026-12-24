---
title: Seguridad y privacidad
description: Controles desde el diseño físico y digital.
---
## Riesgos y controles propuestos

| Riesgo | Control |
|---|---|
| Escucha no deseada | Interruptor físico, estado visible, sin grabación persistente por defecto |
| Acceso a Odoo sin permiso | Autenticación independiente de la voz, mínimo privilegio, aislamiento multiempresa |
| Inyección de instrucciones | Datos externos no confiables, herramientas permitidas, esquemas y autorización de servidor |
| Fuga de secretos | Credenciales fuera del código y de GitHub Pages; rotación y TLS |
| Ejecución remota o firmware alterado | Actualizaciones verificadas, configuración endurecida, red segmentada |
| Movimiento inesperado | Límites, timeout, parada física y diseño anti-pellizco |
| Exceso térmico | Ventilación, mediciones y corte seguro según componentes |

La documentación pública nunca debe contener tokens, información de clientes, grabaciones, datos privados o direcciones internas de producción. La visión será opcional y estará desactivada por defecto.

## Verificación

Modelar amenazas antes del prototipo conectado. Mantener pruebas de autenticación, aislamiento, manejo de errores, desconexión y movimiento seguro. Revisar dependencias de software antes de liberar cada versión. Estos son requisitos, no controles ya implementados.
