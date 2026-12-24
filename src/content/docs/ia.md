---
title: Inteligencia artificial
description: Diseño de la conversación y del procesamiento híbrido.
---
**Estado: diseño.** No existe todavía una aplicación conversacional ejecutada en el robot.

## Flujo

1. El modo silencioso físico prevalece sobre cualquier orden de software.
2. Activación por palabra clave (por ejemplo «Manex») o botón.
3. Detección de voz y captura de la intervención.
4. Envío al proveedor autorizado; nunca enviar audio si el modo privacidad está activo.
5. Diálogo con IA, herramientas acotadas y verificación del resultado.
6. Respuesta por altavoz, estado visual y posibilidad de cancelar.

## Implementaciones candidatas

- openWakeWord o activación mediante botón si no se valida la palabra clave.
- Whisper local o API de transcripción; Piper u otro proveedor de voz.
- API conversacional en tiempo real para nube; MLX u Ollama en el Mac M4 para pruebas locales.
- RAG sobre documentación autorizada; citas a fuentes y separación por usuario/empresa.

No se promete ejecución de modelos grandes en Raspberry Pi. Las pruebas determinarán latencia y memoria.

## Criterios propuestos

Registrar latencia por etapa (p50/p95), errores de reconocimiento y tasa de interrupción correcta en español. Probar desconexión, ruido de oficina, preguntas ambiguas y cancelación. No retener grabaciones por defecto.
