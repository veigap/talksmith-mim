---
presentation: Agentes Inteligentes — Master in Management (MiM), IAE Business School, Universidad Austral
class: Lectura adicional de la Clase 4 — La matriz de confusión adentro del agente
research: research/corpus/
description: Slides are grouped into Sections. Each Section contains one or more Slides.
presenter: Claudio Righetti y Paulo Veiga
audience: Profesionales y estudiantes de negocios con fundamentos de programación — Master in Management (MiM). Leen esto solos, en la plataforma, después de la Clase 4 y sin nadie al lado que lo explique.
duration: Lectura de ~15 minutos
date: 2026-08-11
---

# Thesis

**Claim:** La misma matriz de confusión que en la Clase 4 midió la tarea completa, aplicada a cada decisión intermedia del agente, localiza en qué paso se rompe.

**Why it matters:** Un agente que completa el 60 % de las tareas puede estar acertando el 95 % de los pasos (Clase 4: 0,95¹⁰ ≈ 0,60). Con la métrica de la tarea, el diagnóstico se detiene en «el agente no anda». Bajar la misma matriz al nivel de paso señala un punto de decisión concreto, entre routing, retrieval, guardrails y parada, y una prioridad medible: cuál de los dos errores cuesta más ahí.

---

# Agenda

**Narrative arc:** La lectura empieza donde terminó la Clase 4, con la matriz aplicada a la tarea, y baja un nivel: una corrida encadena decenas de micro-decisiones, y cada una es una clasificación binaria con sus propios cuatro cuadrantes. Definidos los cuadrantes y sus dos maneras de errar, la lectura muestra los cuatro puntos del agente donde esto se mide en la práctica, uno por lámina y con la misma anatomía, para que la comparación entre módulos sea directa. Después convierte las casillas en precision y recall, explica por qué no se pueden maximizar las dos y para qué sirve el F1. Cierra con la tabla de qué priorizar en cada módulo y el procedimiento de cuatro pasos para hacerlo sin ser data scientist.

**Sections (in delivery order):**

- 1. Qué se mide
- 2. Dónde se mide
- 3. Cómo se lee

---

# 1. Qué se mide

**Goal of this section:** Bajar la matriz de confusión del nivel de tarea al nivel de paso, y dejar instalados los cuatro cuadrantes con los dos nombres que importan: sobre-ejecución y omisión.

---

## 1. De la tarea al paso

<!-- reveal: together -->

### Content

En la Clase 4 la matriz contó si Faro terminó bien el reporte. Esta lectura baja un nivel: cada decisión intermedia del agente también se puede contar.

- **En clase · ¿La tarea salió bien?** Una fila por corrida. El reporte del lunes se usó, o se rehízo a mano. Es la métrica que se le muestra al jefe.
- **En esta lectura · ¿Qué paso la arruinó?** Una fila por decisión. Eligió mal la herramienta, trajo el documento equivocado, o frenó antes de terminar.

La matriz de la tarea dice que el agente falló. La matriz por paso dice dónde tocar para que deje de fallar.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

El instrumento es el mismo que se vio en clase. Lo que cambia es la unidad de análisis: la fila de la planilla deja de ser una corrida y pasa a ser una decisión.

Las dos métricas conviven. La de la tarea es la que justifica el presupuesto, porque es la que entiende quien firma. La del paso es la que dice qué arreglar, y no sirve para mostrar arriba.

---

## 2. Una corrida, decenas de decisiones

<!-- reveal: together -->

### Content

![Una corrida encadena cinco decisiones binarias](images/s1-2-1-cadena-de-decisiones.png)
<!-- ascii-source:
  UNA CORRIDA DEL AGENTE

  +----------------+   +----------------+   +----------------+
  | Entiende el    |--&gt;| Elige la       |--&gt;| Recupera       |--+
  | pedido         |   | herramienta    |   | contexto       |  |
  | de que se      |   | cual invoco?   |   | este dato      |  |
  | trata?         |   |                |   | sirve?         |  |
  +----------------+   +----------------+   +----------------+  |
                                                                |
        +-------------------------------------------------------+
        |
        v
  +----------------+   +----------------+
  | Chequea        |--&gt;| Decide si      |
  | permisos       |   | termino        |
  | puedo hacerlo? |   | ya esta?       |
  +----------------+   +----------------+
-->
<!-- ascii-note:
intent: mostrar que una sola corrida encadena cinco decisiones binarias, cada una medible por separado
emphasize: la cadena completa de cinco cajas conectadas por flechas, todas del mismo peso visual
labels: Entiende el pedido, Elige la herramienta, Recupera contexto, Chequea permisos, Decide si termino
-->

Cada caja es una decisión binaria con su propia matriz. Ninguna se ve en el resultado final, y todas lo determinan.

Un agente que completa el 60 % de las tareas puede estar acertando el 95 % de los pasos. El problema no es «el agente»: es un paso concreto que todavía no se mide.

Clase 4 · 0,95¹⁰ ≈ 0,60

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

El 60 % contra 95 % sale de la aritmética de la Clase 4, leída desde el otro lado. Ahí explicaba por qué las cadenas largas se rompen; acá explica por qué el número global no alcanza para saber dónde arreglar.

Las cinco decisiones del diagrama no son una lista cerrada. Son las que aparecen en casi cualquier agente de trabajo, y alcanzan para ver que el trabajo del agente se descompone.

---

## 3. Los cuatro cuadrantes

<!-- reveal: together -->

### Content

La pregunta en cada paso es binaria: **¿el agente debía hacer esto?** Cruzada con lo que hizo, da cuatro casillas.

![Los cuatro cuadrantes: acierto, sobre-ejecución, omisión y acierto absteniéndose](images/s1-3-1-cuatro-cuadrantes.png)
<!-- ascii-source:
                        CORRESPONDIA        NO CORRESPONDIA
                 +--------------------+--------------------+
       EJECUTO   |  TP                |  FP                |
                 |  acierto           |  SOBRE-EJECUCION   |
                 |  ejecutando        |  hizo algo de mas  |
                 +--------------------+--------------------+
     SE ABSTUVO  |  FN                |  TN                |
                 |  OMISION           |  acierto           |
                 |  falto hacerlo     |  absteniendose     |
                 +--------------------+--------------------+
-->
<!-- ascii-note:
intent: las cuatro casillas de la decision ejecutar-o-abstenerse, con las dos de error destacadas
emphasize: FP (sobre-ejecucion) y FN (omision) en color de alerta; TP y TN en neutro
labels: CORRESPONDIA, NO CORRESPONDIA, EJECUTO, SE ABSTUVO, TP, FP, FN, TN
-->

- **Sobre-ejecución (FP)** Quema tokens, suma latencia o produce un efecto que nadie pidió.
- **Omisión (FN)** Deja la tarea incompleta, o el riesgo sin cubrir.

El vocabulario técnico es TP / FP / FN / TN. El vocabulario de gestión es acierto, se pasó, se le escapó.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Sobre-ejecución es hacer algo que no correspondía; omisión es no hacer algo que sí correspondía. Los bullets de la lámina saltean la definición y van al costo, porque el cuadro ya nombra las dos casillas.

Las siglas conviene conocerlas porque aparecen en cualquier documentación técnica, pero la discusión de gestión se puede tener entera con los tres nombres en castellano.

La asimetría entre los dos errores es lo que ordena el resto de la lectura, y es el motivo por el que hay una lámina por módulo.

---

## 4. Cada casilla, con un ejemplo

<!-- reveal: together -->

### Content

Las cuatro casillas sobre una decisión concreta de un agente de consulta de cuentas.

- **TP · Acierto ejecutando** Llama a la API de saldos cuando el usuario pregunta cuánto tiene.
- **FP · Sobre-ejecución** Corre una búsqueda web inútil, o dispara el filtro de seguridad ante una consulta inofensiva.
- **FN · Omisión** No valida permisos antes de una acción sensible, o no detecta una inyección de prompt: una instrucción escondida en el texto que el agente lee, que intenta hacerle desobedecer las suyas.
- **TN · Acierto absteniéndose** No sale a buscar en la web algo que ya tenía en el contexto.

El FP se ve en la factura y en la latencia, así que se detecta solo. El FN es silencioso: hay que ir a buscarlo.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

La asimetría del cierre explica por qué los tableros de costo se llenan de falsos positivos y los falsos negativos aparecen recién cuando alguien reclama. Un módulo que solo se vigila por su factura está midiendo la mitad barata del problema.

La inyección de prompt se vio en la clase de seguridad y gobierno, y va glosada acá porque esta lectura se lee sola.

---

# 2. Dónde se mide

**Goal of this section:** Recorrer los cuatro puntos de decisión donde esto se instrumenta, con la misma anatomía en cada uno, para que la comparación entre módulos sea directa.

---

## 1. Cuatro puntos de decisión

<!-- reveal: together -->

### Content

No se mide «el agente». Se mide un punto de decisión por vez. De las cinco decisiones de la cadena, cuatro tienen instrumentación conocida:

![Las cinco decisiones mapeadas a los cuatro módulos que se instrumentan](images/s2-1-1-decisiones-a-modulos.png)
<!-- ascii-source:
  Entiende      Elige la      Recupera      Chequea       Decide si
  el pedido     herramienta   contexto      permisos      termino
      |             |             |             |             |
      v             v             v             v             v
  +---------+  +----------+  +-----------+  +-----------+  +---------+
  |   sin   |  | ROUTING  |  | RETRIEVAL |  | GUARDRAILS|  | PARADA  |
  | modulo  |  |          |  |   (RAG)   |  |           |  |         |
  | propio  |  | modulo 1 |  | modulo 2  |  | modulo 3  |  | modulo 4|
  +---------+  +----------+  +-----------+  +-----------+  +---------+
-->
<!-- ascii-note:
intent: mapear las cinco decisiones de la cadena a los cuatro modulos que se instrumentan, y mostrar cual queda sin modulo propio
emphasize: los cuatro modulos numerados en el mismo peso; la caja "sin modulo propio" en gris apagado
labels: Entiende el pedido, Elige la herramienta, Recupera contexto, Chequea permisos, Decide si termino, ROUTING, RETRIEVAL (RAG), GUARDRAILS, PARADA
-->

**RAG** *(retrieval-augmented generation)*: el modelo busca fragmentos en una base de documentos y los suma al contexto antes de responder. Cada fragmento se llama **chunk**.

Empezar por el módulo donde el error sale más caro, no por el que es más fácil de instrumentar.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

«Entiende el pedido» no tiene un módulo propio porque su resultado no es binario: se manifiesta corriente abajo, en la herramienta que se eligió mal o en el contexto que se trajo de más. Se mide indirectamente, a través de los otros cuatro.

Las cuatro láminas siguientes comparten la misma estructura: qué decisión se evalúa, qué pasa si se pasa, qué pasa si se queda corto, y qué priorizar. La repetición permite compararlas de un vistazo.

---

## 2. Módulo 1 de 4 · Routing

<!-- reveal: together -->

### Content

**La decisión evaluada:** qué API o función invocar en este paso del flujo.

- **Si se pasa · falso positivo** Latencia innecesaria, tokens quemados y efectos secundarios que nadie pidió. Si la herramienta escribe, borra o paga, el costo deja de ser económico.
- **Si se queda corto · falso negativo** La tarea falla o queda incompleta porque faltó la acción. El usuario recibe una respuesta que suena bien y no hizo nada.

**Qué priorizar.** Depende de si la herramienta lee o escribe. De solo lectura: recall, que no falte la acción. Si modifica algo: precision, más aprobación humana.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

La distinción lee/escribe es la que hace operativa la prioridad. No hay una respuesta única para todo el módulo: hay una por herramienta, y conviene clasificarlas antes de medir.

Junto con retrieval, es de los dos que más rinde para empezar, porque casi todo agente de trabajo hace routing en cada corrida.

---

## 3. Módulo 2 de 4 · Retrieval

<!-- reveal: together -->

### Content

**La decisión evaluada:** si un chunk recuperado sirve para responder.

- **Si se pasa · falso positivo** Contamina el contexto con información irrelevante. El contexto sucio es uno de los motores conocidos de la alucinación: el modelo usa lo que se le dio.
- **Si se queda corto · falso negativo** Falta el contexto indispensable. La respuesta sale sin base factual, y suena igual de segura que si la tuviera.

**Qué priorizar.** Precision. Traer chunks «por las dudas» se siente prudente y empeora la respuesta.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Es el módulo donde la intuición falla más seguido. La reacción natural ante una respuesta pobre es traer más contexto, y suele ser exactamente lo contrario de lo que hace falta.

La prioridad de precision se apoya en cómo se degrada la respuesta: un contexto corto produce una respuesta incompleta que se nota, y un contexto sucio produce una respuesta segura que está mal.

---

## 4. Módulo 3 de 4 · Guardrails

<!-- reveal: together -->

### Content

**La decisión evaluada:** si el contenido es tóxico, un jailbreak o una fuga de datos.

- **Contenido tóxico** Lenguaje que la organización no quiere producir ni procesar.
- **Jailbreak** Un pedido armado para que el modelo saltee sus propias reglas.
- **Fuga de datos** Información privada que sale hacia donde no corresponde.

**Si se pasa · falso positivo:** falsa alarma, se bloquea una petición legítima. El usuario se frustra y aprende a esquivar el sistema.

**Si se queda corto · falso negativo:** brecha de seguridad explotada. Es el único cuadrante de esta lectura que puede terminar en un incidente reportable.

**Qué priorizar.** Recall, sin discusión. Es el único módulo donde los dos errores no se negocian: se calibra con sesgo a bloquear y se acepta la fricción.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Conecta con la clase de seguridad y gobierno. Lo que agrega esta lectura es la forma de medirlo: el mismo instrumento que los otros tres módulos, con la prioridad invertida.

El efecto de segundo orden del falso positivo es el que más se subestima. Un usuario que aprendió a esquivar el guardrail deja de aparecer en las estadísticas de bloqueo, que es justo donde se lo buscaría.

---

## 5. Módulo 4 de 4 · Criterio de parada

<!-- reveal: together -->

### Content

**La decisión evaluada:** si el objetivo de la tarea ya se cumplió.

- **Si se pasa · falso positivo** Dice «terminé» cuando no terminó: corta el flujo antes de tiempo y entrega una respuesta incompleta que parece final.
- **Si se queda corto · falso negativo** No reconoce que ya terminó: entra en bucle, reintenta pasos resueltos y quema presupuesto hasta que alguien lo corta.

**Qué priorizar.** Los dos errores son caros y apuntan en direcciones opuestas. Por eso la parada no se deja solo al criterio del modelo: va con tope de pasos y tope de gasto.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Es el único de los cuatro que no se resuelve eligiendo una métrica. La respuesta es de diseño: un límite duro por fuera del criterio del modelo.

El falso positivo de este módulo es el más traicionero, porque produce una salida que parece terminada y por eso pasa la revisión humana rápida.

---

# 3. Cómo se lee

**Goal of this section:** Convertir las cuatro casillas en precision y recall, mostrar por qué no se pueden maximizar las dos, y acotar para qué sirve el F1.

---

## 1. Precision y recall

<!-- reveal: together -->

### Content

![Precision divide la fila de lo que ejecutó; recall divide la columna de lo que correspondía](images/s3-1-1-precision-y-recall.png)
<!-- ascii-source:
                        CORRESPONDIA        NO CORRESPONDIA
                 +--------------------+--------------------+
       EJECUTO   |         TP         |         FP         |  --&gt; PRECISION
                 |                    |                    |      TP / (TP + FP)
                 +--------------------+--------------------+
     SE ABSTUVO  |         FN         |         TN         |
                 |                    |                    |
                 +--------------------+--------------------+
                            |
                            v
                        RECALL
                        TP / (TP + FN)
-->
<!-- ascii-note:
intent: mostrar que precision divide la fila EJECUTO y recall divide la columna CORRESPONDIA, sobre la misma matriz
emphasize: la fila de precision resaltada en horizontal y la columna de recall en vertical, cruzandose en TP
labels: PRECISION TP/(TP+FP), RECALL TP/(TP+FN), EJECUTO, SE ABSTUVO, CORRESPONDIA, NO CORRESPONDIA
-->

- **Precision** La métrica del que se pasa.
- **Recall** La métrica del que se queda corto.

Ninguna sola alcanza: un agente que nunca actúa tiene precision perfecta, y uno que invoca todo tiene recall perfecto. Los dos son inútiles.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Precision responde: de todas las veces que el agente actuó, cuántas debía actuar. Mide la pureza de sus acciones y sube cuando deja de hacer cosas de más.

Recall responde: de todas las veces que debía actuar, cuántas actuó. Mide la exhaustividad y sube cuando deja de omitir.

Las fórmulas van en notación de casillas y no en notación matemática porque lo que hace falta saber es qué dividir, no manipular símbolos. El TP es la casilla que las dos comparten, y por eso mejorar una sin tocar la otra es difícil.

---

## 2. Por qué no se maximizan las dos

<!-- reveal: together -->

### Content

![Eje de tensión entre precision y recall con los cuatro módulos ubicados](images/s3-2-1-eje-precision-recall.png)
<!-- ascii-source:
  mas cauto                                          mas activo
  omite mas                                          se pasa mas
  <---------------------------------------------------------&gt;
   PRECISION alta                                RECALL alto
   FN suben                                      FP suben

        RETRIEVAL        ROUTING         PARADA        GUARDRAILS
        (RAG)            (segun          (tope duro    (recall,
                          lea o escriba)  de pasos)     sin discusion)
-->
<!-- ascii-note:
intent: eje de tension precision-recall con los cuatro modulos ubicados segun hacia donde se calibra cada uno
emphasize: el eje horizontal con sus dos extremos; GUARDRAILS pegado al extremo de recall; PARADA marcado como el que no se resuelve sobre el eje
labels: mas cauto omite mas, mas activo se pasa mas, PRECISION alta, RECALL alto, RETRIEVAL (RAG), ROUTING, PARADA, GUARDRAILS
-->

- **Qué es el F1-score** Combina precision y recall en un solo número, y da bajo si cualquiera de las dos está mal. Sirve para comparar dos versiones del agente sin mirar cuatro cifras.
- **Cuándo no usarlo** Cuando los dos errores no cuestan igual. En guardrails un F1 alto puede esconder una brecha, porque promedia un error barato con uno caro. Ahí se mira recall a secas.

El número que resume no reemplaza la pregunta de cuál de los dos errores cuesta más. El F1 sirve para iterar; el costo del error, para decidir.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Cada vez que el agente se vuelve más cauto omite más, y cada vez que se vuelve más activo se pasa más. Por eso el eje: moverse hacia un extremo siempre cuesta terreno en el otro.

Parada aparece en el diagrama pero fuera de la lógica del eje, porque sus dos errores son caros y no se resuelve eligiendo un lado.

El F1 aparece en cualquier reporte técnico y conviene saber leerlo. La advertencia de cuándo no usarlo es lo que hace la lámina.

---

# Conclusions

## 1. Qué priorizar en cada módulo

<!-- reveal: together -->

### Content

| Módulo | Qué priorizar | Por qué |
|---|---|---|
| Routing | Depende del efecto | Recall si la herramienta solo lee; precision si escribe o paga. |
| Retrieval (RAG) | Precision | El contexto contaminado empeora la respuesta más que el contexto corto. |
| Guardrails | Recall | Un bloqueo de más molesta; uno de menos es un incidente. |
| Criterio de parada | Tope duro de pasos | Los dos errores son caros: no se resuelve con una métrica sola. |

Y siempre la misma pregunta antes de elegir: en este punto de decisión, ¿cuál de los dos errores le sale más caro al negocio?

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Es la tabla para tener a mano cuando alguien pregunte cómo se mide esto.

La última línea es la que hay que retener si se olvida la tabla. La prioridad no sale del módulo: sale del costo del error en ese negocio, y por eso la misma tabla puede quedar distinta en dos empresas.

---

## 2. Cómo se usa sin ser data scientist

<!-- reveal: together -->

### Content

Es la misma planilla del eval de la Clase 4, con una columna más: en qué paso se tomó la decisión.

- **1 · Elegir un solo punto de decisión** No medir «el agente». Empezar por routing o retrieval, que son los que más rinden.
- **2 · Juntar 20 casos y etiquetar a mano qué correspondía** Sí actuar o no actuar. Es la parte aburrida, y la única que produce una métrica de verdad.
- **3 · Contar las cuatro casillas** Precision y recall salen de dos divisiones. No hace falta nada más que una planilla.
- **4 · Decidir qué error se va a tolerar, y recién ahí tocar algo** Cambiar el prompt o el umbral sin haber elegido qué error importa es mover perillas a ciegas.

Veinte casos etiquetados a mano valen más que cualquier tablero del que no se sepa de dónde sale.

### Sources

- `corpus/lectura-matriz-confusion.pptx.md`

### Speaker notes

Si alguien hace una sola cosa de esta lectura, que sea esta lámina.

Los 20 casos son el doble que los 10 de la Clase 4. La diferencia es deliberada: una decisión binaria reparte los casos entre cuatro casillas, así que con 10 quedan dos o tres por casilla y cualquier conteo se vuelve ruido.

El paso 2 es el que nadie quiere hacer y el único que no se puede saltear. Etiquetar a mano qué correspondía es lo que produce la columna contra la que se compara; sin eso, los logs del agente dicen qué hizo pero no qué debía hacer.

---

# Open questions

- El deck original no cita ninguna fuente. La afirmación «el contexto sucio es uno de los motores conocidos de la alucinación» es la que más se beneficiaría de una referencia; por la regla del repo de verificar cifras contra la fuente primaria, conviene ingestar una antes de publicar.
- Estructura — el original son 14 láminas planas sin divisoras. Este draft las agrupa en tres secciones, así que el render agrega tres láminas divisoras más la de Conclusions. Para material de lectura eso ayuda a navegar, pero sube el conteo de 14 a 18. Confirmar si se acepta.
- «Entiende el pedido» queda sin módulo propio en el mapeo de 2.1, con la explicación en Speaker notes. Si se quiere que el lector lo vea sin abrir las notas, hay que subirlo a lámina.

# Cut material

- La lámina 6 del original anunciaba «una slide para cada uno a continuación». El anuncio se cortó: la presentación no se narra a sí misma, y el orden ya se ve al pasar.
- El deck original repetía la matriz 2×2 completa en la lámina de ejemplos (slide 5). Acá esa lámina quedó como lista de cuatro casillas con su ejemplo, sin redibujar el cuadro que la lámina anterior ya muestra.
- Nota de Speaker notes de 2.2 que afirmaba «los datos ya están en los logs de invocación». Cortada: el corpus no la sostiene y además es falsa para buena parte de los stacks, que loguean la invocación pero no la etiqueta de qué correspondía, que es exactamente lo que el paso 2 del cierre manda producir a mano.
- Nota de Speaker notes de 2.4 que afirmaba que un usuario que esquiva el guardrail «es peor que un guardrail que no existe, porque el tablero sigue mostrando verde». Cortada por no estar en el corpus; el efecto de segundo orden quedó dicho sin la comparación.
