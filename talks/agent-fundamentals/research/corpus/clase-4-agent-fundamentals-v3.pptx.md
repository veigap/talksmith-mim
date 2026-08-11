---
source_file: clase-4-agent-fundamentals-v3.pptx
source_type: article
ingested_at: 2026-08-11
---

# Clase 4 — Agent Fundamentals: adopción, historia y métricas (deck IAE v3)

## Provenance
- Original location: `research/articles/clase-4-agent-fundamentals-v3.pptx`
- Format: pptx (47 slides, plantilla IAE v3)
- Author / source (if known): Claudio Righetti, Paulo Veiga
- Date of original (if known): última modificación 2026-08-08; dictado martes 11 de agosto de 2026, 19:00–21:00, modalidad virtual

> **Nota de uso.** Este deck es la versión terminada de la Clase 4. En este Talk se lo trata como **fuente**, no como molde: el redraft conserva la estructura de cinco bloques y los timings, y reescribe el contenido. Todo lo que sigue está preservado sin comprimir para que el Editor pueda reescribir sin perder nada.

---

## Key claims

### Tesis central
- La pregunta que sigue a construir un agente no es cómo se construye, sino **cómo sé que sirve**. La clase enseña a decidir, no a construir.
- «Estar o no estar en ese 95 % no se decide por el modelo que elegiste. Se decide por si definiste qué ibas a medir antes de empezar.»
- «Sin medida de desempeño no tenés un agente, tenés una demo.»
- «Si no podés nombrar la métrica y el umbral antes de construir, no estás delegando: estás experimentando.»

### Definición de agente (el test de las tres preguntas)
- Un agente **decide el paso siguiente**, **toca algo fuera de la conversación** y **mira si le salió bien**. Si falta una de las tres, es otra cosa.
- La diferencia con un LLM no es cuánto sabe: es qué puede tocar y quién decide el próximo paso.
- Analogía: el LLM es un asesor brillante detrás de un vidrio (sabe todo, no toca nada); el agente es un analista junior con acceso al sistema (le diste un objetivo, decide los pasos y los ejecuta).

### Qué NO es un agente (cuatro contrapuntos)
- **Chatbot** — responde dentro de un guion; fuera del guion no hay nada, no actúa.
- **RPA** — repite clics en una pantalla fija; no decide, cambia la pantalla y se rompe.
- **Reglas fijas** — si pasa A, hacé B; cada excepción pide una regla nueva.
- **LLM con plugins** — contesta y puede llamar a una herramienta, pero vos decidís cada paso; no hay bucle.

### Definición formal (sin nombrar a Russell & Norvig)
- Cuatro piezas: **entorno**, **percepciones**, **acciones**, **medida de desempeño**.
- El bucle: actúa, mira qué pasó y decide el paso siguiente con esa información. Un LLM solo no cierra ese bucle.
- La cuarta pieza (medida de desempeño) no es un agregado teórico: la definición formal ya exige una métrica.

### Niveles de autonomía
- «Agente» no es un interruptor de sí o no: es una escala, y elegir el nivel es una **decisión de gestión, no técnica**.
- Nivel 1 — **Sugiere**: propone y vos ejecutás. Cuándo: donde el error es caro o irreversible.
- Nivel 2 — **Ejecuta con aprobación**: hace la tarea y frena antes del paso sensible. Cuándo: el default para casi todo.
- Nivel 3 — **Ejecuta y avisa**: completa y reporta después. Cuándo: solo con error reversible y métricas en verde.
- El nivel se elige por cuánto cuesta el error y si podés deshacerlo, no por lo capaz que sea el modelo.

### Adopción — la brecha
- 80 % dice tener al menos un agente en producción, contra 33 % en 2024.
- Las cifras de adopción no coinciden entre sí porque cada estudio cuenta cosas distintas: 31 % (S&P Global / McKinsey), 51 % (encuestas de proveedores), 70 % (Google Cloud 2026), 80 % (Gartner Q1 2026).
- Regla de criterio: **no preguntes de dónde salió el número; preguntá qué contaron exactamente.** Los proveedores tienen incentivo a definir «agente en producción» ancho — puede ser un piloto de cinco usuarios o un proceso crítico sin supervisión.
- 95 % de los pilotos empresariales de IA generativa no produjo impacto medible en el P&L (MIT Project NANDA, ago 2025).
- 39 % reporta algún impacto en EBIT atribuible a IA — y la mayoría de ese grupo dice que es menos del 5 % (McKinsey, State of AI).
- +40 % de los proyectos de IA agéntica se cancelará antes de fines de 2027 (Gartner, jun 2025, 3.400 organizaciones). Causas citadas: costos crecientes, valor de negocio poco claro, controles de riesgo insuficientes.
- Ninguna de las explicaciones que dan los estudios es «el modelo no daba».

### Las cinco causas de fracaso
1. **«Usemos IA» — y nadie dijo para qué.** Se enunció como «implementar IA en el área» en vez de «bajar de 40 a 10 horas el reporte del cierre». Si el proyecto se llama «Proyecto IA», ya arrancó mal.
2. **Nadie definió la métrica.** El proyecto se justificó con entusiasmo, apuntado a una tarea que nadie había medido antes.
3. **Nadie era dueño.** Sin un responsable con nombre de si funcionaba o no.
4. **El flujo de trabajo quedó igual.** Se puso IA encima del proceso viejo en lugar de rediseñar el proceso.
5. **Fragilidad ante la excepción.** El agente anda en el caso típico y se rompe en el borde, que es donde vive el trabajo real.

### Agent washing
- De los miles de proveedores que se presentan como «agénticos», Gartner estima que solo unos **130** lo son de verdad (comunicado de prensa, junio 2025). El resto renombró chatbots, asistentes y RPA que ya tenía.
- Las tres preguntas que hacen caer el disfraz: (1) ¿Qué decide solo, sin que yo lo apruebe? (2) ¿Qué pasa cuando el caso no está en el guion? (3) Mostrame la tasa de intervención humana de un cliente real.

### Qué hacen los que sí capturan valor
1. **Rediseñan el flujo de trabajo** — el predictor más fuerte de impacto en EBIT; rediseñar el proceso, no adosarle IA por partes. El hallazgo más consistente de la evidencia y el más ignorado.
2. **Empiezan por el back-office aburrido** — los mejores retornos documentados están en soporte, revisión documental y procesos internos. No en las demos que se muestran al directorio.
3. **Eligen por la forma de la tarea, no por la industria** — alto volumen · criterio de éxito claro · entra y sale texto · error reversible.

### El filtro de delegabilidad (cuatro preguntas)
- ¿Es de alto volumen? Si no → no justifica el costo de construirlo.
- ¿El criterio de éxito es claro y verificable? Si no → no vas a poder medirlo, y sin métrica se cancela.
- ¿Entra y sale principalmente texto? Si no → sumás complejidad de integración.
- ¿El error es reversible y barato? Si no → necesitás aprobación humana obligatoria en el paso sensible.
- Tres desenlaces: **delegable ya** · **delegable si rediseño el proceso** · **no delegable todavía**. Cada «no» es una alerta, no necesariamente un freno.

### Historia — tres olas anteriores
- **Años 80 · Sistemas expertos.** Prometía codificar el criterio del experto en reglas. No escaló: cada excepción pedía una regla nueva; el mantenimiento se comió el beneficio.
- **Años 2010 · RPA.** Prometía automatizar el clic en la pantalla. No escaló: se rompía cuando cambiaba la pantalla, y automatizaba el proceso malo tal cual estaba.
- **2016–2020 · Chatbots.** Prometía atender al cliente sin gente. No escaló: un árbol de decisión disfrazado de conversación; fuera del guion, no había nada.
- El patrón: las tres murieron por lo mismo — **frágiles ante la excepción**. Y la excepción es donde vive el trabajo real.

### Historia — los tres cerrojos que se abrieron
- **Cerrojo 1 · El modelo que planifica (2022–2023).** El modelo pasó de completar texto a descomponer un objetivo en pasos y decidir el siguiente según el resultado del anterior. AutoGPT (marzo 2023) fue el primer intento ruidoso: autonomía total sin supervisión, viral y fracasado — loops, gasto y nada terminado. Lección de management vigente: **la autonomía sin verificación no es un producto, es una demo.**
- **Cerrojo 2 · Las manos.** Un modelo que planifica pero no toca nada es un consultor sin teléfono. Cronología: 2023 tool use → nov 2024 nace MCP (estándar único para conectar modelos con herramientas y datos) → 2025 lo adopta la industria (OpenAI mar, Google DeepMind abr, Microsoft) → dic 2025 Anthropic lo dona a la Agentic AI Foundation (Linux Foundation) → mar 2026 ~97 M de descargas mensuales contra ~100 mil en nov 2024, más de 5.800 servidores publicados. Por qué es una decisión de compra: cuando el protocolo de conexión es neutral, el costo de cambiar de proveedor baja — mismo argumento que al negociar un contrato de software. «Preguntale a tu proveedor si habla MCP. Si no, comprás lock-in.»
- **Cerrojo 3 · La memoria.** Un agente que planifica y tiene manos, pero arranca de cero cada vez, no acumula. Cuatro piezas: (1) archivos `.md` — la evidencia y los datos; (2) Instructions — la regla que aplica a toda tarea; (3) Skills — el procedimiento que se explica una vez; (4) Memory — la continuidad entre tareas.

### El cerrojo que sigue cerrado — la aritmética de la confiabilidad
- Si cada paso individual sale bien el 95 % de las veces, una tarea de diez pasos encadenados termina bien el **60 %** de las veces (0,95^10 ≈ 0,60).
- Un agente que acierta 19 de cada 20 pasos falla cuatro de cada diez tareas de diez pasos. No porque el modelo sea malo: porque los errores se multiplican.
- Tres consecuencias de gestión: (1) **cadenas cortas** — cinco tareas de tres pasos, no una de quince; (2) **puntos de control donde el error es caro** — ahí va la aprobación humana, no en todos lados; (3) **por eso vos seguís en el medio** — no es desconfianza, es aritmética.

### Dónde estamos parados
- Anthropic Economic Index (2026): las empresas automatizan lo acotado y verificable; las personas se aumentan en lo ambiguo. Cerca de la mitad de los puestos ya tiene al menos un cuarto de sus tareas tocadas por el modelo. Las cifras no suman 100: el resto es uso no clasificable.

### Métricas — el corazón de la clase
- «Ahorra tiempo», «funciona bien» y «al equipo le gusta» **no son métricas**. «Funciona bien» es una opinión — y las opiniones son exactamente lo que produce ese 40 % de proyectos cancelados.
- Las cuatro preguntas del negocio y sus métricas:

| Pregunta del negocio | Métrica | Cómo se mide |
|---|---|---|
| ¿Termina el trabajo? | Tasa de tareas completadas | Tareas terminadas bien ÷ tareas intentadas |
| ¿Sin que yo intervenga? | Tasa de intervención humana | Tareas que necesitaron que alguien meta mano ÷ total |
| ¿Cuánto cuesta cada resultado bueno? | Costo por tarea exitosa | Costo total ÷ tareas completadas bien |
| ¿Cuánto tarda? | Tiempo hasta el entregable | Del pedido al resultado utilizable |

- La quinta métrica, la que justifica a las otras cuatro: **¿qué indicador del negocio se movió?** Horas liberadas · tiempo de ciclo · tasa de error · costo de la función.

### Costo por tarea exitosa (no por consulta)
- Ejemplo trabajado con Faro (el reporte de los lunes): costo total del mes USD 40, 4 corridas → USD 10 por corrida. Pero 1 corrida salió mal y se rehízo a mano → **costo por reporte utilizable USD 13,3**, y además consumió una hora de una persona.
- El promedio escondía el fracaso. **La regla: el denominador son los resultados que usaste, no los intentos que hiciste.**

### La trampa de la intervención humana
- Si la intervención no baja, el trabajo no se redujo: se **reubicó**. Y a veces empeora — revisar la salida de un agente puede costar más que haber hecho la tarea.
- Pregunta de control: ¿la persona que antes hacía la tarea hoy hace menos trabajo, o hace el mismo trabajo con otro nombre?
- Y tiene que bajar con el tiempo: una tasa de intervención estable a los tres meses es la señal más clara de que el proyecto hay que rediseñarlo o cancelarlo.
- Sobre el umbral económico: circula en la industria una regla gruesa de que la tarea agéntica debería costar bastante menos que la alternativa humana — suele citarse un orden del **80 % más barato**. Tratala como referencia, no como ley. **El umbral real lo fija el costo del error, no el precio del token.**

### Cómo armar un eval sin ser data scientist
- «Eval» suena a proyecto técnico. **Es una planilla.**
1. Juntá **10 casos reales del mes pasado** de los que ya sabés cuál era la respuesta correcta. Ya los tenés: es trabajo que ya hiciste.
2. Escribí qué significa «bien» — una línea por caso. Si no podés escribirlo, todavía no podés delegarlo.
3. Corré el agente sobre los 10.
4. **Contá**: cuántos salieron bien solos, cuántos necesitaron corrección, cuántos salieron mal.
5. Repetí el mismo set cada vez que cambies las instrucciones. Si no comparás contra lo mismo, no sabés si mejoraste.
- ¿Por qué 10 y no 100? Con 10 ya ves si falla sistemática o esporádicamente, que es la única distinción que necesitás para decidir. Empezá el lunes con 10.
- **Regla de oro: el set de casos se arma ANTES de construir el agente.** Si lo armás después, vas a elegir los casos que el agente ya resuelve.

### Cómo se cuenta — la matriz de confusión
- El paso 4 del eval («contá») tiene una forma: cuando la tarea es decidir sí o no, se llama matriz de confusión.
- Cuatro casillas: dijo sí/era sí = acertó (verdadero positivo); dijo sí/era no = **falsa alarma** (lo marcó y no era); dijo no/era sí = **se le escapó** (era y no lo marcó); dijo no/era no = acertó (verdadero negativo).
- Las dos casillas rojas son las dos maneras de equivocarse. La pregunta que importa: **¿cuál de los dos errores te duele más?**
- En Faro: una falsa alarma cuesta cinco minutos de revisión; una que se escapa puede costar un reporte mal enviado. Ese desbalance define dónde ponés el umbral y dónde ponés al humano.
- Si la tarea no es sí/no sino trabajo en varios pasos: contá **bien solo · bien con corrección · mal**.
- Una prueba barata que casi nadie corre: pasá el mismo caso tres veces. Un agente que acierta 8 de 10 pero distinto cada vez es más difícil de gestionar que uno que acierta 7 y siempre los mismos.

### Riesgo — tres preguntas al lado de las cuatro métricas
1. **¿El error es reversible?** Un borrador de mail, sí. Un pago, no. Eso define dónde va la aprobación humana — no en todos lados, solo ahí.
2. **¿Quién firma?** Toda salida tiene un dueño humano con nombre. Si no lo tiene, no está en producción: está en piloto.
3. **¿Qué queda auditado?** Permisos de carpeta · conectores de solo lectura primero · revisión humana antes de compartir.

### La Ficha de Decisión (el entregable)
Una página, seis campos:
1. **La tarea** — una frase: qué entra, qué sale.
2. **Volumen y costo actual** — veces/mes × minutos = horas al mes.
3. **La métrica principal** — cuál de las cuatro familias manda acá.
4. **Los dos umbrales** — con qué número lo escalo · con qué número lo mato.
5. **Quién firma** — nombre y puesto del responsable de la salida.
6. **Los 10 casos** — de dónde salen y quién sabe la respuesta correcta.
- El campo 4 es el que más cuesta y el más importante. **El umbral para matarlo es el que nadie escribe** — y el que evita que un proyecto muerto consuma presupuesto un año entero.

### La rúbrica de corrección
Al leer la ficha entregada se miran exactamente tres cosas:
1. ¿El umbral está escrito con un número, o es «que ande bien»?
2. ¿Los 10 casos existen de verdad, o son hipotéticos?
3. ¿La persona que firma tiene nombre?
- La primera presencial arranca leyendo tres fichas en voz alta.

### Los cinco takeaways de cierre
1. Un agente decide el paso siguiente, toca algo y mira si le salió bien. Si falta una de las tres, es otra cosa.
2. El cuello de botella no es el modelo: es el proceso que nadie rediseñó y la métrica que nadie definió.
3. Lo que cambió es que el modelo ganó manos, memoria y un estándar. Lo que no cambió es que la cadena larga se rompe.
4. «Funciona bien» no es una métrica. Tareas completadas, intervención humana, costo por tarea exitosa y tiempo, sí.
5. Si no podés nombrar la métrica y el umbral antes de construir, no estás delegando: estás experimentando.

---

## Definitions and terminology

- **Agente** — sistema que decide el paso siguiente, actúa sobre algo fuera de la conversación y evalúa el resultado. Formalmente: percibe su entorno, actúa sobre él y persigue una medida de desempeño.
- **LLM** — modelo que responde; no decide la secuencia, no toca sistemas, no verifica el resultado.
- **Las cuatro piezas** — entorno (tus sistemas, archivos, mails, la web) · percepciones (lo que puede ver antes de decidir) · acciones (lo que puede tocar) · medida de desempeño (cómo sabés si sirvió).
- **Niveles de autonomía** — 1 sugiere · 2 ejecuta con aprobación · 3 ejecuta y avisa.
- **Agent washing** — renombrar como «agéntico» un chatbot, asistente o RPA preexistente.
- **MCP (Model Context Protocol)** — estándar único para conectar modelos con herramientas y datos. Nace nov 2024; donado a la Agentic AI Foundation (Linux Foundation) en dic 2025.
- **Eval** — set fijo de casos con respuesta conocida contra el que se corre el agente de forma repetible. Una planilla, no un proyecto técnico.
- **Matriz de confusión** — forma de contar cuando la tarea es binaria: verdadero positivo · falsa alarma (falso positivo) · se le escapó (falso negativo) · verdadero negativo.
- **Costo por tarea exitosa** — costo total ÷ tareas completadas bien. El denominador son los resultados usados, no los intentos.
- **Tasa de intervención humana** — tareas que necesitaron que alguien meta mano ÷ total.
- **Ficha de Decisión** — el entregable de la clase: una página, seis campos, sobre una tarea real del alumno.
- **Faro** — el agente de ejemplo que los alumnos construyeron en las dos clases anteriores; produce un reporte semanal los lunes. Se usa como caso corriente en toda la clase.
- **Atlas** — la organización ficticia del caso; el «jefe de Atlas» es quien hace la pregunta disparadora («Faro anda bien, ¿lo escalamos?»).
- **Parking lot** — lo que queda sin responder en clase y se contesta al inicio de la siguiente. Regla nueva de la materia.

---

## Evidence and examples

| Cifra | Qué dice | Fuente citada en el deck |
|---|---|---|
| 95 % | de los pilotos empresariales de IA generativa sin impacto medible en el P&L | MIT Media Lab · Project NANDA, «The GenAI Divide» (agosto 2025). 150 entrevistas a ejecutivos, 350 empleados encuestados, 300 despliegues públicos analizados. |
| USD 30–40 mil millones | invertidos por empresas en IA generativa (base del 95 %) | MIT Project NANDA (2025) |
| 39 % | reporta algún impacto en EBIT atribuible a IA; la mayoría de ese grupo dice que es < 5 % | McKinsey, State of AI |
| +40 % | de los proyectos de IA agéntica se cancelará antes de fines de 2027 | Gartner, jun 2025 · 3.400 organizaciones |
| ~130 | proveedores agénticos reales, de miles que se anuncian como tales | Gartner, comunicado de prensa (junio 2025) |
| 80 % vs 33 % | tiene al menos un agente en producción (2026 vs 2024) | Gartner Q1 2026 |
| 31 % / 51 % / 70 % / 80 % | cuatro cifras de adopción que dicen responder la misma pregunta | S&P Global / McKinsey · encuestas de proveedores · Google Cloud (2026) · Gartner (Q1 2026) |
| ~97 M / ~100 mil | descargas mensuales de MCP en mar 2026 vs nov 2024; +5.800 servidores publicados | (no atribuida explícitamente en el deck) |
| 0,95^10 ≈ 60 % | tasa de éxito de una tarea de 10 pasos con 95 % de acierto por paso | aritmética propia |
| ~50 % de los puestos | ya tiene al menos un cuarto de sus tareas tocadas por el modelo | Anthropic Economic Index (2026) |
| 80 % más barato | regla gruesa del umbral económico — presentada explícitamente como referencia, no como ley | «circula en la industria», sin atribución |

**Ejemplo trabajado — costo por tarea exitosa (Faro, reporte de los lunes):**
costo total del mes USD 40 · 4 corridas · USD 10 por corrida · 1 corrida salió mal y se rehízo a mano → **USD 13,3 por reporte utilizable**, más una hora de una persona.

**Ejemplo de asimetría de error (Faro):** una falsa alarma cuesta cinco minutos de revisión; una que se escapa puede costar un reporte mal enviado.

**Continuidad con clases anteriores:** los conectores autorizados en el Milestone 1 de Faro son servidores MCP; el `CLAUDE.md` pedido al cerrar el Milestone 3 es el cerrojo de memoria en la práctica; las cuatro piezas de memoria (`.md`, Instructions, Skills, Memory) se vieron «el martes»; el tema de permisos y auditoría se vio «el sábado».

---

## Inconsistencies / open questions

- **Slide 2 tiene placeholders sin completar.** Las tres preguntas abiertas del parking lot de la clase anterior figuran como `[completar antes de la clase — pregunta abierta 1/2/3]`. Hay que llenarlas o eliminar el bloque.
- **Cifra de MCP sin atribución.** Los ~97 M de descargas mensuales y los +5.800 servidores publicados (mar 2026) no llevan fuente citada, a diferencia del resto de las cifras del deck.
- **El «80 % más barato» no tiene fuente.** El propio deck lo marca como regla que «circula en la industria» y pide tratarla como referencia. Conviene mantener ese hedge en el redraft.
- **Las cuatro cifras de adopción se presentan como no reconciliables a propósito** (es un ejercicio de criterio, no un dato). El redraft no debería intentar «resolver» cuál es la verdadera.
- **Slide 30 (Anthropic Economic Index) describe el reparto empresas/personas sin dar los porcentajes concretos** — el deck aclara que «las cifras no suman 100» pero no las enumera en el texto extraíble. Si el redraft quiere números, hay que ir a la fuente.
- **Falta la referencia explícita a Russell & Norvig** en la definición formal — es deliberado («no hace falta nombrarlos», según las notas del orador).
- **Timings suman 120 min pero la slide 47 va de 113 a 120** dejando 7 minutos para preguntas; el break de 7 min (slide 32) está entre los bloques 03 y 04.

---

## Images / diagrams

- `clase-4-agent-fundamentals-v3.pptx/images/logo-iae.png` — **Depiction:** logo institucional IAE Business School / Universidad Austral, en la portada. **Why it matters:** identidad de marca de la plantilla; no aporta contenido. **Transcribed text:** «IAE Business School · Universidad Austral».

El deck no contiene diagramas rasterizados: todos los esquemas (anatomía del agente, matriz de confusión, tabla de métricas, líneas de tiempo) están construidos con formas nativas de PowerPoint. En el redraft esos esquemas se re-expresan como diagramas ASCII para que Polish los renderice a SVG. Los candidatos son:

1. **Anatomía del agente** (slide 10) — agente · entorno · percibe · actúa · medida de desempeño, con el bucle cerrado.
2. **Los tres niveles de autonomía** (slide 11) — escala 1→3 con el criterio de elección.
3. **Las tres olas anteriores** (slide 24) — línea de tiempo 80s / 2010s / 2016–2020 con prometía vs por qué no escaló.
4. **Cronología de MCP** (slide 26) — 2023 → nov 2024 → 2025 → dic 2025 → mar 2026.
5. **Las cuatro piezas de memoria** (slide 27) — .md · Instructions · Skills · Memory.
6. **La curva de confiabilidad compuesta** (slide 29) — 0,95^n cayendo con la longitud de la cadena.
7. **Tabla de las cuatro métricas** (slide 35) — pregunta · métrica · cómo se mide.
8. **Matriz de confusión** (slide 40) — 2×2 con las dos casillas rojas.
9. **El filtro de delegabilidad** (slide 20) — cuatro preguntas con los tres desenlaces.
10. **La Ficha de Decisión** (slide 44) — seis campos.

---

## Raw / preserved excerpts

### Estructura y timings — las 47 slides

| # | Rótulo | Título | Tiempo |
|---|---|---|---|
| 1 | Portada | Agent Fundamentals: adopción, historia y métricas | — |
| 2 | ANTES DE EMPEZAR | Lo que quedó abierto el martes pasado | 00–03 |
| 3 | VOTACIÓN 1 | Antes de empezar, votá | 03–07 |
| 4 | RESPUESTA | 95 % | — |
| 5 | POR QUÉ ESTA CLASE | Hoy no aprendés a construir. Aprendés a decidir. | 09–12 |
| 6 | ENCUADRE | «Faro anda bien. ¿Lo escalamos al resto del equipo?» | 12–15 |
| 7 | Divisor | 01 Fundamentos | 15–33 |
| 8 | FUNDAMENTOS · LA DEFINICIÓN INTUITIVA | Un LLM contesta. Un agente hace. | — |
| 9 | FUNDAMENTOS · EL CONTRAPUNTO | Qué no es un agente | — |
| 10 | FUNDAMENTOS · LA DEFINICIÓN FORMAL | Qué es, formalmente, un agente | — |
| 11 | FUNDAMENTOS · CUÁNTA CORREA | Tres niveles de autonomía | — |
| 12 | CIERRE DEL BLOQUE 01 | (definición de las tres condiciones) | — |
| 13 | Divisor | 02 Adopción | 33–53 |
| 14 | ADOPCIÓN · DÓNDE ESTAMOS | Cuatro cifras para la misma pregunta | — |
| 15 | ADOPCIÓN · LA BRECHA | Adopción alta, retorno bajo | — |
| 16 | ADOPCIÓN · DIAGNÓSTICO | Por qué fallan | — |
| 17 | VOTACIÓN 2 | ¿Cuántos son agénticos de verdad? | — |
| 18 | ADOPCIÓN · EL MERCADO | Agent washing | — |
| 19 | ADOPCIÓN · QUÉ FUNCIONA | Qué hacen los que sí capturan valor | — |
| 20 | ADOPCIÓN · EL FILTRO | ¿Es delegable? | — |
| 21 | CIERRE DEL BLOQUE 02 | (el cuello de botella no es el modelo) | — |
| 22 | Divisor | 03 Historia | 53–70 |
| 23 | HISTORIA · CÓMO LA VAMOS A VER | Esto no es historia de la computación | — |
| 24 | HISTORIA · POR QUÉ NO FUNCIONÓ ANTES | Tres olas que prometieron lo mismo | — |
| 25 | HISTORIA · CERROJO 1 DE 3 | El modelo que planifica | — |
| 26 | HISTORIA · CERROJO 2 DE 3 | Las manos | — |
| 27 | HISTORIA · CERROJO 3 DE 3 | La memoria | — |
| 28 | VOTACIÓN 3 | Si cada paso sale bien 19 de cada 20 veces… | — |
| 29 | HISTORIA · EL CERROJO QUE SIGUE CERRADO | La confiabilidad se compone — y se derrumba | — |
| 30 | HISTORIA · DÓNDE ESTAMOS PARADOS | Las empresas automatizan. Las personas se aumentan. | — |
| 31 | CIERRE DEL BLOQUE 03 | (manos, memoria y estándar) | — |
| 32 | PAUSA | Break — 7 minutos, volvemos a las 20:17 | 70–77 |
| 33 | Divisor | 04 Métricas | 77–101 |
| 34 | MÉTRICAS · EL PROBLEMA | «Faro anda bien. ¿Lo escalamos?» | — |
| 35 | MÉTRICAS · EL CORAZÓN DE LA CLASE | Cuatro preguntas, cuatro métricas | — |
| 36 | MÉTRICAS · LA QUE CASI NADIE MIRA | Costo por tarea exitosa, no por consulta | — |
| 37 | MÉTRICAS · LA TRAMPA | Si la intervención no baja, el trabajo no se redujo: se reubicó | — |
| 38 | MÉTRICAS · LO MÁS ACCIONABLE DE HOY | Cómo armar un eval sin ser data scientist | — |
| 39 | VOTACIÓN 4 | En tu tarea, ¿qué error duele más? | — |
| 40 | MÉTRICAS · CÓMO SE CUENTA | No todos los errores cuestan igual | — |
| 41 | MÉTRICAS · RIESGO | Tres preguntas que van al lado de las cuatro métricas | — |
| 42 | CIERRE DEL BLOQUE 04 | (nombrar la métrica y el umbral) | — |
| 43 | Divisor | 05 Decidir | 101–113 |
| 44 | DECIDIR · EL FRAMEWORK | La Ficha de Decisión | 101–108 |
| 45 | DECIDIR · CÓMO SE CORRIGE | Cómo voy a corregir tu ficha | 108–113 |
| 46 | CIERRE | Los cinco takeaways de hoy | — |
| 47 | QUÉ SIGUE | Antes de la próxima sesión | 113–120 |

**Reparto por bloque:** apertura 6 slides (1–6) · 01 Fundamentos 6 (7–12) · 02 Adopción 9 (13–21) · 03 Historia 10 (22–31) · break 1 (32) · 04 Métricas 10 (33–42) · 05 Decidir 3 (43–45) · cierre 2 (46–47).

**Anatomía recurrente de cada bloque:** slide divisora con el rail de los cinco bloques + rango de tiempo → 3 a 5 slides de contenido → slide de «CIERRE DEL BLOQUE NN» con una sola frase en grande. Las votaciones se intercalan y siempre van seguidas de la slide que revela la respuesta.

---

### Las cuatro votaciones (Slido)

**Votación 1 (slide 3, 03–07 min).** «Sobre unos USD 30–40 mil millones invertidos por empresas en IA generativa, ¿qué porcentaje de los pilotos mostró impacto medible en el P&L?» A) 60 % · B) 35 % · C) 15 % · D) 5 %. → Reveal en slide 4: el 95 % **no** produjo impacto medible. *Nota: crear el evento de Slido ANTES de la clase; el reveal es el gancho.*

**Votación 2 (slide 17).** «Gartner revisó a los miles de proveedores que hoy se presentan como agénticos. ¿Cuántos lo son en serio?» A) ~1.300 · B) ~600 · C) ~130 · D) ~40. → Correcta **C**, revelada en slide 18.

**Votación 3 (slide 28).** «Un agente acierta el 95 % de los pasos individuales. En una tarea de diez pasos encadenados, ¿qué porcentaje de las tareas termina bien?» A) 95 % · B) 86 % · C) 74 % · D) 60 %. → Correcta **D**. «Esta es la única aritmética de la clase — y la más importante.» Al revelar, decir en voz alta: 0,95 elevado a 10 da 0,60.

**Votación 4 (slide 39).** «Pensá la tarea repetitiva que más te consume. Si un agente la hiciera, ¿cuál de los dos errores te saldría más caro?» A) Una falsa alarma: marcó algo que no era · B) Que se le escape: no marcó algo que sí era · C) Los dos cuestan parecido · D) No lo tengo medido. → **No hay respuesta correcta: es diagnóstica.** Mostrar la distribución y usarla para entrar a la matriz de confusión.

---

### Notas del orador — verbatim

- **Slide 1:** «Clase 4. Compartir pantalla 10 min antes. Cronómetro visible.»
- **Slide 2:** «3 minutos máximo. Es el gesto de mayor retorno de toda la clase.»
- **Slide 3:** «Crear el evento de Slido ANTES de la clase. No adelantes contenido: el reveal es el gancho.»
- **Slide 5:** «3 minutos. Setea la expectativa: decí en voz alta las tres cosas que van a poder hacer al salir. No adelantes contenido, solo el contrato.»
- **Slide 6:** «Decí las reglas de la sesión online: cámara encendida si se puede, preguntas al chat y se responden al cierre de cada bloque, cuatro votaciones de Slido durante la clase, break de 7 min a las 20:10 que se respeta.»
- **Slide 8:** «3 minutos. Es vocabulario, no teoría. Si preguntan por ChatGPT: es un LLM, y solo en algunos modos le dieron manos.»
- **Slide 9:** «4 minutos. Recorré las cuatro columnas rápido y cerrá con el test de las tres preguntas.»
- **Slide 10:** «4 minutos. Es Russell & Norvig, no hace falta nombrarlos. La cuarta pieza es la clave: la definición formal ya exige una métrica. "Sin medida de desempeño no tenés un agente, tenés una demo". Avisá que la pieza "acciones" vuelve en el bloque 03.»
- **Slide 11:** «4 minutos. Preguntá al aula en qué nivel está Faro hoy. La respuesta esperada es el 2 — y sirve para justificar por qué siguen en el medio.»
- **Slide 12:** «1 minuto. Leela y pasá. Es la definición que van a repetir en el examen y en la oficina.»
- **Slide 14:** «Ejercicio de criterio, no dato. Preguntá al aula cuál creen que es la verdadera antes de revelar.»
- **Slide 17:** «Votación 2. Slido, 60 segundos, no adelantes. La correcta es C (~130), se revela en la slide siguiente.»
- **Slide 23:** «Decí la frase "si suena a museo, párenme". Es el seguro contra el reclamo de exceso de teoría.»
- **Slide 25:** «3 minutos. No expliques cómo razona un modelo: la lección es de gestión.»
- **Slide 28:** «Votación 3. 60 segundos. La correcta es D (60 %). Al revelar decilo en voz alta: 0,95 elevado a 10 da 0,60.»
- **Slide 29:** «La única aritmética de la clase. Decila en voz alta: 0,95 elevado a 10 da 0,60.»
- **Slide 32:** «Cronómetro visible. Se respeta: el feedback anterior marcó que los breaks no se respetaban.»
- **Slide 38:** «Bajá la velocidad acá. Es la pieza más accionable de la clase entera.»
- **Slide 39:** «Votación 4. No hay respuesta correcta: es diagnóstica. Mostrá la distribución y usala para entrar a la matriz.»
- **Slide 44:** «7 minutos. Completala en vivo sobre Faro, campo por campo. Bajá la velocidad en el campo 4: escribí los dos números en pantalla. No pidas que la completen ahora.»
- **Slide 45:** «4 minutos. Es la rúbrica. Decí que con esas tres preguntas vas a corregir, y que la primera presencial abre leyendo tres fichas.»
- **Slide 46:** «4 minutos. Leé los cinco y hacé la pausa: "si alguno no te quedó claro, al chat ahora". Esperá de verdad los 30 segundos — es el único control de comprensión de la clase.»

---

### Frases-ancla del deck (candidatas a conservar verbatim en el redraft)

- «Hoy no aprendés a construir. Aprendés a decidir.»
- «Un LLM contesta. Un agente hace.»
- «La diferencia no es cuánto sabe. Es qué puede tocar y quién decide el próximo paso.»
- «Sin medida de desempeño no tenés un agente, tenés una demo.»
- «Un agente decide el paso siguiente, toca algo fuera de la conversación y mira si le salió bien. Si falta una de las tres, es otra cosa.»
- «No preguntes de dónde salió el número. Preguntá qué contaron exactamente.»
- «Si el proyecto se llama "Proyecto IA", ya arrancó mal.»
- «El cuello de botella no es el modelo. Es el proceso que nadie rediseñó y la métrica que nadie definió.»
- «Preguntale a tu proveedor si habla MCP. Si no, comprás lock-in.»
- «La autonomía sin verificación no es un producto. Es una demo.»
- «Las tres murieron por lo mismo — frágiles ante la excepción. Y la excepción es donde vive el trabajo real.»
- «No es desconfianza: es aritmética.»
- «Las empresas automatizan. Las personas se aumentan.»
- «"Funciona bien" no es una respuesta: es una opinión.»
- «El denominador son los resultados que usaste, no los intentos que hiciste.»
- «Si la intervención no baja, el trabajo no se redujo: se reubicó.»
- «El umbral real lo fija el costo del error, no el precio del token.»
- «"Eval" suena a proyecto técnico. Es una planilla.»
- «Si no podés escribirlo, todavía no podés delegarlo.»
- «El set de casos se arma ANTES de construir el agente.»
- «El umbral para matarlo es el que nadie escribe.»
- «Si no podés nombrar la métrica y el umbral antes de construir, no estás delegando: estás experimentando.»

---

### Reglas de la sesión y elementos operativos

- Modalidad virtual; cámara encendida si se puede; preguntas al chat, contestadas al cierre de cada bloque.
- Cuatro votaciones de Slido, 60 segundos cada una.
- Break de 7 minutos a las 20:10, se respeta (feedback previo marcó que no se respetaban).
- **Parking lot** como regla nueva de la materia: lo que queda sin responder se anota y se contesta al inicio de la clase siguiente. Siempre.
- Compartir pantalla 10 minutos antes; cronómetro visible.
- **Entregable:** la Ficha de Decisión sobre una tarea propia, una página, seis campos, los dos umbrales con número. Handout en la plataforma; se sube al portafolio del grupo.
- La primera presencial arranca leyendo tres fichas en voz alta.
