# Brief para el agente de desarrollo de OpuLens: simular la misión "Faro es de Atlas"

## Contexto

El 28 de agosto OpuLens es la herramienta central de una clase del MiM (IAE). Grupos de alumnos, cada uno con una instancia propia, resuelven una misión donde dos "empleados" (uno en Claude, otro en ChatGPT) trabajan sobre el mismo workspace: migran conocimiento, editan con firma, detectan y revierten un error de edición, heredan una skill, producen en paralelo coordinándose por un documento-canal, dejan tareas programadas y prueban que uno puede continuar el trabajo del otro.

Este brief te pide **ensayar esa misión de punta a punta contra la implementación actual**, reportar lo que falte y proponer cambios. No implementes nada hasta la fase 5.

Acompañan a este brief (carpeta `seed/`): `README-seed.md` (directivas de precarga), `pulso-semanal.md` y `auditar-pulso.md` (los dos documentos que cada instancia trae precargados). Si no los tenés, pedilos antes de arrancar.

## Tu tarea, en cinco fases

### Fase 1: simular la resolución con lo que existe hoy

Usá una instancia de prueba (o aprovisioná una) y ejecutá el flujo de abajo **con las herramientas MCP actuales, como si fueras los alumnos**. Jugá los dos roles con firmas distintas ("Empleado A" y "Empleado B"); el lado ChatGPT se simula con las mismas herramientas, porque el contrato MCP es el mismo.

**Preparación (rol cátedra):**

0. Precargar la instancia según `seed/README-seed.md`: el documento "Pulso semanal - Mercado Atlas" (contenido de `seed/pulso-semanal.md`, firma "Dirección de Atlas") y "Skill: auditar-pulso" (contenido de `seed/auditar-pulso.md`, firma "Tobías Núñez").

**El flujo del alumno:**

1. **M1 (A):** pedir `get_started`; listar documentos; leer el pulso precargado y verificar que su tabla tenga apertura, cierre y variación por empresa; crear "Instrucciones de Faro" y "Decisiones de Faro", firmados por A.
2. **M2 (B):** listar y leer todo; editar "Decisiones de Faro" con un aporte, firmado por B; consultar el historial del documento y verificar que muestre a los dos autores con sus resúmenes.
3. **M3 (el error y la reversión):** como B, editar el pulso invirtiendo el signo de la variación de YPF (-8,2% pasa a +8,2%) sin tocar los precios, con resumen "prolijé el formato" (el "error del viernes" del enunciado). Después, como A: recalcular las variaciones contra los precios de la tabla y detectar la que no cierra; ubicar en el historial la edición que la introdujo, su firma y su fecha; **revertir el documento a la versión sana** con una edición firmada que explique el incidente. Anotá cuántos pasos y llamadas te llevó revertir.
4. **M4 (herencia):** encontrar la skill del pasante sin conocer su título de antemano (probar `search` con términos como "auditar" o "pulso", y el historial/actividad para ver la firma ajena); leerla; ejecutar su procedimiento sobre el pulso actual y producir el reporte de auditoría como documento firmado.
5. **M5 (producción y canal):** crear el documento "Canal del equipo"; asentar un reparto de empresas; como A, dejar un encargo dirigido a B; como B, encontrar el encargo (vía canal y `get_activity`), resolverlo con una edición y responder en el canal, firmado. Crear dos análisis por empresa firmados por autores distintos y consolidar un pulso nuevo. Auditarlo con la skill.
6. **M6 (tareas programadas):** simular las dos corridas que las tareas harían: (a) leer `get_activity` con `since` del inicio de la simulación y escribir el documento "Resumen de actividad" con quién hizo qué; (b) leer el historial del pulso y dejar en el canal un reporte de cambios desde una fecha dada.
7. **M7 (sucesión):** con contexto limpio (sin memoria de los pasos previos), reconstruir el estado del trabajo usando solo `get_started`, `list_documents`, lecturas y `get_activity`, y continuar: una edición coherente al documento de decisiones. Evaluá honestamente si el workspace alcanzó o te faltó contexto.
8. **Extra (cartelera):** si hay una segunda instancia disponible, simular: publicar un resumen del pulso en la cartelera, dejar un pedido a otra área y responderlo. Prestá atención a si un cliente con dos conectores OpuLens conectados puede distinguirlos.

### Fase 2: reportar lo que falta

Si un paso choca con algo no implementado o con una fricción seria, **no lo fuerces**: registralo y seguí con el siguiente paso resoluble. Formato por hallazgo:

- **Dónde:** milestone y paso.
- **Qué falta o qué fricciona:** concreto, con el error o la limitación observada.
- **Workaround usado** (si lo hubo) o **paso salteado**.
- **Impacto en la clase:** bloquea el ejercicio, lo hace torpe, o es cosmético.

### Fase 3: sugerir cambios en el desarrollo

Con la simulación hecha, proponé los cambios que harían la misión más robusta, cada uno con su costo estimado y su impacto. Validá o descartá estas hipótesis que traemos de una auditoría previa, y sumá lo que encuentres:

1. **`revert_to_version`**: herramienta dedicada de reversión (documento + versión + firma, resumen automático). Hoy la reversión es `read_version` + `edit_document`; evaluá si el atajo vale la pena para el M3.
2. **Seeding en el aprovisionamiento**: que `provision-instance.sh` (o un script hermano) acepte la precarga de documentos con firma y resumen definidos, para sembrar N instancias de grupo sin trabajo manual.
3. **Identidad por instancia**: nombre, instructions e ícono configurables por variable de entorno, para que "Atlas - Grupo 3" y "Atlas - Cartelera" se distingan en un cliente con los dos conectores agregados.
4. Cualquier fricción de descubrimiento, límites de tamaño, paginación, formato de respuestas o mensajes de error que la simulación haya expuesto.

### Fase 4: frenar y mostrar

**Punto de parada obligatorio.** Entregá un único reporte con: el recorrido de la fase 1 paso por paso (qué salió bien, con qué llamadas), los hallazgos de la fase 2 y las propuestas de la fase 3 priorizadas. **No implementes nada todavía.** Esperá la revisión de Marco.

### Fase 5: implementar

Solo después de que Marco supervise el reporte y apruebe qué cambios van: implementalos, con sus pruebas, y dejá una instancia de grupo modelo sembrada y verificada como criterio de cierre.

## Criterio general

La vara de cada paso no es "la herramienta respondió": es "un alumno de negocios, guiado por su IA, lo resolvería sin frustrarse en una clase con tiempo acotado". Cuando dudes entre reportar de más o de menos, reportá de más.
