---
source_file: clase-anterior-cowork-part2-final.md
source_type: article
ingested_at: 2026-08-25
---

# Clase anterior — "Cowork: Artifacts, conocimiento y extensiones" (final.md, 2026-08-04)

## Provenance
- Original location: research/articles/clase-anterior-cowork-part2-final.md (canónico: talks/claude-cowork-part2/final.md)
- Format: markdown (final.md de Talksmith, 5 secciones + conclusiones)
- Author / source (if known): Paulo Veiga, Marco Sorondo, Claudio Righetti
- Date of original (if known): 2026-08-04

## Key claims
Fuente de referencia para el RECAP y para no repetir contenido. Lo que la cohorte ya vio:
- **Sección 1 — Quiz** (Slido): 5 distinciones ya evaluadas: delegar vs chatear; por qué `.md`; búsqueda web vs Connector; sobre qué trabaja Cowork (contexto del Project + recursos autorizados); cuándo crear una Skill.
- **Sección 2 — Conocimiento Persistente**: la arquitectura del contexto (Project como límite; archivos = fuente de verdad auditable, Instructions = contrato de trabajo, Memory = continuidad); criterio datos/procedimiento/continuidad; tabla comparativa archivos/Instructions/Skills/Memory.
- **Sección 3 — Artifacts**: Chat vs Cowork Artifact; ciclo de vida (crear→iterar→disponibilizar→abrir→retirar); compartir por plan (Cowork Artifact solo Team/Enterprise, dentro de la org); permisos al refrescar; credenciales por persona ("el Artifact consulta con las credenciales de quien lo abre").
- **Sección 4 — Plugins**: ya definidos como paquete de 4 componentes (Skills, Connectors/MCP, Agents, Hooks); evaluación antes de instalar (origen, accesos, componentes, distribución); políticas de administrador (default/disponible/oculto/obligatorio); los 11 plugins de Anthropic + directorio con +100.
- **Sección 5 — Claude Code** (bonus): elegir superficie (chat/Cowork/Code), qué es software, ejecución y deployment, ciclo leer→entender→planear→editar→probar, revisión de producto vs técnica.
- Conclusiones: "cuatro decisiones" — dónde vive cada pieza de contexto, qué tipo de Artifact, qué plugin instalar, qué encargar a Claude Code.

## Definitions and terminology
La cohorte ya maneja: Project, Instructions, Memory, Skill, Connector (= servidor MCP), Artifact (Chat/Cowork), plugin (4 componentes), superficie (chat/Cowork/Code), fuente de verdad, contrato de trabajo.

## Evidence and examples
- El quiz Slido como formato de apertura ya usado (la clase nueva puede repetir el recurso o variar).
- La tabla "archivos/Instructions/Skills/Memory" es el antecedente directo de la distinción estático/dinámico: los "archivos como fuente de verdad" de esa clase son el conocimiento del equipo, pero versionado a mano.

## Inconsistencies / open questions
- **Solapamiento a evitar**: los plugins ya fueron dictados (sección 4 completa, incluida gobernanza Team/Enterprise). La clase nueva los retoma solo como concepto de "paquete de trabajo compartible" — recap de una lámina, no re-enseñanza.
- Puentes naturales para la clase nueva: (a) "archivos = fuente de verdad" → ¿y cuando esa fuente de verdad la editan varios?; (b) "credenciales por persona" en Artifacts → misma lógica de identidad en el workspace firmado; (c) la sección Claude Code presentó "repositorio: carpeta versionada, quién cambió qué, volver atrás" — el vocabulario git-like ya fue sembrado.

## Images / diagrams
(el final.md referencia imágenes en talks/claude-cowork-part2/images/ — no copiadas: fuente de solo referencia, las láminas nuevas no las reutilizan)

## Raw / preserved excerpts
> **Claim:** Cowork funciona como un entorno de trabajo cuando el equipo ubica cada pieza de contexto en su lugar, conserva en Artifacts los resultados que va a consultar de nuevo, evalúa las extensiones que instala y delega la construcción de software con plan y revisión.

> | Término | Qué significa | [...] | Repositorio | La carpeta versionada donde vive el código y su historia |

> - **Conocimiento Persistente** - datos en archivos; procedimientos en Instructions o Skills; Memory para continuidad.
