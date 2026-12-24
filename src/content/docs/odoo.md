---
title: Integración Odoo
description: Consultas empresariales controladas.
---
**Estado: plan de integración con Odoo 19/20, pendiente de implementación.**

## MVP empresarial

- Consultar reuniones, tareas y documentos autorizados.
- Consultar facturación agregada y cuentas vencidas de la empresa permitida.
- Explicar procesos con documentación funcional, diferenciando hechos de inferencias.

## Arquitectura de acceso

La identidad del usuario se verifica mediante una sesión autorizada, no por reconocer su voz. El gateway recibe una solicitud estructurada, valida esquema y permisos, consulta Odoo mediante una cuenta de servicio restringida y devuelve únicamente datos permitidos. No ejecutar código ni consultas arbitrarias generadas por el LLM.

El filtrado multiempresa y las reglas de acceso deben respetarse en servidor. Registrar correlación, herramienta, resultado y usuario sin datos personales innecesarios. Las escrituras quedan fuera del MVP; una fase posterior requerirá confirmación explícita, permisos y auditoría.

## Pruebas de aceptación

- Usuario sin autorización no obtiene información financiera.
- Empresa A no puede consultar datos de empresa B.
- Una instrucción maliciosa en un documento no altera los permisos.
- Caída de Odoo produce una respuesta clara, no cifras inventadas.
