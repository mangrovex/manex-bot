---
title: Arquitectura
description: Capas y límites del robot conversacional.
---
**Estado: arquitectura propuesta, sin integración validada.**

## Contexto y componentes

| Capa | Responsabilidad |
|---|---|
| Usuario | Preguntas por voz y controles de privacidad |
| Edge — Raspberry Pi 5 | Captura, reproducción, activación, diálogo y estado |
| Controlador — ESP32-S3 | Ojos digitales, LED, servos y sensores |
| IA | Proveedor local o nube, seleccionado por política |
| Gateway — FastAPI | Identidad, herramientas, validación y auditoría |
| Servicios empresariales | Zato, RabbitMQ, Temporal, Odoo y BI (fases posteriores) |

```text
Usuario <-> audio <-> Raspberry Pi <-> IA
                          |
                          +-- serial USB --> ESP32 --> ojos/LED/servos
                          |
                          +-- HTTPS --> Gateway --> Odoo (lectura)
                                           |
                                           +-- Zato / RabbitMQ / Temporal
```

Para el MVP se propone eliminar dependencias de middleware en la ruta crítica de voz. RabbitMQ se incorporará al dominio de integración empresarial, Temporal para operaciones duraderas y Zato como capa de integración, evitando que un fallo de estos servicios bloquee un saludo local.

## Decisiones iniciales

- Separar electrónica de movimiento del ordenador principal.
- Proveedores de IA intercambiables; Mac M4 con MLX/Ollama como alternativa.
- El robot no tendrá credenciales administrativas del ERP.
- El controlador detendrá movimientos al perder comunicación; el gateway validará herramientas y permisos.
- Operación básica sin Odoo y degradación segura cuando no haya acceso a Internet.

## Interfaces propuestas

Mensajes de estado versionados: `idle`, `listening`, `thinking`, `speaking`, `muted`, `error`. Cada comando de movimiento debe tener identificador, límites, vencimiento y confirmación del controlador. Una orden vencida no se ejecuta.

La futura prueba E2E comprobará voz, respuesta, cambio de estado, desconexión, cancelación y privacidad.
