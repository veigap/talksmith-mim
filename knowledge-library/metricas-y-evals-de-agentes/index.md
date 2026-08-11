---
topic: Métricas y evals de agentes, las cuatro medidas, el eval de una tarde, la matriz de confusión y la Ficha de Decisión
language: Español
sources:
  - talk: agent-fundamentals
    date: 2026-08-11
    contributed: Las cuatro métricas operativas más la quinta de negocio, el costo por tarea exitosa con su ejemplo numérico, la trampa de la intervención, el procedimiento de eval en cinco pasos, la matriz de confusión aplicada a decisiones binarias, las tres preguntas de riesgo y la Ficha de Decisión con su rúbrica de corrección.
last_updated: 2026-08-11
---

# Métricas y evals de agentes

La parte accionable del bloque de agentes: con qué números se decide si un agente se escala, se rediseña o se mata. Sostiene la tesis del curso, que un agente sirve o no sirve según una medida de desempeño definida **antes** de construirlo.

## El problema con «funciona bien»

«Ahorra tiempo», «funciona bien», «al equipo le gusta». Las tres son respuestas razonables, y ese es el problema: suenan bien y no se pueden auditar. Las opiniones producen ese 40 % de proyectos cancelados que pronostica Gartner (ver [`../adopcion-retorno-y-fracaso-de-la-ia/index.md`](../adopcion-retorno-y-fracaso-de-la-ia/index.md)).

## Cuatro preguntas, cuatro métricas

| La pregunta del negocio | La métrica | Cómo se mide |
|---|---|---|
| ¿Termina el trabajo? | Tasa de tareas completadas | Tareas terminadas bien ÷ tareas intentadas |
| ¿Sin intervención? | Tasa de intervención humana | Tareas que necesitaron mano humana ÷ total |
| ¿Cuánto cuesta cada resultado bueno? | Costo por tarea exitosa | Costo total ÷ tareas completadas bien |
| ¿Cuánto tarda? | Tiempo hasta el entregable | Del pedido al resultado utilizable |

**Y la quinta, la que justifica a las otras cuatro:** qué indicador del negocio se movió. Horas liberadas, tiempo de ciclo, tasa de error, costo de la función. Las cuatro primeras son de operación y se miden dentro del agente; la quinta es de negocio, se mide afuera y es la única que le importa a quien firma el presupuesto.

## Costo por tarea exitosa

Los reintentos y los fracasos se esconden en el promedio. El denominador son los resultados que se usaron, no los intentos que se hicieron.

| | |
|---|---|
| Costo total del mes | USD 40 |
| Corridas | 4 |
| Costo por corrida | USD 10 |
| Corridas que salieron mal | 1, se rehízo a mano |
| **Costo por reporte utilizable** | **USD 13,3** |

Un 33 % de diferencia sobre un ejemplo de cuatro corridas. Escalado a mil corridas mensuales, es la diferencia entre un caso de negocio que cierra y uno que no. Y falta sumar la hora de la persona que rehízo el trabajo, que casi nadie cuenta.

## La trampa de la intervención

Si la intervención no baja, el trabajo no se redujo, se reubicó. Revisar la salida de un agente puede costar más que haber hecho la tarea.

**La pregunta de control:** ¿la persona que antes hacía la tarea hoy hace menos trabajo, o hace el mismo trabajo con otro nombre? Sirve para auditar cualquier proyecto propio o ajeno sin mirar una línea de código.

**Y tiene que bajar con el tiempo.** Una tasa de intervención estable a los tres meses es la señal más clara de que el proyecto hay que rediseñarlo o cancelarlo.

Sobre el umbral económico: circula en la industria una regla gruesa de que una tarea agéntica debería costar bastante menos que la alternativa humana, y suele citarse un orden del 80 % más barato. **No tiene estudio detrás**, así que se usa como referencia y nada más. El umbral que importa lo fija el costo del error.

## Un eval es una planilla

**Eval:** un set fijo de casos con respuesta conocida, contra el que se corre el agente cada vez que cambia algo.

1. **Juntar 10 casos reales del mes pasado**, de los que ya se sabe cuál era la respuesta correcta. Es trabajo ya hecho.
2. **Escribir qué significa «bien»**, una línea por caso. Sin eso escrito, la tarea no está lista para delegarse.
3. **Correr el agente sobre los 10.**
4. **Contar** cuántos salieron bien solos, cuántos necesitaron corrección y cuántos salieron mal.
5. **Repetir el mismo set en cada cambio de instrucciones.** Sin el mismo punto de comparación no hay forma de saber si mejoró.

**Regla de oro, la que más se viola:** el set de casos se arma **antes** de construir el agente. Armado después, se eligen los casos que el agente ya resuelve.

Por qué 10 y no 100: con 10 ya se distingue si falla de forma sistemática o esporádica, que es la única distinción necesaria para decidir.

## No todos los errores cuestan igual

Cuando la tarea es decidir sí o no, el paso 4 del eval toma forma de **matriz de confusión**, con las cuatro combinaciones entre lo que el agente dijo y lo que era:

| | Era sí | Era no |
|---|---|---|
| **Dijo sí** | Acertó (verdadero positivo) | **Falsa alarma**: lo marcó y no era |
| **Dijo no** | **Se le escapó**: era y no lo marcó | Acertó (verdadero negativo) |

Las dos casillas de error son cualitativamente distintas, y cuál duele más define dónde va el umbral y dónde va el humano. En el caso del curso, una falsa alarma cuesta cinco minutos de revisión y una que se escapa puede costar un reporte mal enviado: ese desbalance es la razón de que el umbral no se ponga en el medio.

Si la tarea no es binaria sino trabajo en varios pasos, la forma de contar es otra: bien solo, bien con corrección, mal.

**La prueba barata que casi nadie corre:** pasar el mismo caso tres veces. Un agente que acierta 8 de 10 pero distinto cada vez es más difícil de gestionar que uno que acierta 7 y siempre los mismos. La consistencia se gestiona; la suerte no.

## Las tres preguntas de riesgo

Van al lado de las cuatro métricas, no después.

1. **¿El error es reversible?** Un borrador de mail, sí. Un pago, no. Eso define dónde va la aprobación humana, ahí y no en todos lados.
2. **¿Quién firma?** Toda salida tiene un dueño humano con nombre. Sin ese nombre, el agente está en piloto, no en producción. Poner un nombre convierte un experimento en una responsabilidad, y esa fricción es deseable porque separa piloto de producción.
3. **¿Qué queda auditado?** Permisos de carpeta, conectores de solo lectura primero, revisión humana antes de compartir.

La tercera conecta directo con [`../amenazas-era-agentes/index.md`](../amenazas-era-agentes/index.md) y [`../seguridad-ia-para-managers/index.md`](../seguridad-ia-para-managers/index.md).

## La Ficha de Decisión

Instrumento de una página, seis campos, sobre una tarea real del trabajo de cada uno.

1. **La tarea.** Una frase: qué entra, qué sale.
2. **Volumen y costo actual.** Veces por mes × minutos = horas al mes.
3. **La métrica principal.** Cuál de las cuatro familias manda acá.
4. **Los dos umbrales.** Con qué número se escala y con qué número se mata.
5. **Quién firma.** Nombre y puesto del responsable de la salida.
6. **Los 10 casos.** De dónde salen y quién sabe la respuesta correcta.

El campo 4 es el que más cuesta y el más importante. **El umbral para matarlo es el que nadie escribe**, y es el que evita que un proyecto muerto consuma presupuesto un año entero.

**Rúbrica de corrección**, tres preguntas y no hay una cuarta:

1. ¿El umbral está escrito con un número, o dice «que ande bien»?
2. ¿Los 10 casos existen de verdad, o son hipotéticos?
3. ¿La persona que firma tiene nombre?

La rúbrica no es arbitraria: son las tres causas de fracaso que señalan los estudios, convertidas en criterio de corrección.

## La frase de cierre

> Sin nombrar la métrica y el umbral antes de construir, no hay delegación. Hay un experimento. Y los experimentos sin métrica son ese 40 % que se cancela.

## Imágenes

- `talks/agent-fundamentals/images/s5-7-1-matriz-de-confusion.png`. Las cuatro casillas, con las dos de error destacadas.

## References

- [`../../talks/agent-fundamentals/final.md`](../../talks/agent-fundamentals/final.md). Bloques «Métricas» (5.1 a 5.9) y «Decidir» (6.1 y 6.2), con los tiempos por lámina y las notas de facilitación.
- [`../../talks/agent-fundamentals/research/corpus/gartner-agentic-ai-cancelaciones.web.md`](../../talks/agent-fundamentals/research/corpus/gartner-agentic-ai-cancelaciones.web.md). El 40 % de cancelaciones y sus tres causas, que es el marco de urgencia de todo este bloque.
- [`../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md`](../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md). Definición de éxito usada por el informe: despliegue más allá del piloto con KPIs medibles, con impacto de ROI medido a los 6 meses.
