# Paperclip — análisis de Ry Walker (lectura asistida, no verbatim)

_Source: <https://rywalker.com/research/paperclip>_
_ADVERTENCIA: no es una captura verbatim (connection reset). Re-verificar toda cifra antes de llevarla a una lámina._

## Qué es

Plataforma open-source (MIT) que orquesta agentes AI con un modelo de jerarquía corporativa. En vez de herramientas AI dispersas, se define un org chart donde los agentes toman roles (CEO, CTO, engineer) y operan de forma autónoma dentro de una gobernanza estructurada.

## Cómo funciona

Agentes con líneas de reporte, presupuestos, "heartbeats" agendados (ciclos de tarea) y delegación por rol. Toda acción queda en el audit trail, los costos tienen tope por agente, y el humano conserva autoridad de aprobación a nivel directorio. Soporta Claude, Codex, Gemini, Cursor y otros bajo una misma estructura.

## Evaluación del analista

Momentum sostenido: de 53.487 a 69.955 estrellas de GitHub entre abril y junio de 2026, releases quincenales y comunidad activa. El reposicionamiento de "zero-human companies" a "managing AI agents for work" se lee como señal de madurez y de apetito enterprise.

## Fortalezas

- Arquitectura agent-agnostic con extensibilidad por plugins
- Audit trails completos y control de costos
- Aislamiento multi-company en un solo deployment
- Buen diseño de UX y base de contribuidores activa

## Debilidades

- Tres meses de vida al momento del análisis
- Liderazgo seudónimo y sin financiamiento; bus factor alto
- 4.953 issues abiertos contra 105 contribuidores históricos
- Solo self-hosted; no hay entidad comercial que dé soporte

## Para quién

Operadores técnicos cómodos con self-hosting y soporte comunitario. **No apto** para empresas que necesitan responsabilidad de proveedor o SLAs.
