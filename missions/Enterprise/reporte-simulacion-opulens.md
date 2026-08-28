# Reporte de simulación: misión "Faro es de Atlas" contra la implementación actual de OpuLens

Fecha: 2026-08-27. Instancia usada: `opulens-atlas-sim` (aprovisionada nueva para este ensayo con `provision-instance.sh`, ~3 minutos, sin intervención manual). Fases 1 a 3 del brief completas; este documento es la entrega de la Fase 4. **Nada implementado todavía.**

## Resumen ejecutivo

**La misión es resoluble de punta a punta con las herramientas actuales.** Los siete milestones y la pregunta central del Extra se ejecutaron sin bloqueos: el sabotaje se detecta por recálculo, el historial lo atribuye, la reversión sale en 4 llamadas, la skill del pasante se hereda vía `search`, el canal-documento coordina la producción en paralelo, `get_activity` con `since` alimenta las tareas simuladas, y un agente con contexto limpio reconstruyó el estado y continuó el trabajo usando solo el workspace. Ningún hallazgo es bloqueante para la clase del 28.

Lo que sí apareció: fricciones de ergonomía (nombres de parámetros inconsistentes entre entrada y salida, `read_version` pide dos ids), la confirmación de que **dos conectores OpuLens son indistinguibles en un mismo cliente** (hipótesis 3: validada), la ausencia de precarga en el aprovisionamiento (hipótesis 2: validada; hoy el seeding de la clase es trabajo manual por instancia), y el timestamp del seeding (no se puede fechar la skill del pasante "días antes", como pide `README-seed.md`).

## Fase 1: el recorrido, paso por paso

### Preparación (rol cátedra)

`provision-instance.sh opulens-atlas-sim` creó la instancia completa (servicio, Postgres, volumen, token, dominio, verificación de auth, documento de bienvenida). Después, dos `create_document` sembraron el pulso (firma "Dirección de Atlas") y la skill (firma "Tobías Núñez") con los resúmenes exactos del `README-seed.md`. Total: un comando + dos llamadas.

- Pendiente manual conocido: deshabilitar el proxy TCP público del Postgres nuevo en el dashboard (igual que con opulens-sample).

### M1 (Empleado A) — sin fricción

`get_started` devolvió la guía completa; `list_documents` mostró los 3 documentos; la tabla del pulso trae apertura, cierre y variación, y las tres variaciones recalculan bien (YPF −8,2%, Vista +3,8%, Tenaris +1,0%). "Instrucciones de Faro" y "Decisiones de Faro" creados con firma A. Único tropiezo: `list_documents` devuelve `documentId` (camelCase) pero `read_document` espera `document_id` (snake_case); la primera llamada falló por eso (ver hallazgo F1).

### M2 (Empleado B) — sin fricción

B leyó todo, editó "Decisiones de Faro" con `based_on_version_id` correcto, y `get_history` mostró las dos versiones con firma y resumen de cada autor. Exactamente lo que la consigna necesita.

### M3 (sabotaje y reversión) — funciona; la reversión cuesta 4 llamadas

Sabotaje: B editó el pulso invirtiendo solo el signo de YPF (+8,2%), resumen "prolijé el formato". Detección y reversión como A:

1. `read_document` del pulso → recálculo manual → YPF publica +8,2% contra −8,2% calculado: no cierra.
2. `get_history` → la versión de las 20:17, firma "Empleado B", resumen "prolijé el formato", es la que introdujo el cambio (el `basedOnVersionId` apunta a la versión sana).
3. `read_version` de la versión sana → contenido original recuperado. (Costó una llamada extra: pide `document_id` **y** `version_id`; probé solo con `version_id` y falló — F2.)
4. `edit_document` con el contenido sano, firma A y resumen que documenta el incidente.

**Total: 4 llamadas + el recálculo.** Con solo 2 versiones en el historial, atribuir la edición culpable fue trivial; con un historial largo habría que leer varias versiones para ubicar dónde entró el error, porque no hay vista de diferencias (F3). Para la clase (historiales cortos) alcanza bien.

### M4 (herencia) — sin fricción

`search "auditar"` encontró la skill al primer intento (también aparece citada en "Instrucciones de Faro", lo que ayuda al descubrimiento). `get_activity` muestra la firma ajena "Tobías Núñez" a simple vista. Ejecuté el procedimiento de la skill sobre el pulso vigente y guardé "Auditoría del pulso - 27/08/2026" firmada, con veredicto APTO y la tabla recalculada. Nota: `list_documents` no muestra la firma del creador, así que "un documento que ningún integrante creó" solo se descubre vía actividad o historial — que es exactamente lo que la consigna quiere enseñar.

### M5 (producción y canal) — sin fricción

"Canal del equipo" creado por A con reparto y encargo [PENDIENTE]; B lo encontró vía `get_activity` (el resumen de creación "dejo un encargo para Empleado B" es visible ahí), creó el análisis de Vista, marcó el encargo [RESUELTO] y respondió en el canal; A creó el análisis de YPF; B consolidó "Pulso semanal - Mercado Atlas - semana 25-29/08" y A lo auditó con la skill (APTO). El control de concurrencia protege el canal: una edición sobre versión vieja devuelve un error claro y accionable ("stale edit: document has moved on to version … Re-read the document and re-apply your changes"), probado a propósito.

### M6 (tareas programadas, simuladas) — sin fricción

(a) `get_activity` con `since` del inicio de la jornada devolvió los 15 eventos en orden, con firma, acción, título y resumen; con eso se escribió "Resumen de actividad". (b) `get_history` del pulso alimentó el reporte de cambios dejado en el canal. Los datos que una tarea programada real necesitaría están todos disponibles por herramientas; lo que no existe es el mecanismo de scheduling en el servidor (fuera del alcance de la clase: las corridas se simulan, como pide el brief).

### M7 (sucesión, contexto limpio) — aprobado

Se lanzó un agente nuevo, sin ninguna memoria de la simulación, con solo la URL del conector. En 4 llamadas reconstruyó todo: el propósito de Faro, los roles, el incidente del sabotaje y su reversión (el resumen de la edición de reversión, leído solo, le explicó el incidente completo), y el estado vigente (pulso 25-29/08 consolidado y auditado APTO). Después continuó el trabajo con una edición coherente a "Decisiones de Faro" (firma "Empleado C", `based_on_version_id` correcto): cerró formalmente el pulso auditado y asentó una decisión de proceso nacida del incidente (toda edición al pulso, aun "de formato", se re-audita antes de circular).

Su evaluación honesta: el workspace solo alcanzó, "mejor que la mayoría de los onboardings reales". Lo que ayudó: la guía de `get_started`, los resúmenes de edición con contenido real, los marcadores [PENDIENTE]/[RESUELTO] del canal. Lo que le faltó o confundió (útil como feedback de diseño de la misión, no del producto): ningún documento dice "qué sigue" (¿el pulso ya se envió a Dirección?); el pulso base y el semanal coexisten con títulos casi iguales sin indicar cuál es el vivo; las dos auditorías se distinguen solo leyéndolas; y la convención de firmas ("Empleado A/B") contradice el "nombre real" de `get_started`. De ergonomía repitió F1/F3/F7 y sumó una menor: la respuesta de `edit_document` es solo un `versionId`; devolver también título y firma confirmaría que se editó el documento correcto.

### Extra (cartelera) — pregunta central respondida sin segunda instancia

No aprovisioné la segunda instancia: el flujo publicar/pedir/responder es mecánicamente idéntico a lo ya ejercitado (crear y editar documentos con firma) y no probaría nada nuevo. La pregunta que importa sí quedó respondida, comparando el handshake MCP de dos instancias vivas: **todas declaran exactamente lo mismo** — `name: "opulens"`, `title: "OpuLens"`, mismas instructions; solo cambia el host del ícono. Un cliente con "Atlas - Grupo 3" y "Atlas - Cartelera" conectados los vería como dos "OpuLens" idénticos, y la IA no tendría forma confiable de saber cuál es cuál. **Hipótesis 3: validada; es el cambio más importante si el inter-grupos corre.**

## Fase 2: hallazgos

**F1 · Nombres de parámetros inconsistentes entre salida y entrada.**
- Dónde: transversal (primer golpe en M1).
- Qué fricciona: las salidas usan camelCase (`documentId`, `versionId`) y las entradas snake_case (`document_id`, `version_id`). La IA copia el campo que leyó y la primera llamada falla con un error de validación de zod (verboso pero claro); reintenta y sigue.
- Workaround: el reintento automático de la IA.
- Impacto: torpe, no bloquea. En clase costará una llamada perdida por grupo y algo de ruido en el chat del alumno.

**F2 · `read_version` exige `document_id` + `version_id`.**
- Dónde: M3, paso de recuperación.
- Qué fricciona: el id de versión ya es único; pedir también el documento provoca un intento fallido (la IA tiende a mandar solo el `version_id` que sacó del historial).
- Workaround: reintento con ambos ids.
- Impacto: cosmético-torpe. Mismo perfil que F1.

**F3 · No hay vista de diferencias entre versiones.**
- Dónde: M3, atribución del sabotaje.
- Qué fricciona: el historial da firma, fecha y resumen, pero para saber *qué* cambió una versión hay que leer dos versiones completas y comparar. Con el historial corto de la clase es trivial; con historiales largos escala mal.
- Workaround: leer y comparar versiones completas.
- Impacto: cosmético para la clase; relevante para el producto.

**F4 · El seeding no se puede fechar.**
- Dónde: preparación (README-seed pide sembrar "uno o más días antes").
- Qué fricciona: los timestamps son del momento de la carga; si las instancias se siembran el mismo día de la clase, la skill del pasante aparece creada minutos antes que el trabajo de los alumnos, lo que debilita la ficción de "el pasante se fue".
- Workaround real: **sembrar las instancias uno o más días antes de la clase** (hoy, con la clase el 28, significa sembrar HOY).
- Impacto: cosmético para la mecánica, importante para la narrativa.

**F5 · Seeding manual por instancia.**
- Dónde: preparación.
- Qué fricciona: `provision-instance.sh` solo siembra el documento de bienvenida; el pulso y la skill van a mano (dos llamadas MCP por instancia, con firma y resumen exactos). Para N grupos son 2N llamadas con riesgo de inconsistencia (títulos, firmas).
- Workaround: el helper de llamadas que usé en esta simulación.
- Impacto: torpe para la cátedra, invisible para el alumno. Hipótesis 2: validada.

**F6 · Instancias indistinguibles en un cliente con dos conectores.**
- Dónde: Extra.
- Qué fricciona: `serverInfo.name/title` e instructions idénticos en todas las instancias (hardcodeados; no hay `INSTANCE_NAME` ni equivalente en el código).
- Workaround: distinguir por URL, frágil para un alumno.
- Impacto: bloquea el Extra inter-grupos en su forma natural; irrelevante si el Extra no corre. Hipótesis 3: validada.

**F7 · `list_documents` no muestra el autor.**
- Dónde: M4.
- Qué fricciona/observación: para saber quién creó qué hay que ir a actividad o historial. Para esta misión es deseable (fuerza a usar las herramientas de auditoría); para el producto, un `createdByFirma` en el listado ahorraría llamadas.
- Impacto: neutro para la clase.

Lo que NO apareció: límites de tamaño (documentos de ~3 KB entran sin problema), paginación (workspaces chicos), errores confusos (los mensajes de conflicto y validación son claros y accionables), latencia (todas las llamadas < 2 s).

## Fase 3: propuestas, priorizadas

**P1 · Identidad por instancia (`INSTANCE_NAME`, opcional `INSTANCE_INSTRUCTIONS_SUFFIX`), por variable de entorno.** Valida hipótesis 3. `serverInfo.name/title` y una línea al inicio de las instructions ("Este workspace es: Atlas - Grupo 3"). Costo: bajo (un par de líneas en `mcp.ts` + variable en el provisioning). Impacto: alto si corre el Extra; útil siempre (el colega con opulens-sample tiene el mismo problema). **Recomendada antes de la clase.**

**P2 · Seeding en el aprovisionamiento.** Valida hipótesis 2. Un `scripts/seed-docs.mjs` que lea un manifiesto (título, archivo, firma, resumen) y un flag `--seed <manifest>` en `provision-instance.sh`. Costo: bajo (el patrón ya existe en `seed-welcome.mjs`). Impacto: alto para la cátedra (N instancias idénticas en un comando cada una). **Recomendada antes de la clase** — y sembrar hoy mismo por F4.

**P3 · `revert_to_version` — NO recomendada por ahora.** Hipótesis 1: descartada para la clase. La reversión manual (leer → historial → versión sana → editar) costó 4 llamadas y es **pedagógicamente superior**: el alumno ve el mecanismo (las versiones son datos, revertir es una edición más, firmada). Un atajo ahorraría 2 llamadas y ocultaría justo lo que la misión quiere mostrar. Reconsiderar como conveniencia de producto más adelante, con resumen automático "revertido a la versión X".

**P4 · Unificar el naming de parámetros (aceptar ambos casings en entrada).** Resuelve F1/F2 sin romper clientes: alias `documentId`/`versionId` en los schemas de entrada, y `read_version` aceptando solo `version_id`. Costo: bajo. Impacto: medio (menos llamadas fallidas en cada sesión de alumno). Puede esperar a después de la clase; no bloquea.

**P5 · Diff entre versiones (`get_history` con conteo de líneas cambiadas, o herramienta `diff_versions`).** Resuelve F3. Costo: medio. Impacto: medio-alto para auditoría real, bajo para la clase. Post-clase.

**P6 · `createdByFirma` en `list_documents`.** Resuelve F7. Costo: trivial. Impacto: bajo. Post-clase, y evaluar si conviene: para misiones tipo M4 el ocultamiento es una feature.

### Para la clase del 28, en concreto

1. Implementar P1 y P2 hoy (con aprobación), aprovisionar y sembrar las N instancias de grupo hoy mismo (F4), una por grupo, más la cartelera si el Extra corre.
2. Deshabilitar los proxies TCP de los Postgres nuevos en el dashboard.
3. Nada más: el resto de la misión corre sobre lo que ya está en producción.
