---
topic: OpuLens, el workspace compartido y versionado cross-AI, su mecánica de trabajo seguro y su rol en clase como implementación del repositorio de equipo
language: Español
sources:
  - talk: ia-para-equipos
    date: 2026-08-28
    contributed: La presentación de OpuLens como implementación del repositorio independiente, la mecánica leer-antes-de-editar con conflictos seguros, la firma por acción, la demo cross-AI y cross-device de un solo presentador, y la tabla de escenarios resueltos.
last_updated: 2026-08-28
---

# OpuLens: el workspace compartido del equipo

OpuLens (https://opulens.technology) es un workspace de documentos compartido y versionado, conectable por MCP desde Claude, ChatGPT o cualquier IA compatible. Implementa el repositorio de equipo (ver [`../equipos-aumentados-y-conocimiento-compartido/index.md`](../equipos-aumentados-y-conocimiento-compartido/index.md)) con la misma metodología que usan los programadores cuando combinan GitHub con IAs, operada chateando.

## Las cuatro propiedades

- **Documentos versionados**: cada cambio es una versión nueva con autor, momento y resumen; nada se pierde en silencio, los borrados son blandos y reversibles.
- **Cross-AI**: el mismo workspace desde cualquier IA con MCP; los vendor projects no pueden (silos por diseño).
- **Cross-device**: computadora, web o teléfono, el mismo estado vivo.
- **La firma**: toda acción exige el nombre real de la persona; la IA nunca firma como "Claude". El historial es el registro del equipo y vale por sus firmas.

## La mecánica de trabajo seguro

1. Leer antes de editar: la IA edita sobre la versión que leyó.
2. Si alguien editó en el medio hay **conflicto, no pisada**: se relee y se reaplica.
3. Cada edición deja un resumen con contenido ("agregué la sección de riesgos", no "update").
4. Todo se recupera: historial completo por documento.

Sin fricción de entrada: se conecta el workspace del equipo sin credenciales por persona y sin costo por asiento — la barrera es agregar un conector, nada más.

## La demo que funciona en clase

Un solo presentador: edita un documento desde Claude en la computadora proyectada (firmado), abre ChatGPT en su celular y el cambio ya está; edita desde el teléfono, muestra el historial con ambos resúmenes y remata revirtiendo la última edición. Una demo, dos pruebas: cross-AI y cross-device. Requiere el documento de demo precargado y el celular ya conectado.

## Estado del producto (2026-08)

13 herramientas MCP (documentos, archivos con extracción de texto, historial, actividad org-wide con filtro `since`, búsqueda). Instancias aisladas aprovisionables en ~3 minutos (`provision-instance.sh`). Pendientes conocidos: herramienta dedicada de reversión (hoy: leer versión + editar), permisos por miembro (en camino), identidad configurable por instancia.

## References

- [`../../talks/ia-para-equipos/research/corpus/opulens-get-started.md.md`](../../talks/ia-para-equipos/research/corpus/opulens-get-started.md.md). La guía de bienvenida del conector, capturada íntegra.
- [`../../missions/Enterprise/dev-brief-opulens.md`](../../missions/Enterprise/dev-brief-opulens.md). El brief de simulación de la misión contra la implementación actual.
- [`../../missions/Enterprise/seed/README-seed.md`](../../missions/Enterprise/seed/README-seed.md). La precarga de instancias para la clase.
