---
source_file: mission-faro-es-de-atlas.md
source_type: article
ingested_at: 2026-08-25
---

# Misión: "Faro es de Atlas" — el conocimiento se vuelve del equipo (Parte 3 del arco Faro)

## Provenance
- Original location: research/articles/mission-faro-es-de-atlas.md (canónico: missions/Enterprise/mission.md)
- Format: markdown (enunciado de misión, escrito 2026-08-25 en esta colaboración)
- Author / source (if known): Paulo Veiga · Marco Sánchez Sorondo · Claudio Righetti · Juan Pablo Cosentino
- Date of original (if known): 2026-08-25

## Key claims
- **Historia**: Faro (partes 1-2) fue un éxito, pero todo depende de una persona — Project en su cuenta, carpeta en su disco, decisiones en su cabeza. El jefe: "Si te vas de vacaciones, Atlas se queda ciega. Quiero que Faro sea del equipo." Paraleliza deliberadamente la historia del pasante de la Parte 1: no repetirla.
- La solución es la forma de trabajar de los equipos serios: **espacio común, versionado, cada cambio firmado** — la idea de los equipos de software aplicada al conocimiento de un área de negocio.
- **Roles**: empleado A (dueño histórico de Faro, en Claude) y empleado B (en **ChatGPT**; vale Claude si nadie tiene cuenta, pero se pierde ver dos IAs sobre el mismo conocimiento). C, D... opcionales.
- **Checklist**: cuenta propia por empleado (A Claude, B ChatGPT), saber agregar un conector MCP, Massive disponible. OpuLens no pide credenciales por persona ni pago.
- **M1 — El conocimiento se muda**: primero separar conocimiento (lo que Faro sabe) de procedimientos (lo que Faro hace: las 3 Skills y la tarea del lunes; quedan donde están por ahora); el conocimiento se clasifica en estático (instrucciones, formato, regla de oro) vs dinámico (reportes, análisis, decisiones) y TODO el conocimiento vive en el workspace (estático como documentos de referencia — el Project de A no lo ve B desde ChatGPT —, dinámico como documentos de trabajo). El workspace llega PRECARGADO por la cátedra: trae el 'Pulso semanal' vigente (con tabla apertura/cierre/variación) y, escondida, la skill del pasante; A verifica el pulso y crea 'Instrucciones de Faro' y 'Decisiones de Faro', firmado.
- **M2 — Entra el equipo**: B se conecta desde su IA sin credenciales de A; lee lo migrado; primer aporte firmado; el historial muestra quién, cuándo, con qué resumen.
- **M3 — El incidente: revertir**: uno de los dos empleados comete "el error del viernes": le pide a su IA que prolije el pulso y el signo de una variación queda invertido (ej. YPF -8,2% → +8,2%), sin tocar apertura/cierre, con resumen que no delata nada ('prolijé el formato'). El otro audita por cálculo, confirma en el historial (la firma no busca culpables: permite entender y arreglar) y revierte. Impacto: el directorio leería que el mercado sube cuando cae. Detección **por cálculo** (variación = (cierre − apertura)/apertura), confirmación en el historial, reversión firmada. Ancla: History de Google Docs; sin `pulso_FINAL_v3_AHORA-SI(2).md`.
- **M4 — La herencia del pasante**: Atlas usaba OpuLens desde antes; el pasante subió la skill `auditar-pulso` (recalcular variaciones, verificar fuentes/fechas, disclaimer) y nadie la miró. Encontrarla por búsqueda/historial/firma, leerla y reutilizarla: A la instala como Skill en Claude, B la usa como instrucciones en ChatGPT. El texto viaja; cambia el envase. Moraleja explícita en el enunciado: un procedimiento escrito como documento viaja como conocimiento (cruza persona, tiempo e IA).
- **M5 — El equipo produce**: Canal del equipo (documento de encargos firmados; regla: cada IA lee canal + actividad al abrir sesión); reparto por el canal: un ticker por empleado (YPF y Vista; Tenaris si hay más empleados); análisis firmados con Massive (tip: delegar en subagentes); prueba de comunicación entre IAs (encargo de A, respuesta de B, cross-AI); consolidación auditada con la skill del pasante.
- **M6 — El equipo en piloto automático**: tareas programadas sobre el workspace: A (Claude) el resumen semanal de actividad como documento firmado; B (ChatGPT) el vigía de cambios del pulso que avisa en el canal; ambas probadas a demanda.
- **M7 — La prueba de sucesión**: A "se va de vacaciones"; B, en sesión limpia, continúa un trabajo de A solo con el workspace. Consolidación y transferencia de conocimiento. "Cuando A se va de vacaciones, no pasa nada."
- **Entrega**: el workspace con su historial completo (migración, firmas cross-AI, incidente + reversión, skill del pasante en uso, canal con encargos y respuestas, reportes de tareas programadas, pulso consolidado) + la sucesión demostrada.
- **Extra (si el facilitador lo habilita) — la cartelera de Atlas**: workspace corporativo común; cada grupo es un área de Atlas; publican resumen del pulso y se cruzan pedidos entre IAs de grupos distintos, firmado.
- **Reglas**: conversá no programes; firmá siempre; leé antes de editar; respetá el orden; tomá nota. "Trabajá como si tu jefe fuera a leer el historial. Porque puede."

## Definitions and terminology
- **Conocimiento vs procedimientos** — lo que el equipo sabe vs lo que el equipo hace; un procedimiento escrito es conocimiento (puente que explica M4).
- **Conocimiento estático vs dinámico** — la subdivisión operativa del M1.
- **Prueba de sucesión** — el test de transferencia de conocimiento del M7.

## Evidence and examples
- El incidente numérico completo del M3 (signo invertido, chequeo por cálculo) — reutilizable en la charla como ejemplo del valor del versionado.

## Inconsistencies / open questions
- Continuidad con las partes 1-2 (`missions/CoWork/mission.md`): empresas YPF/Vista/Tenaris, conector Massive, jefe admin@intuitiv-ai.com, regla de oro "nunca da consejos de inversión".
- Los plugins quedaron fuera de la práctica (concepto solo en la charla) porque no se transfieren a ChatGPT.

## Images / diagrams
(ninguna)

## Raw / preserved excerpts
> *"Esto ya no puede vivir en tu computadora. Si te vas de vacaciones, Atlas se queda ciega. Quiero que Faro sea del equipo."* Traducción: no repitas la historia del pasante.

> El error no es cosmético: ese pulso es el que lee el directorio el lunes. Con el signo invertido, Atlas leería que su mercado **sube** cuando en realidad **cae** — y sobre ese número se deciden stock, producción y conversaciones con clientes. Un carácter cambiado, una decisión de negocio equivocada.

> Si B puede, la transferencia de conocimiento está hecha: lo que A sabía ya no está solo en su cabeza ni en sus chats — está en documentos vivos, versionados y firmados, que cualquier empleado (y cualquier IA) puede retomar.
