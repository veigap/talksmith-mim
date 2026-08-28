---
topic: La misión Faro (antes Atlas), el caso práctico del curso, sus milestones, el loop completo y las reglas de entrega
language: Español
sources:
  - talk: mision-kickoff-parte1
    date: 2026-08-11
    contributed: El encargo de la parte 1 (email semanal con conectores y tarea programada), las reglas de cuenta compartida y de trabajo por grupo, el tiempo y la presentación de cierre.
  - talk: mision-kickoff-parte2
    date: 2026-08-11
    contributed: El encargo de la parte 2 (tablero en PDF sobre el boceto del jefe), el checklist de setup previo y la entrega final en video.
  - talk: claude-cowork
    date: 2026-08-11
    contributed: La placa de misión parte 2 y las piezas de Cowork que la resuelven, incluida la regla de que la parte 2 no exige la parte 1 resuelta.
  - talk: claude-desktop-chat
    date: 2026-08-11
    contributed: La placa de misión parte 1, resuelta con chat, búsqueda web, Connectors y Schedule.
  - talk: agent-fundamentals
    date: 2026-08-11
    contributed: Faro como caso corriente de la clase de métricas (la pregunta del jefe, el costo por reporte utilizable, el desbalance entre falsa alarma y omisión).
  - talk: ia-para-equipos
    date: 2026-08-28
    contributed: La parte 3 del arco ("Faro es de Atlas" / Faro Enterprise), 7 milestones sobre OpuLens con roles cross-AI, el error del viernes con reversión verificable por cálculo, la herencia de la skill del pasante, el canal entre IAs, el piloto automático y la prueba de sucesión.
last_updated: 2026-08-28
---

# La misión Faro: el caso corriente del curso

Caso práctico que atraviesa varias clases. Un analista de mercado virtual llamado **Faro**, construido por cada grupo para la empresa ficticia **Atlas**, que investiga tres empresas, arma el pulso semanal y lo entrega solo.

## El encargo

Lunes, 8:55 de la mañana, reunión de equipo a las 9:00. El jefe pide seguir tres empresas y quiere el pulso semanal **de dos formas**: un email en su inbox una vez por semana, y una página siempre actualizada que pueda abrir cuando quiera. Dibuja el tablero en una servilleta.

Hasta ahí lo hacía un pasante a mano: cada semana visitaba varios portales y pegaba lo que encontraba en un archivo por fuente. Esa pila de notas crudas, en `reportes/` con una subcarpeta por semana y un `fuentes/` adentro, es el punto de partida.

**El premio real no es Faro, es dominar la herramienta.** La tarea de oficina es la excusa para tocar cada pieza, una por una, en el orden correcto.

**Nomenclatura, importante para no perderse.** El material original de taller usa **Atlas** como nombre del analista y sigue a Apple, Microsoft y Nvidia. La versión dictada en el MiM renombra al analista como **Faro**, deja **Atlas** como el nombre de la empresa y cambia las tres empresas seguidas por **YPF, Vista y Tenaris**. La estructura es la misma.

## Los cuatro milestones

| Milestone | Qué logra Faro | Pieza que se desbloquea |
|---|---|---|
| **1 · Nace** | Reporte a demanda: convierte las notas sueltas en un pulso semanal con formato fijo | Projects, Instructions y Skills |
| **2 · Aprende a investigar** | Reporte autónomo: consigue noticias y precios solo, sin copiar y pegar | Herramientas (búsqueda web) y Connectors de datos |
| **3 · Trabaja solo** | Reporte listo para enviar: cada lunes deja el reporte como borrador de correo | Connector de correo y Schedule |
| **4 · Llega al equipo** | Página del equipo: el tablero se publica y se refresca solo cada semana | Artifacts, compartición y Skills |

Cada milestone es una victoria incremental y útil por sí misma. Desde el primero ya hay algo que sirve.

## El loop completo

Lunes 8:00 → **Schedule** dispara → la Skill de investigación busca precios y noticias y guarda los archivos crudos en `fuentes/` → la Skill de reporte consolida todo en un `.md` dentro del **Project** → el **Connector de correo** lo deja como borrador para el equipo → la Skill de publicación genera el HTML, crea el **Artifact** de la semana y devuelve la URL.

Detalle de las tres Skills del caso: una consolida `fuentes/` en un reporte con plantilla fija (título, resumen ejecutivo, una sección por empresa con precio, movimiento, dos o tres noticias, clima y qué vigilar, tabla resumen, fuentes y descargo legal, con la empresa más relevante primero); otra investiga por ticker y semana y escribe los archivos de `fuentes/`; la tercera arma el tablero y lo publica. Un detalle de taller que evita accidentes: el reporte se guarda con sufijo `-new` para no pisar el ejemplo.

**La regla de oro del caso**, fijada en las Instructions desde el milestone 1 y repetida en el pie de cada reporte: es un reporte interno e informativo y **no constituye asesoramiento financiero**.

## Las reglas del juego

- **Conversar, no programar.** Todo se consigue describiéndole a Claude lo que se quiere. Si no salió, se reformula y se vuelve a intentar.
- **Respetar el orden.** Cada milestone se apoya en el anterior.
- **Verificar antes de avanzar.** Tocar el criterio de éxito con la mano antes de pasar al siguiente.
- **Cuando algo se traba, preguntarle al propio agente.** También sabe explicarse a sí mismo.
- **Tomar nota mientras se avanza.**

## Cómo se dicta

**Parte 1, en el chat.** Faro se construye en claude.ai con Connectors y una tarea programada, sin instalar nada.

Reglas del día:

- **Una cuenta por grupo**, ya creada y entregada con su contraseña. El historial de chats es de todos, así que hay que coordinar quién toca qué.
- **Sonnet con pensamiento medio**, porque el plan es básico y los tokens son limitados y compartidos.
- **Primero sobre una sola computadora**, aunque después lo haga cada uno, para avanzar rápido.
- **1 hora de trabajo.** Al cierre, cada grupo presenta la estrategia adoptada y los avances que tenga, en formato libre.

**Parte 2, en Cowork.** El jefe quedó contento con el email y ahora quiere el mismo pulso también en PDF, con el diseño de su boceto. Para armarlo, Faro baja a la computadora y trabaja sobre las carpetas y archivos reales del equipo.

Checklist que ya tiene que estar resuelto antes de arrancar: Cowork instalado en al menos una computadora del grupo, funcionando sobre una carpeta (con el archivo de prueba visible; si no aparece, revisar virtualización en Windows o una versión vieja de macOS), el mismo modelo y nivel de pensamiento de la parte 1, y la herramienta de grabación de video probada, porque de ella depende la entrega.

**La parte 2 no exige la parte 1 resuelta:** arranca del material que viene con la misión.

**Entrega final:** un video por grupo que cuente una historia, con cuatro cosas adentro: el recorrido paso a paso, los desafíos y cómo se destrabaron, la tarea programada disparándose en vivo hasta que el resultado llega a destino, y los aprendizajes.

## Faro en la clase de métricas

El mismo caso vuelve como material de la clase de métricas, y ahí rinde de otra forma:

- La pregunta que ordena la clase entera es la del jefe: «Faro anda bien, ¿lo escalamos al resto del equipo?».
- El ejemplo de costo por tarea exitosa sale de sus corridas mensuales.
- El desbalance entre los dos tipos de error se ilustra con Faro: una falsa alarma cuesta cinco minutos de revisión, y algo que se escapa puede costar un reporte mal enviado.

Ver [`../metricas-y-evals-de-agentes/index.md`](../metricas-y-evals-de-agentes/index.md).

## Advertencias registradas

- **Compartición del tablero.** El enunciado original describía el mecanismo de compartir como un conector externo a registrar; la solución de referencia lo corrige: es compartición incorporada, sin nada que instalar. La solución es la versión autorizada. Estado actual de qué se puede publicar y con qué plan: [`../artifacts-en-claude/index.md`](../artifacts-en-claude/index.md).
- **Tareas programadas.** El material de taller repite que corren solo con la computadora encendida y la aplicación abierta. La documentación posterior habilita corridas remotas en beta, con la excepción de que las tareas que tocan archivos locales corren local igual. Ver [`../chat-de-claude-connectors-y-schedule/index.md`](../chat-de-claude-connectors-y-schedule/index.md).
- **Las tres Skills de referencia no están en el paquete exportado.** La solución las menciona como carpeta incluida, y esa carpeta no existe en el ZIP capturado.
- **Los datos de ejemplo son ilustrativos.** Las noticias y los enlaces de las tres semanas de muestra son reales (mayo y junio de 2026); los precios y porcentajes son aproximados.
- **Destinatario del correo inconsistente** entre los archivos de la misión. Conviene fijar uno solo antes de dictar.

## Imágenes

- `talks/mision-kickoff-parte2/images/mockup-tablero.png`. El boceto del jefe, que es la especificación de diseño del tablero.
- `talks/claude-desktop-chat/images/s7-1-1-placa-mision-parte-1.svg`. Placa divisoria de la parte 1.
- `talks/claude-cowork/images/s6-1-1-mision-faro-cowork.svg`. Placa divisoria de la parte 2.
- `talks/mision-kickoff-parte1/images/fafo.jpg`. Imagen de la lámina de preguntas de ambos kickoffs.

## References

- [`../../talks/mision-kickoff-parte1/final.md`](../../talks/mision-kickoff-parte1/final.md) y [`../../talks/mision-kickoff-parte2/final.md`](../../talks/mision-kickoff-parte2/final.md). Los dos decks de apertura de misión, de 10 minutos cada uno.
- [`../../talks/claude-cowork/research/corpus/mision - auto.zip.md`](../../talks/claude-cowork/research/corpus/mision%20-%20auto.zip.md). El material de taller completo: enunciado, solución paso a paso, prompts exactos para copiar, tres semanas de datos de muestra, guía de facilitación con tiempos (unos 130 minutos) y la comparación con una herramienta equivalente de otro proveedor.
- [`../../talks/claude-cowork/final.md`](../../talks/claude-cowork/final.md). Sección 6, la consigna de la parte 2 con las piezas que la resuelven.


## Parte 3 — Faro es de Atlas (Faro Enterprise)

El cierre del arco (Día 5): el jefe decide que Faro no puede depender de una persona ("si te vas de vacaciones, Atlas se queda ciega") y el conocimiento se muda a un workspace compartido cross-AI (OpuLens). Dos empleados por grupo — A en Claude, B en ChatGPT, opcionales con cualquiera de los dos — y siete milestones: (1) clasificar conocimiento (estático/dinámico) vs procedimientos y crear lo que falta en el workspace precargado; (2) el segundo empleado entra desde otra IA sin credenciales; (3) el error del viernes: un signo invertido en el pulso, detectado recalculando (variación = (cierre − apertura)/apertura), ubicado en el historial y revertido sin buscar culpables; (4) la herencia del pasante: la skill `auditar-pulso` encontrada por firma y corrida en las dos IAs (un procedimiento que viajó como conocimiento); (5) producción distribuida: un ticker por empleado repartido por el Canal del equipo, con prueba de comunicación entre IAs; (6) piloto automático: resumen de actividad (A) y vigía de cambios (B) como tareas programadas; (7) la prueba de sucesión: B continúa el trabajo de A en sesión limpia, solo con el workspace. Extra opcional inter-grupos: la cartelera de Atlas. Enunciado canónico: [`../../missions/Enterprise/mission.md`](../../missions/Enterprise/mission.md); precarga de instancias en [`../../missions/Enterprise/seed/`](../../missions/Enterprise/seed/README-seed.md).
