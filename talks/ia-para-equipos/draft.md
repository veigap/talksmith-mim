---
presentation: "Agentes Inteligentes - Master in Management (MiM), IAE Business School, Universidad Austral"
class: "Equipos aumentados: colegas humanos, colegas artificiales"
research: research/corpus/
description: Slides are grouped into Sections. Each Section contains one or more Slides.
presenter: "Paulo Veiga, Claudio Righetti y Marco Sanchez Sorondo"
audience: "Profesionales y estudiantes de negocios con fundamentos de programación - Master in Management (MiM). Ya construyeron a Faro en las clases anteriores: dominan Skills, Conectores, Schedule, Cowork y Plugins a nivel individual."
duration: "3.5 h (contenido + misión y debrief)"
date: "Viernes 28 de agosto de 2026"
---

# Thesis

**Claim:** Todo lo que los alumnos construyeron con IA hasta hoy es un asistente personal: potencia que vive en una cuenta, una carpeta y una herramienta. La clase lo convierte en otra cosa: un colega artificial del equipo. Muestra, escenario por escenario, lo que se rompe cuando el trabajo se comparte, y presenta la salida: un repositorio de conocimiento, archivos y funcionalidades que no depende del dispositivo, de la persona ni de la IA, donde colegas humanos y artificiales trabajan sobre lo mismo. OpuLens lo implementa, y la misión lo pone a prueba con Faro dejando de ser tu asistente para volverse un colega de Atlas.

**Why it matters:** El salto que les falta es el que las organizaciones pagan caro cuando no lo dan: la persona que armó todo se va, y el conocimiento se va con ella. Salen de la clase sabiendo montar un espacio común donde el trabajo del equipo sobrevive a las personas, a las conversaciones, a los dispositivos y al proveedor de IA.

**Presenter feedback:**

---

# Agenda

**Narrative arc:** El repaso reconstruye la escalera de las clases anteriores (el chat solo → conectores → memoria → habilidades → tareas programadas → Cowork, más los plugins como paquete) con un ejemplo rápido por pieza, y aterriza en el estado de Faro: todo eso es uso personal (1). Después la clase rompe esa comodidad con escenarios concretos: editar un archivo con un colega es un bucle de WhatsApp y versiones renombradas, revertir no se puede, la tablet no llega a la carpeta de Cowork, la memoria y las habilidades no se comparten, cambiar de IA cuesta todo lo construido, y el caso límite: la persona que tiene todo se va (2). De los escenarios se destilan las necesidades, se revisa con la doc en la mano qué dan los Projects de Claude y ChatGPT, y la tabla grande muestra que ninguna herramienta cubre todo sin fricción (3). La salida es un repositorio de conocimiento, archivos y funcionalidades independiente del dispositivo, la persona y la IA: qué entra (conocimiento estático y dinámico, procedimientos escritos) y con qué gramática se trabaja (colaboradores, versiones, firmas) (4). OpuLens lo implementa, con demo en vivo de dos IAs sobre un documento y el cierre que vuelve sobre cada escenario resuelto (5). Sobre esa base aparece la capa multi-agente: IAs que se dejan mensajes por el workspace, tareas programadas que lo vigilan, subagentes, y el nombre del conjunto, antesala de la clase de orquestación (6). El cierre abre la misión: Faro deja de ser de una persona y pasa a ser de Atlas (7).

**Sections (in delivery order):**

- 1. Recap: el uso personal
- 2. ¿Qué pasa si queremos extender estos conceptos a nivel organización?
- 3. Lo que hace falta
- 4. La solución superadora
- 5. OpuLens
- 6. Sumando múltiples agentes a nuestro equipo
- 7. La misión: Faro Enterprise

**Presenter feedback:**

- [closed] 2026-08-27 — ""Los "qué pasa si..."" cambialo por "Qué pasa si queremos extender estos conceptos a nivel organizacion?""
  Resolution: Sección 2 renombrada en la agenda y en su encabezado (con signos de apertura y tilde).
- [closed] 2026-08-27 — ""La misión: Faro es de Atlas" cambialo por "La misión: Faro Enterprise""
  Resolution: Sección 7 renombrada en la agenda y en su encabezado. Ojo: el enunciado (missions/Enterprise/mission.md) sigue titulado "Faro es de Atlas"; decidir si también se renombra.
---

# 1. Recap: el uso personal

**Goal of this section:** Reconstruir en quince minutos las piezas de las clases anteriores con un ejemplo rápido por cada una, repasar plugins, y dejar marcado que todo eso es potencia personal.

**Presenter feedback:**

---

## 1. Objetivos de la jornada
<!-- posición: antes del separador de sección, sin pill -->

### Content

- **Convertir tu asistente personal en un colega artificial del equipo.**
- **Montar un repositorio común** - conocimiento, archivos y habilidades fuera de tu IA y de tu dispositivo.
- **Coordinar equipos que trabajan con IA** - colaboradores, versiones, firmas.
- **Armar tu primer sistema multi-agente** - Faro Enterprise, en la misión de hoy.

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

El encuadre en cuatro líneas, una por tramo del arco: la narrativa (colega artificial), la infraestructura (el repositorio), la práctica (la gramática) y el destino (el sistema multi-agente de la misión). Un minuto y pasar: los objetivos se cobran solos a medida que la clase avanza.

### Presenter feedback

---

## 2. Quiz: el chat solo
<!-- template: quiz -->

### Content

**¿De dónde saca las respuestas el chat, sin conectores?**

- A. De internet, en tiempo real.
- B. De su memoria de entrenamiento.
- C. De tus archivos.

**Respuesta: B.** Responde de su memoria de entrenamiento; no ve documentos reales ni actualizados.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Ronda de repaso, un quiz por escalón (memoria queda afuera a propósito: se repasa en la tabla). Mano alzada u opción a los gritos, revelar y seguir: 45-60 segundos por quiz. Este calibra el peldaño cero.

### Presenter feedback

---

## 3. Quiz: conectores
<!-- template: quiz -->

### Content

**¿Qué le agrega un conector al chat?**

- A. Acceso a herramientas y datos reales: lee y actúa sobre mail, noticias, aplicaciones.
- B. Respuestas más rápidas.
- C. Mejor redacción.

**Respuesta: A.** El chat pasa de contestar de memoria a operar sobre tu mundo real.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Segundo escalón. Si alguien duda, el ejemplo de su propia misión: "resumime los mails de ayer" solo funciona con el conector de Gmail autorizado.

### Presenter feedback

---

## 4. Quiz: habilidades
<!-- template: quiz -->

### Content

**¿Qué es una habilidad (skill)?**

- A. Un modelo más inteligente.
- B. Un atajo del teclado.
- C. Un flujo de trabajo entero, escrito una vez e invocado con un solo comando.

**Respuesta: C.** Guías de trabajo invocables que reutilizan trabajo repetitivo.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Tercer escalón. Recordar el ejemplo del reporte semanal: /reporte-semanal encadena conectores, archivo y envío en un comando.

### Presenter feedback

---

## 5. Quiz: tareas programadas
<!-- template: quiz -->

### Content

**¿Qué cambia cuando programás una tarea?**

- A. La IA responde más rápido.
- B. La IA deja de ser reactiva: se dispara sola, con la cadencia que definiste.
- C. Hace falta saber programar.

**Respuesta: B.** Es el paso de la IA reactiva a la proactiva; el primer grado de autonomía.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Cuarto escalón. El ejemplo vivido: el pulso de Faro llegando solo cada lunes a las 8.

### Presenter feedback

---

## 6. Quiz: Cowork
<!-- template: quiz -->

### Content

**¿Qué puede hacer Cowork que el chat no?**

- A. Escribir respuestas más largas.
- B. Buscar en internet.
- C. Trabajar sobre las carpetas y archivos reales de tu computadora: leer, editar, crear.

**Respuesta: C.** Paramos a la IA en una carpeta y trabaja sobre archivos de verdad.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Quinto escalón, y cierre de la ronda: con las cinco respuestas en la mano, la lámina siguiente las ordena en una sola imagen. Transición: "todo esto que acaban de responder, dibujado".

### Presenter feedback

---

## 7. La escalera de las clases anteriores

### Content

```ascii
 CHAT SOLO      responde de su memoria de entrenamiento,
                no de documentos reales actualizados
    |
 + CONECTORES   lee y actúa con herramientas reales:
                noticias, mail, calendario, aplicaciones
    |
 + MEMORIA      retiene preferencias y contexto entre chats
    |
 + HABILIDADES  guías de trabajo invocables;
                reutilizan trabajo repetitivo
    |
 + TAREAS       la IA deja de ser reactiva y pasa
   PROGRAMADAS  a ser proactiva (+ autonomía)
    |
 + COWORK       baja a tus carpetas y trabaja con
                archivos reales de tu computadora
```
<!-- ascii-note:
intent: reconstruir la escalera del curso: cada clase agregó una capa sobre el chat pelado
emphasize: el orden ascendente; cada peldaño suma al anterior
labels: chat solo, conectores, memoria, habilidades, tareas programadas, Cowork
-->

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Recorrer la escalera de abajo hacia arriba en dos minutos, sin re-enseñar: cada peldaño tuvo su clase. El chat pelado responde de memoria de entrenamiento y no ve el mundo del usuario; cada capa le agregó algo: acceso a sistemas, retención, procedimientos, autonomía, archivos reales. Rematar con la observación que abre la clase: toda la escalera está construida para una persona. La palabra "personal" queda en el aire a propósito.

### Presenter feedback

- [closed] 2026-08-27 — ""responde de memoria; no ve tu mundo" cambialo por "La IA responde de su memoria de entrenamiento, no basado en los documentos reales actualizados""
  Resolution: Rótulo del peldaño CHAT SOLO reescrito en el diagrama (en dos líneas por ancho).
- [closed] 2026-08-27 — ""lee y actúa: noticias, mail, calendario" cambialo por "lee y actúa utilizando herramientas reales: noticias, mail, calendario y aplicaciones en general""
  Resolution: Rótulo de CONECTORES reescrito con las herramientas reales y "aplicaciones".
- [closed] 2026-08-27 — ""guias de trabajo invocables, permiten reutilizar trabajo pasado repetitivo""
  Resolution: Rótulo de HABILIDADES reemplazado por esa definición.
- [closed] 2026-08-27 — ""trabaja solo, con cadencia fija" cambialo por "La IA deja de ser reactiva y pasa a ser proactiva (+ autonomía)""
  Resolution: Rótulo de TAREAS PROGRAMADAS reescrito.
- [closed] 2026-08-27 — ""baja a tus carpetas y archivos reales" cambialo por "baja a tus carpetas y trabaja con archivos reales de tu computadora""
  Resolution: Rótulo de COWORK reescrito.
  

---

## 8. Cada pieza, su escenario

### Content

| Pieza | Cuándo sirve | Cómo se usa |
|---|---|---|
| Conectores | "Resumime los mails de ayer" | Se pide en el chat; la IA llama a la app conectada |
| Memoria | "Acordate: los informes van en dólares" | Se le pide que recuerde, en lenguaje natural |
| Habilidades | `/reporte-semanal`: arma el reporte con los conectores financieros, lo escribe en un archivo y lo envía por Gmail a colegas | Flujos de trabajo enteros, invocados con un solo comando |
| Tareas programadas | "Todos los lunes a las 8, el pulso en mi inbox" | Se describe una secuencia de pasos (invocando una skill, o con un prompt que reutiliza skills o no); después se ejecuta sola |
| Cowork | "Ordename esta carpeta y armá el PDF" | Paramos a Claude/ChatGPT en una carpeta para que analice, edite y cree archivos |

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

La tabla es memoria muscular: un escenario de una línea por pieza, con la mecánica de uso al lado. Recorrerla rápido y preguntar a la sala cuál usaron desde la clase pasada; dos o tres respuestas al vuelo alcanzan. Los ejemplos son deliberadamente los de sus propias misiones, así el repaso también repasa a Faro. Buenas prácticas para mencionar al pasar, sin cargarlas en la lámina: la memoria se verifica en un chat nuevo, y las tareas programadas se prueban con Run now.

### Presenter feedback

- [closed] 2026-08-27 — ""Se agregan de la biblioteca y se autorizan una vez" no es una explicacion de como se usa, es una explicacion burda de como se configuran y como se manejan sus permisos"
  Resolution: Celda de uso de Conectores reescrita como uso real: "Se pide en el chat; la IA llama a la app conectada".
- [closed] 2026-08-27 — "la memoria se puede pedir en cualquier idioma, no solo el castellano. se verifica en un chat nuevo es solo una buena practica que no hace al uso esencial"
  Resolution: Celda de Memoria reescrita a "Se le pide que recuerde, en lenguaje natural"; la verificación en chat nuevo bajó a las notas como buena práctica.
- [closed] 2026-08-27 — ""Armá el reporte con nuestro formato" cambialo por "/reporte-semanal -> Arma el reporte utilizando los conectores financieros, luego escribilos en un archivo y envialo por Gmail a colegas""
  Resolution: El ejemplo de Habilidades ahora es el comando `/reporte-semanal` con su flujo completo (conectores financieros, archivo, Gmail).
- [closed] 2026-08-27 — ""Instrucciones escritas una vez, se invocan por nombre" cambialo por "Flujos de trabajo enteros, invocados con un solo comando""
  Resolution: Celda de uso de Habilidades reescrita.
- [closed] 2026-08-27 — ""Se describe el trabajo y la cadencia; se prueba con Run now" cambialo por "Se describe una secuencia de pasos -puede ser invocando un skill o a traves de un prompt que reutiliza skills (o no)-, luego se ejecuta solo.""
  Resolution: Celda de Tareas programadas reescrita; el Run now bajó a las notas como buena práctica.
- [closed] 2026-08-27 — ""La app de escritorio, sobre una carpeta concedida" cambialo por "Paramos a Claude/ChatGPT en una carpeta para que analice, edite y cree archivos""
  Resolution: Celda de Cowork reescrita.
---

## 9. ¿Cuál usaste esta semana?
<!-- template: statement -->

### Content

**¿Cuál de las cinco usaste esta semana?**

Mano alzada: conectores · memoria · habilidades · tareas programadas · Cowork.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Lámina de interacción, dos minutos. Mano alzada pieza por pieza y contar rápido: da la temperatura real de adopción de la cohorte y revela a los usuarios intensivos (dato útil para el armado de grupos de la misión). Si alguna pieza junta cero manos, anotarla: su repaso en la sección 6 merece un minuto más.

### Presenter feedback

---

## 10. Quiz: plugins
<!-- template: quiz -->

### Content

**¿Qué empaqueta un plugin?**

- A. Solo skills.
- B. Chats guardados.
- C. Skills y conectores que, juntos, replican una forma de trabajar.

**Respuesta: C.** Y la lámina siguiente la desarma con un ejemplo completo.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Quiz puente: la respuesta correcta es literalmente la definición con la que abre la lámina siguiente, así el repaso de plugins arranca con la sala ya alineada.

### Presenter feedback

---

## 11. Plugins: el paquete

### Content

**Un plugin es un conjunto de conectores y skills que, en su conjunto, permiten replicar una forma de trabajar con varios procesos.**

- **Los conectores de un equipo de ventas** - Apollo (obtener y enriquecer contactos), Canva (diseñar emails profesionales), Gmail (enviarlos), Claude in Chrome (navegar la web).
- **Las skills sobre esos conectores**:
  - `/outreach-diario` - explorar un nicho → empresas clave con Apollo → 100 contactos con sus perfiles → un email de venta personalizado para cada uno → formato con la guía de marca en Canva → envío masivo por Gmail.
  - `/trends-semanales` - el feed de LinkedIn de la semana → los tópicos más discutidos → borradores de posteos que conectan cada tópico con nuestra oferta.
  - `/engagement-linkedin` - el feed de la semana → posteos relevantes → reaccionar y responder con conocimiento propio.
- **El paquete**: todos esos conectores y skills, en un Plugin: la forma sistemática de trabajar evoluciona en un solo lugar y se comparte con colegas (o se provee como servicio a clientes).

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Repaso, no clase nueva: los plugins tuvieron su bloque completo hace unas clases (componentes, evaluación, gobernanza). Lo que se refresca hoy es la lectura que va a importar, con el ejemplo de ventas desplegado: cuatro conectores, tres skills que los orquestan, y el paquete que junta todo. Recorrer `/outreach-diario` completo en voz alta, paso a paso, porque muestra lo que una skill puede encadenar. El remate es la segunda mitad de la definición: empaquetado, ese sistema de trabajo evoluciona en un lugar y se comparte, e incluso se puede vender como servicio. Guardarse para más adelante, sin decirlo todavía, el límite: los plugins son una pieza de Claude y no cruzan a otra IA; la clase lo cobra en la sección multi-agente y en la misión.

### Presenter feedback

- [closed] 2026-08-27 — "Poner conectores de ventas de ejemplo (Apollo, Canva, Gmail, Claude in Chrome) + skills /outreach-diario, /trend-semanales y /engagement-linkedin + el empaquetado en Plugin para evolucionar y compartir esa forma de trabajar (o proveerla como servicio a clientes)"
  Resolution: Lámina reescrita con el ejemplo de ventas completo: los cuatro conectores, las tres skills con sus pipelines paso a paso y el remate del paquete compartible o vendible como servicio. Notas actualizadas: recorrer /outreach-diario en voz alta.

---

## 12. Faro hasta hoy

### Content

- **El email del lunes llega solo**: conectores (Massive, Gmail) y una tarea programada lo arman cada semana.
- **El tablero en PDF acompaña al email**: Cowork trabaja sobre la carpeta real del equipo y genera el formato final.
- **Todo el flujo está empaquetado**: las Skills `buscar-accion`, `reporte-semanal` y `publicar-tablero` corren sin que nadie las explique de nuevo.

**Faro es el primer colega artificial que contrataron. Todavía trabaja para una sola persona.**

### Sources

- corpus/mission-faro-es-de-atlas.md.md
- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

La escalera encarnada: Faro usa todos los peldaños. Recorrer el estado con nombres propios (el email, el tablero, las tres Skills) para que la sala reconozca su propio trabajo. Presentar a Faro con la lectura nueva: es el primer colega artificial que contrataron, aunque todavía trabaja para una sola persona. Y cerrar la sección con la pregunta que dispara la siguiente: ¿qué pasa cuando el equipo son varios, humanos y artificiales?

### Presenter feedback

---

# 2. ¿Qué pasa si queremos extender estos conceptos a nivel organización?

**Goal of this section:** Romper la comodidad del uso personal con escenarios concretos que todos reconocen, terminando en el caso límite: la persona que tiene todo se va.

**Presenter feedback:**

---

## 1. Escenario 1: quiero editar un archivo con un colega

### Content

```ascii
 YO                                  MI COLEGA
  |                                     |
  | --- WhatsApp / Drive -------------> |
  |                            lo copia a su carpeta
  |                            de Cowork y lo edita
  | <-- "informe_v2_REVISADO.docx" ---- |
  |                                     |
 lo copio a MI carpeta,                 |
 lo edito...                            |
  | --- "informe_v3_FINAL.docx" ------> |
  |            ... y así por cada cambio, para siempre
```
<!-- ascii-note:
intent: mostrar el bucle infinito de pasarse un archivo por fuera para trabajarlo entre dos personas con Cowork
emphasize: el ida y vuelta sin fin; los nombres de archivo que se degradan
labels: yo, mi colega, WhatsApp/Drive, los nombres de versión
-->

- Cada modificación exige el ciclo completo: pasar, copiar, editar, renombrar, devolver.
- **Sin trazabilidad**: nadie sabe del todo bien qué cambió entre versiones, ni cuál es la vigente.

### Sources

- corpus/niveles-adopcion-claude-teams.md.md
- corpus/escenarios.md.md

### Speaker notes

El primer escenario es el más cotidiano: dos personas, un archivo, dos Cowork. El único canal es pasarse el archivo por fuera, y cada pasada degrada el nombre: v2, v2_revisado, v3_FINAL. Pedir a la sala que estime cuántas versiones de un mismo informe tienen hoy en Descargas. Los números del costo son estimaciones ilustrativas para armar en vivo con la sala: desglosar una vuelta (transmitir, descargar, abrir, cargar al chat, comparar a ojo, deshacer a mano, almacenar otra copia) y después componer: ciclos por semana, semanas por año, años sin una solución superadora. La cuenta da miedo a propósito. El punto de fondo: el ciclo se repite por cada modificación, para siempre, y nadie puede reconstruir qué pasó entre una versión y otra.

### Presenter feedback
- [closed] 2026-08-27 — "agregar un estimado de tiempo perdido en tareas de transmision/descarga/apertura/carga al chat, esfuerzo cognitivo de comparar versiones, reversion, costo de almacenamiento; y el estimado *compuesto* de años sin solución superadora"
  Resolution: Dos ítems nuevos: "el costo de cada vuelta" (el desglose completo, 10-15 min por ciclo) y "el costo compuesto" (una hora semanal por persona, más de una semana laboral al año por archivo). Notas: los números son ilustrativos y se arman en vivo con la sala, componiendo ciclos × semanas × años.
---

## 2. Confesionario de versiones

### Content

- **¿Cuántas copias con "FINAL" en el nombre** tenés hoy en Descargas?
- **¿Cuál fue tu peor pérdida de trabajo** por pisar, borrar o no encontrar una versión?

### Sources

- corpus/escenarios.md.md

### Speaker notes

Lámina de interacción, tres a cinco minutos. La primera pregunta es a mano alzada con subasta ("¿quién tiene más de cinco? ¿más de diez?"); la segunda pide dos o tres historias en voz alta. Las anécdotas que salgan acá son oro: anotarlas mentalmente y recuperarlas en el cierre de OpuLens ("Los qué pasa si, resueltos") con nombre propio. El objetivo es que el problema deje de ser de Atlas y pase a ser de ellos.

### Presenter feedback

---

## 3. Escenario 2: quiero revertir, o seguir desde otro dispositivo

### Content

- **Revertir**: el número estaba bien ayer y hoy está mal. ¿Cuál de las siete copias tenía la versión buena? ¿Quién lo cambió?
- **Otro dispositivo**: Cowork trabaja sobre la carpeta de **una** computadora. La tablet no la ve, el teléfono tampoco.
- **La idea en el colectivo**: se te ocurre algo sin la computadora encima, y no hay forma de trabajarlo sobre los archivos reales.

### Sources

- corpus/niveles-adopcion-claude-teams.md.md
- corpus/opulens-get-started.md.md

### Speaker notes

Dos fallas hermanas del mismo diseño: los archivos viven en un disco. La reversión sin historial es arqueología de copias renombradas. Y la movilidad no existe: el trabajo quedó atado a la máquina donde está la carpeta concedida. El ejemplo del colectivo es real para este público: la idea aparece camino a una reunión, y lo único que se puede hacer es mandarse un audio a uno mismo.

### Presenter feedback

---

## 4. Escenario 3: quiero compartir la memoria, el conocimiento o una habilidad

### Content

- **La memoria** que tu IA construyó de vos: preferencias, contexto, decisiones. Vive en **tu cuenta**; no se exporta a la de tu colega.
- **El conocimiento** de tus Projects e instrucciones: para pasarlo hay que copiarlo a mano, pieza por pieza.
- **Una habilidad** que te costó pulir: se comparte mandando el archivo... y volvemos al bucle del escenario 1.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

El escenario sube un nivel: ya no es un archivo, es el andamiaje que hace útil a la IA. La memoria es personal por diseño; las instrucciones de un Project no se comparten fuera de planes de equipo; una Skill se pasa como archivo suelto, con las mismas versiones renombradas de siempre. Todo lo que la escalera construyó está soldado a una cuenta. Conectar con la cuenta compartida de las misiones: la sufrieron justamente porque era la única forma de "compartir" todo esto.

### Presenter feedback

---

## 5. Escenario 4: me quiero cambiar a ChatGPT o Perplexity
<!-- template: icon-list -->

### Content

**Todo lo que construiste vive en Claude. ¿Cuánto cuesta mudarse?**

- Los Projects y sus instrucciones: **a mano**.
- La memoria acumulada: **no se exporta**.
- Las habilidades: **reescribirlas** en el formato del nuevo proveedor.
- Las tareas programadas: **recrearlas** una por una.

### Sources

- corpus/opulens-get-started.md.md
- corpus/chatgpt-projects-docs.web.md

### Speaker notes

El escenario que nadie planifica y todos viven: aparece una IA mejor, o la empresa estandariza otra, o el proveedor cambia precios. Todo lo construido es un silo: cada pieza de la escalera está en el formato de un proveedor, y la mudanza es artesanal. La pregunta incómoda para la sala: si mañana tuvieran que dejar Claude, ¿cuántas horas de trabajo pierden? Ese costo tiene nombre en la industria (lock-in) y la única defensa es que el conocimiento viva fuera del proveedor.

### Presenter feedback

---

## 6. Escenario 5: todo depende de una persona

### Content

- El Project vive en **una cuenta**. La carpeta, en **un disco**. Las decisiones, en **una cabeza** y en chats que nadie más puede leer.
- Si esa persona se va de vacaciones, el equipo queda ciego. Si renuncia, pasa lo del pasante de Atlas: **hay que reconstruir todo**.

<!-- generate-image: right | la silla vacía: un engranaje central que falta y detiene al resto -->

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

El escenario más grave, y el único protagonizado por un colega humano: el que concentra todo. La escena ya la vivieron: en la misión de la clase 1 el pasante se fue, dejó una carpeta de archivos sueltos y hubo que reconstruir el conocimiento desde cero. Ahora el que concentra todo es el alumno que construyó a Faro. El jefe de Atlas lo dice en la misión de hoy: "si te vas de vacaciones, Atlas se queda ciega". Dejarlo picando: este es el escenario que la misión resuelve. La sección siguiente convierte los cinco escenarios en una lista de necesidades.

### Presenter feedback

---

## 7. ¿De qué depende tu equipo?
<!-- template: statement -->

### Content

**Nombrá un proceso de tu trabajo que hoy depende de una sola persona.**

Anotalo. Lo retomamos al cierre de la clase.

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Lámina de interacción, tres minutos, cerrando la sección de escenarios. Cada uno nombra (o anota para sí) su proceso-de-una-sola-persona: el reporte que solo arma alguien, la planilla que solo entiende alguien, el proveedor que solo conoce alguien. Dos o tres en voz alta alcanzan. El anclaje es doble: convierte el Escenario 5 en propio, y deja sembrada la "prueba de fuego" de las conclusiones, que vuelve exactamente sobre esta pregunta.

### Presenter feedback

---

# 3. Lo que hace falta

**Goal of this section:** Destilar los escenarios en necesidades concretas, revisar con la doc en la mano qué dan los Projects de los proveedores, y mostrar en una tabla que ninguna herramienta cubre todo sin fricción.

**Presenter feedback:**

---

## 1. Las necesidades, destiladas

### Content

- **Versiones y reversión** - un archivo, muchas versiones, volver atrás. (Escenarios 1 y 2.)
- **Autoría por acción** - saber quién hizo cada cambio. (Escenario 1.)
- **Convergencia en un documento** - varios editando lo mismo, sin copias renombradas. (Escenarios 1 y 3.)
- **Cualquier dispositivo** - el mismo estado desde la computadora, la web o el teléfono. (Escenario 2.)
- **Cross-AI** - que el conocimiento no dependa del proveedor. (Escenarios 3 y 4.)

**El objetivo: que los archivos de conocimiento, de trabajo y de skills vivan en un sistema centralizado, accesible desde cualquier dispositivo o IA, donde cada usuario decide qué comparte con sus colegas... y las organizaciones tienen su repositorio compartido.**

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

Traducción directa: cada "qué pasa si" deja una necesidad con nombre. La frase del objetivo junta las necesidades en un solo enunciado y agrega la pieza que las columnas no muestran: compartir es una decisión del usuario, selectiva; primero el sistema es tuyo, después elegís qué es del equipo. Aclarar la más fácil: cualquier herramienta en la nube resuelve el dispositivo; esa columna no discrimina. Las difíciles son las otras cuatro, y la que casi nadie mira al elegir herramienta es la última: que lo construido sobreviva a un cambio de IA. Con la lista armada, la pregunta obvia: ¿las herramientas que ya existen no resuelven esto?

### Presenter feedback
- [closed] 2026-08-27 — "agregar una frase que plantee un objetivo: sistema centralizado accesible desde cualquier dispositivo o IA, compartir selectivo decidido por el usuario, y repositorio compartido para las organizaciones"
  Resolution: Frase-objetivo agregada en negrita al pie de la lámina, con la explicación del compartir selectivo en las notas.
---

## 2. Projects: la solución a medias (y cerrada a propósito) que nos dan los proveedores de IA

### Content

| | Claude Projects | ChatGPT Projects |
|---|---|---|
| Conocimiento común | Archivos + instrucciones del proyecto | Archivos + instrucciones del proyecto |
| Escala | RAG en planes pagos (hasta 10x) | Hasta 40 archivos según plan |
| Compartir | Solo en Team/Enterprise: permisos ver / editar | Todos los planes: acceso chat / editar |
| Disponible | Todos los planes (free: 5 proyectos) | Todos los planes |

### Sources

- corpus/claude-projects-docs.web.md
- corpus/chatgpt-projects-docs.web.md

### Speaker notes

Estado 2026 con la documentación oficial en la mano, porque la crítica que viene necesita esta honestidad primero: los dos proveedores resolvieron el conocimiento común y lo mejoraron mucho este año. Claude sumó RAG a los proyectos pagos y permisos de edición en Team y Enterprise; ChatGPT abrió el compartir proyectos a todos los planes con dos niveles de acceso. Para documentos de referencia que cambian poco, cualquiera de los dos alcanza. El problema es el trabajo vivo: los archivos de un Project se suben y se borran enteros, sin historial por documento; los chats compartidos de ChatGPT se ramifican en vez de converger; y ambos son silos de su proveedor. Esa es la fila que les toca en la tabla siguiente.

### Presenter feedback

---

## 3. La tabla de herramientas

### Content

**Ninguna herramienta cubre las necesidades sin fricción. Y hay una razón de fondo: a cada proveedor de IA le conviene que nada de esto se pueda compartir fuera de su plataforma, porque compartirlo facilita la fuga de usuarios.**

| | Versiones y reversión | Autoría por acción | Permisos y accesos | Convergencia en un documento | Cross-AI | Fricción de entrada |
|---|---|---|---|---|---|---|
| Claude Projects | No | No | Sí | A medias | No | Baja |
| ChatGPT Projects | No | No | Sí | A medias | No | Baja |
| GitHub | Sí | Sí | Sí | Sí | Sí | Alta: configurarlo y aprenderlo, más aún sin perfil técnico |
| Notion | A medias | No | Sí | Solo archivos .md | Sí | Plan de equipo pago; funcionalidades muy limitadas |
| Box | Sí | Sí | Sí | A medias | No pensado para IAs | Alta: caro y lento; nicho legal |
| Drive | A medias (según el archivo) | A medias | Sí | No | Sí | Muy lento e inestable para equipos |
| **OpuLens** | **Sí** | **Sí (firma)** | **En camino** | **Sí** | **Sí** | **Un conector, sin costo** |

### Sources

- corpus/claude-projects-docs.web.md
- corpus/chatgpt-projects-docs.web.md
- corpus/niveles-adopcion-claude-teams.md.md
- corpus/opulens-get-started.md.md

### Speaker notes

La lámina para fotografiar. Las columnas son las necesidades de la lámina 3.1 más dos operativas: permisos y accesos (quién ve y quién edita, lo único que toda la industria resolvió bien) y la fricción de entrada. Las filas, sin caricatura. Los Projects colaboran pero sobre fuentes estáticas; la doc de ChatGPT lo dice textual, los chats compartidos se ramifican ("branched, not collaborated on synchronously"). GitHub cumple el estándar completo, lógico porque es el estándar de los equipos de software, pero su costo de configuración y de aprendizaje es alto y se vuelve una barrera seria para usuarios sin perfil técnico. Notion pide su plan de equipo pago, solo permite trabajar con archivos .md y sus funcionalidades son muy limitadas; las ediciones vía conector tampoco quedan firmadas por la persona. Box apunta al nicho legal, funciona como un Google Drive con más capacidades, y es caro y lento; no está pensado para comunicar IAs entre sí. Drive versiona a medias y según el tipo de archivo, su autoría es parcial, y además de inestable para equipos es muy lento. El encabezado trae la lectura de incentivos y vale la pena decirla explícita: la columna Cross-AI no está vacía por accidente; a cada proveedor le conviene que tu memoria, tus proyectos y tus skills queden adentro, porque un usuario con todo portable es un usuario que puede irse. Por eso la solución no va a venir de los proveedores de IA. En la fila de OpuLens, la autoría ya está resuelta con la firma por acción y los permisos por miembro están en camino en el producto; decirlo tal cual, sin inflar. La fila queda anunciada a propósito: las dos secciones que vienen construyen el concepto y lo desarman en detalle. No detenerse acá en qué es; alcanza con que la sala vea que la fila existe.

### Presenter feedback
- [closed] 2026-08-27 — "tambien agregar que cada proveedor de IA tiende a evitar que estas funcionalidades puedan ser compartidas para evitar la fuga de usuarios"
  Resolution: El encabezado de la lámina ahora trae la lectura de incentivos (a cada proveedor le conviene que nada se comparta fuera de su plataforma), y las notas la desarrollan: la columna Cross-AI no está vacía por accidente.
---

## 4. ¿Qué usa tu equipo hoy?
<!-- template: statement -->

### Content

**Mapeemos la sala contra la tabla.**

¿Quién trabaja con Drive? ¿Quién con Notion? ¿Quién sufrió GitHub?

### Sources

- corpus/niveles-adopcion-claude-teams.md.md

### Speaker notes

Lámina de interacción, tres minutos, con la tabla todavía fresca. Mano alzada por herramienta y una o dos experiencias en voz alta por fila: la fricción de GitHub contada por alguien que la vivió vale más que la celda. Si aparece una herramienta que la tabla no tiene, anotarla en el pizarrón: es feedback para la próxima edición de la clase. Cierre: ninguna mano se levantó para "algo que cumpla toda la fila"... y esa es la transición a la sección siguiente.

### Presenter feedback

---

# 4. La solución superadora

**Goal of this section:** Definir el repositorio de conocimiento independiente del dispositivo, la persona y la IA; qué entra en él y con qué gramática se trabaja.

**Presenter feedback:**

---

## 1. Un repositorio que no está encerrado en tu IA ni tu dispositivo

### Content

**Un repositorio de conocimiento, archivos y funcionalidades que no depende del dispositivo, de la persona ni de la herramienta de IA con la que se construyeron.**

```ascii
   PERSONA A          PERSONA B          PERSONA C
   + Claude           + ChatGPT          + otra IA
      |                  |                  |
 [repositorio       [repositorio      [repositorio
   personal]          personal]         personal]
      |                  |                  |
       \    comparte  |  selectivamente   /
        +----------------+----------------+
                         |
              REPOSITORIO DEL EQUIPO
           conocimiento, archivos y
          funcionalidades compartidos
```
<!-- ascii-note:
intent: cada persona tiene su repositorio propio y decide qué comparte; lo compartido converge en el repositorio del equipo
emphasize: los repositorios personales como capa intermedia; la flecha de compartir selectivo hacia el repositorio del equipo
labels: personas con IAs distintas, repositorio personal de cada una, compartir selectivo, repositorio del equipo
-->

- **Cada persona tiene su repositorio propio** (conocimiento, archivos, skills) y **decide qué comparte** con el equipo. Compartir es selectivo, no automático: una consideración de seguridad, no un detalle.
- **El punto de encuentro del equipo aumentado**: colegas humanos y colegas artificiales trabajan sobre el mismo conocimiento.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

La definición, plana, con sus tres independencias: del dispositivo (vive en la nube, se llega desde cualquier lado), de la persona (es del equipo; si alguien se va, queda), y de la IA (cada uno trabaja desde el proveedor que prefiera; la conversación es descartable, el documento persiste). El diagrama trae la capa que importa a seguridad: cada persona tiene primero su repositorio propio, y lo que llega al repositorio del equipo es lo que esa persona decidió compartir. Nada se comparte por defecto. El colaborador de 2026 es la persona con su asistente, y el repositorio del equipo es donde converge lo que cada dupla eligió poner en común. Chequear contra los escenarios: este diseño responde los cinco de una vez.

### Presenter feedback
- [closed] 2026-08-27 — "en el grafico, cada persona tambien tiene que tener su propio repositorio que puede elegir compartir selectivamente con el equipo (consideracion de seguridad importante)"
  Resolution: Diagrama redibujado con la capa de repositorios personales y la flecha de "comparte selectivamente" hacia el repositorio del equipo; ítem nuevo en la lámina y notas con "nada se comparte por defecto".
---

## 2. Qué entra al repositorio

### Content

- **Conocimiento** - lo que el equipo **sabe**. Estático (manuales, instrucciones, plantillas: cambia poco) o dinámico (reportes, análisis, decisiones: el trabajo vivo).
- **Archivos** - la evidencia: PDFs, planillas, originales que no se tocan.
- **Procedimientos** - lo que el equipo **hace**: habilidades, rutinas, controles. Y el puente que cambia todo: **un procedimiento escrito también es conocimiento**, un documento que se comparte, se versiona y se hereda.

### Sources

- corpus/opulens-get-started.md.md
- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Las distinciones que ordenan qué se guarda. La clase anterior ya separó datos de procedimientos con su criterio de ubicación; hoy se le suma el eje estático/dinámico dentro del conocimiento, y el movimiento clave: escribir un procedimiento lo convierte en documento, y un documento del repositorio viaja entre personas, entre dispositivos y entre IAs. Sembrar sin resolver: en la misión van a heredar una habilidad escrita por alguien que ya no está, y la van a correr en dos IAs distintas.

### Presenter feedback

---


## 3. La gramática: colaboradores, versiones, firmas

### Content

- **Colaboradores** - personas identificadas con permiso de escritura. Cada cambio tiene un autor con nombre; lo contrario de la cuenta compartida que sufrieron.
- **Versiones** - el historial de Google Docs elevado a todo el conocimiento del equipo: un solo archivo, muchas versiones, volver atrás es una operación normal. Se acabó `informe_FINAL_v3_AHORA-SI(2).docx`.
- **Firmas** - cada edición registra quién, cuándo y qué, con un resumen legible. El historial es el registro del equipo.

<!-- generate-image: right | capas de un mismo documento apiladas en el tiempo, cada capa con su marca de autor -->

### Sources

- corpus/opulens-get-started.md.md
- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

La gramática viene de los equipos de software, que resolvieron este problema hace décadas: miles de personas editando los mismos archivos sin pisarse y sin perder nada. La clase pasada la definición quedó sembrada al pasar: un repositorio es la carpeta versionada donde vive el código y su historia. El ancla para esta sala es el historial de Google Docs, que todos usaron alguna vez para rescatar un párrafo: versiones, autores, restaurar. Pedir manos levantadas: ¿quién tiene hoy un archivo con "FINAL" y un número en el nombre? Ese archivo es el síntoma. En la misión van a romper un documento a propósito y traerlo de vuelta.

### Presenter feedback

---

## 4. Git y GitHub: la solución de los programadores

### Content

- **Git** - un sistema para trackear cambios en conocimiento (archivos, bases de datos) y en funcionalidades (programas), pensado para equipos de trabajo.
- **GitHub** - una forma de correr Git en internet. Existen otras implementaciones, como GitLab, con la misma filosofía de trabajo.
- **El veredicto** - conceptualmente cumplen con todo lo necesario para la solución superadora... pero están pensados para perfiles muy técnicos y son difíciles de comprender.

### Sources

- corpus/niveles-adopcion-claude-teams.md.md
- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

La solución superadora ya existe hace décadas, y los programadores la usan todos los días. Git trackea cambios sobre archivos y programas con colaboradores, versiones y autoría por cambio: la gramática completa de la lámina anterior. GitHub lo pone en internet; GitLab hace lo mismo. El problema no es conceptual sino de adopción: la curva de aprendizaje está pensada para ingenieros, y para un equipo de negocio la fricción es la de la fila de GitHub en la tabla. Esta lámina prepara el pedido de la siguiente.

### Presenter feedback

---

## 5. Lo que necesitamos
<!-- template: statement -->

### Content

**Necesitamos una solución similar, pero más fácil de adoptar, configurar y entender: que nos permita trabajar de la misma manera, simplemente chateando con la IA.**

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

El pedido en una frase, antes de nombrar producto alguno: la metodología de los programadores, sin su curva de aprendizaje, operada en lenguaje natural a través de la IA que cada uno ya usa. La sección siguiente muestra una implementación con exactamente esa filosofía: la misma metodología de trabajo que usan los programadores cuando combinan GitHub con IAs, disponible para cualquiera que sepa chatear.

### Presenter feedback

---

# 5. OpuLens

**Goal of this section:** Presentar OpuLens como implementación del repositorio y verlo funcionar en vivo con dos IAs distintas sobre el mismo documento.

**Presenter feedback:**

---

## 1. Un workspace compartido para el equipo

### Content

- **Documentos versionados** - cada cambio es una versión nueva, con autor, momento y resumen. Nada se pierde en silencio.
- **Cross-AI** - el mismo workspace desde Claude, ChatGPT o cualquier IA que hable MCP. Es un conector, como los que ya usan.
- **Cross-device** - computadora, web o teléfono: el mismo estado vivo.
- **La firma** - toda acción exige el nombre real de quien la pide. El historial vale por sus firmas.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

Presentarlo sin vueltas: OpuLens implementa el repositorio de la sección anterior con la filosofía recién pedida: la misma metodología de trabajo que usan los programadores cuando combinan GitHub con IAs, operada chateando. Técnicamente es un conector MCP, la misma pieza que ya saben enchufar; al conectarlo, cualquier IA ve los documentos del equipo, su historia y sus reglas. Detenerse en la firma, el rasgo distintivo: la IA nunca firma como "Claude"; firma con el nombre de la persona que pidió el cambio. Ahí se resuelve lo que en las cuentas compartidas era imposible: saber quién hizo qué aunque todos usen asistentes.

### Presenter feedback

---

## 2. Cómo se trabaja adentro
<!-- template: icon-list -->

### Content

1. **Leer antes de editar** - la IA lee el documento y edita sobre la versión que leyó.
2. **Si alguien editó en el medio, hay conflicto, no pisada** - se relee y se reaplica el cambio. Nadie destruye el trabajo de otro sin enterarse.
3. **Cada edición deja un resumen** - "agregué la sección de riesgos", no "update". Los compañeros leen esos resúmenes en el historial.
4. **Todo se recupera** - historial completo por documento; los borrados también quedan registrados y son reversibles.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

La gramática de la sección anterior hecha rutina. El punto 2 es el que diferencia esto de una carpeta compartida: dos personas editando a la vez no se pisan; la segunda recibe un aviso y reaplica sobre lo nuevo. No hace falta que memoricen la mecánica: sus IAs la conocen y la aplican solas. Lo que sí tienen que exigir como usuarios: resúmenes de edición con contenido, porque son lo que el equipo lee para entender qué pasó en la semana.

### Presenter feedback

---

## 3. Sin fricción para empezar

### Content

- **Sin credenciales por persona** - se conecta el workspace del equipo y listo. Nadie carga contraseñas de nadie.
- **Sin costo para el equipo** - no hay plan pago por asiento que frene la adopción.
- **Hoy, acá**: cada grupo va a tener su workspace andando en minutos, con cada integrante desde su propia cuenta.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

El contraste operativo con la columna de fricción de la tabla: GitHub pide setup técnico, Notion pide el plan de equipo pago, Box es caro y lento. Acá la barrera de entrada es conectar un conector, cosa que hacen desde la clase 1. Esto importa más allá del aula: la adopción de herramientas de equipo muere en la fricción del primer día. Transición a la demo: vamos a verlo.

### Presenter feedback

---

## 4. Demo: dos IAs, un documento

### Content

**Demo en vivo.**

- El presentador edita un documento del workspace desde **Claude, en su computadora**, con firma.
- Abre **ChatGPT en su celular**: el cambio ya está ahí. Edita desde el teléfono.
- El historial muestra las dos ediciones con sus resúmenes. Remate: se revierte la última y el documento vuelve a su estado anterior.
- Una sola demo, dos pruebas: **cross-AI y cross-device**.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

Guion de la demo, un solo presentador (Marco), tres minutos por paso. Paso 1: en Claude, en la computadora proyectada, agrega una línea al documento de demo, firmada. Paso 2: saca el celular, abre ChatGPT y lee el documento sin refrescar nada; la línea está. Edita desde el teléfono y vuelve a la computadora: abrir el historial y mostrar las dos ediciones con sus resúmenes. Si se quiere prefigurar la misión, las dos ediciones pueden firmarse como personajes distintos (empleado A y empleado B). Paso 3: pedirle a cualquiera de las dos IAs que revierta la última edición; mostrar que la reversión también queda firmada. Ese tercer paso es el trailer del milestone del incidente. Tener el documento de demo preparado de antemano en el workspace de la cátedra, y el celular con ChatGPT ya conectado al conector.

### Presenter feedback
- [closed] 2026-08-27 — "la demo en vivo la hago yo como presentador usando claude en mi computadora y chatgpt en mi celular"
  Resolution: Demo reescrita para un solo presentador: Claude en la computadora proyectada, ChatGPT en el celular; suma la prueba cross-device a la cross-AI y el guion de notas quedó paso a paso con esa mecánica.
---

## 5. Los "qué pasa si", resueltos

### Content

| El escenario | Cómo queda |
|---|---|
| Editar un archivo con un colega | Un solo documento; cada uno edita desde su IA, sin pasarse nada |
| Revertir | Historial por documento; restaurar es una operación normal |
| Otro dispositivo | El workspace vive en la nube; computadora, web o teléfono |
| Compartir conocimiento o una habilidad | Es un documento del repositorio; se hereda leyéndolo |
| Cambiar de IA | El conocimiento queda; se conecta el proveedor nuevo y sigue |
| La persona que se va | El trabajo, las versiones y las firmas quedan en el equipo |

### Sources

- corpus/opulens-get-started.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

El cierre simétrico: la misma lista de la sección 2, ahora con respuesta. Recorrerla rápido, escenario por escenario, y dejar que la sala note que el último es la misión de hoy. Si sobra un minuto, la pregunta de transferencia: ¿qué proceso de tu trabajo real merece este tratamiento el lunes?

### Presenter feedback

---

# 6. Sumando múltiples agentes a nuestro equipo

**Goal of this section:** Sumar colegas artificiales al equipo: los repasos que hacen falta (.md, CLAUDE.md, subagentes), el mapa de arquitecturas, el medio por el que los agentes se comunican, y el sistema que van a armar.

**Presenter feedback:**

---

## 1. Quiz: el formato
<!-- template: quiz -->

### Content

**¿En qué formato conviene guardar el conocimiento y las instrucciones para la IA?**

- A. PDF.
- B. Markdown (.md).
- C. Word.

**Respuesta: B.** La lámina siguiente repasa por qué.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Apertura de la sección con quiz relámpago. Casi todos van a acertar; el valor está en el porqué, que viene en la lámina siguiente.

### Presenter feedback

---

## 2. Repaso: los archivos .md

### Content

**El formato del conocimiento y de las instrucciones para la IA: Markdown.**

- **Texto plano con estructura** - títulos, listas, tablas. Las IAs están optimizadas para interpretar esa estructura.
- **Liviano y universal** - pesa casi nada, se abre con cualquier editor, lo leen igual una persona y una máquina.
- **En el repositorio, los documentos son `.md`** - el trabajo iterativo pasa sobre ese formato; los formatos pesados (PDF, DOCX) se generan al final, como producto de salida.

### Sources

- corpus/opulens-get-started.md.md
- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Repaso al servicio de la sección: en la clase de Cowork quedó establecido que el conocimiento y las instrucciones se guardan en archivos Markdown, y en las misiones lo practicaron (el CLAUDE.md de Faro, los reportes en .md, el PDF recién al final). Acá se recuerda el porqué en una línea: es texto plano con estructura que la IA interpreta con precisión, liviano, y editable por humanos y máquinas por igual. La conexión con la sección: los documentos del repositorio son exactamente eso, así que todo lo que ya saben de .md aplica directo al workspace.

### Presenter feedback

---
## 3. Quiz: CLAUDE.md
<!-- template: quiz -->

### Content

**¿Qué pasaba cuando paraban a Cowork en una carpeta con un CLAUDE.md?**

- A. Lo ignoraba.
- B. Lo borraba y escribía uno nuevo.
- C. Lo leía como contexto del proyecto: arrancaba sabiendo qué es, cómo se trabaja y qué quedó pendiente.

**Respuesta: C.** Lo vivieron en la misión de Cowork.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Directo desde su propia misión: el CLAUDE.md de Faro evitaba arrancar de cero cada conversación. La lámina siguiente lo relee en clave de contratación.

### Presenter feedback

---

## 4. CLAUDE.md: agentes como carpetas

### Content

- **El recuerdo** - escribís un archivo llamado `CLAUDE.md` y parás a Cowork en esa carpeta.
- **El archivo es su cerebro** - qué es el proyecto, cómo se trabaja, decisiones y pendientes.
- **La carpeta es su espacio de trabajo y su memoria** - lo que el agente produce y aprende queda ahí.

**Dar de alta un colega artificial es escribirle su CLAUDE.md y darle una carpeta.**

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Repaso con lectura nueva. Lo practicaron en la misión de Cowork: el CLAUDE.md en la raíz de la carpeta de Faro guardaba el contexto del proyecto para que la conversación siguiente no arrancara de cero. Hoy se lee en clave de contratación: ese archivo más esa carpeta definen a un agente completo (su cerebro, su espacio, su memoria). La frase final es el alta laboral del colega artificial, y prepara la idea del medio: si un agente vive en una carpeta, dos agentes pueden encontrarse en una.

### Presenter feedback

---

## 5. Quiz: ¿qué es un subagente?
<!-- template: quiz -->

### Content

**¿Qué es un subagente?**

**Respuesta:** un agente aislado, con su propio contexto, al que tu IA le delega una subtarea.

### Sources

- corpus/readme-dia5-syllabus.md.md

### Speaker notes

Ronda rápida de cuatro preguntas sin opciones: se pregunta a la sala, se escuchan dos respuestas, se revela. Treinta a cuarenta y cinco segundos cada una.

### Presenter feedback

---

## 6. Quiz: ¿cómo lo creábamos?
<!-- template: quiz -->

### Content

**¿Cómo lo creábamos?**

**Respuesta:** pidiéndoselo a la IA ("delegá esto en un subagente")... o solo: la investigación profunda los dispara automáticamente.

### Sources

- corpus/readme-dia5-syllabus.md.md

### Speaker notes

Segunda de la ronda. Recordar que los vieron aparecer en vivo la sesión pasada.

### Presenter feedback

---

## 7. Quiz: ¿con quién se comunica?
<!-- template: quiz -->

### Content

**¿Con quién se comunica un subagente?**

**Respuesta:** solo con el agente principal que lo creó: recibe el encargo y le devuelve el resultado. Con sus hermanos, nada.

### Sources

- corpus/readme-dia5-syllabus.md.md

### Speaker notes

Tercera de la ronda, y la que más importa para la clase de hoy: los subagentes NO se hablan entre sí. Esa limitación es la que el workspace va a superar.

### Presenter feedback

---

## 8. Quiz: ¿cuánto dura?
<!-- template: quiz -->

### Content

**¿Cuánto vive un subagente?**

**Respuesta:** lo que dura su tarea. Entrega su resumen y desaparece (ZZZ).

### Sources

- corpus/readme-dia5-syllabus.md.md

### Speaker notes

Cierre de la ronda con la sonrisa del ZZZ: el subagente es efímero por diseño. Contraste inmediato con lo que viene: los colegas artificiales del equipo, en cambio, persisten... porque su memoria vive en el workspace.

### Presenter feedback

---

## 9. Repaso: subagentes, delegar hacia adentro

### Content

**Repaso de clases anteriores; se refresca porque la misión los usa.**

- **Qué son** - agentes aislados a los que tu IA le delega subtareas pesadas. Corren en paralelo, cada uno con su propio contexto, y devuelven un resumen.
- **Cuándo sirven** - trabajos largos o ruidosos: investigar tres empresas a la vez, revisar un documento extenso, comparar fuentes.
- **Qué recibís** - el resultado limpio en tu conversación; el trabajo sucio queda afuera y no te consume el contexto del chat.
- **El ejemplo: Talksmith** - el agente que ayudó a armar esta presentación. Un agente central delinea el contenido en un `.md`; con las diapositivas definidas, crea un subagente por cada diapositiva para construirla... y lo mismo con cada diagrama.

### Sources

- corpus/readme-dia5-syllabus.md.md

### Speaker notes

Repaso corto, diez minutos. En el chat de Claude, ciertas tareas disparan subagentes visibles (la investigación profunda es el caso típico): la IA principal reparte el problema, los subagentes trabajan en paralelo y vuelve un informe consolidado. El ejemplo de Talksmith es de primera mano y conviene contarlo así: esta presentación se armó con un agente central que delineó todo el contenido en un archivo .md, y recién con las diapositivas definidas repartió el trabajo en un subagente por diapositiva y un subagente por diagrama (cada diagrama, además, con otro subagente crítico que lo revisa a ciegas). El deck que están viendo es el resultado de esa arquitectura. El criterio de uso para un perfil de gestión: si la subtarea es voluminosa y su detalle intermedio no te interesa, delegarla mantiene tu conversación limpia. Conectar con la misión: al investigar las tres empresas del pulso, delegar cada una es la jugada natural.

### Presenter feedback
- [closed] 2026-08-27 — "aclarar que esta slide es de repaso"
  Resolution: Título cambiado a "Repaso: subagentes, delegar hacia adentro" y primera línea en negrita marcándolo como repaso que se refresca porque la misión los usa.
---
## 10. Pizarrón: Arquitecturas Multi-Agente
<!-- template: icon-list -->

### Content

1. **Un solo agente** - Claude o ChatGPT con conectores. Donde estaban hasta hoy.
2. **Supervisor con subagentes** - una IA reparte el trabajo interno y consolida. Lo vieron en vivo la sesión pasada.
3. **Network** - varios agentes conectados que se comunican libremente. Suena muy lindo; en la práctica son difíciles de hacer funcionar, caóticos e inestables.
4. **Custom** - una arquitectura diseñada a la medida de la necesidad.
5. **Faro Enterprise** - nuestra arquitectura custom: la de la misión de hoy.

### Sources

- corpus/mission-faro-es-de-atlas.md.md
- corpus/readme-dia5-syllabus.md.md

### Speaker notes

Lámina de pizarrón: las filas aparecen de a una con cada avance, y el ritmo lo marca el dibujo. Coreografía por arquitectura: revelar la fila → dibujarla en el pizarrón (nodos y flechas simples) → instanciarla en vivo donde aplique. El agente solo ya lo tienen enfrente (Claude con conectores); el supervisor con subagentes se instancia disparando una investigación profunda en Claude y mostrando los subagentes trabajando; la network se dibuja y NO se instancia: decir con honestidad que es la que venden las demos y la que en producción se vuelve caótica e inestable; custom se dibuja como pregunta (¿qué necesita tu organización?); y Faro Enterprise se dibuja completa y se señala en el workspace de la demo. Al terminar, el pizarrón queda con las cinco arquitecturas dibujadas: la lámina del medio y la del canal se apoyan en esos dibujos.

### Presenter feedback

---
## 11. Los agentes se comunican a través de un medio

### Content

- **El principio** - dos agentes no se hablan por el aire: necesitan un lugar compartido donde leer y escribir.
- **En una misma computadora** - el medio es una carpeta en común donde ambos escriben.
- **Entre personas distintas** - hace falta un almacenamiento en la nube que los conecte: OpuLens, o cualquiera de las herramientas de la tabla.

### Sources

- corpus/opulens-get-started.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

El principio general antes del caso concreto, y conecta con la lámina de CLAUDE.md: si un agente vive en una carpeta, dos agentes de la misma computadora se comunican compartiendo una. El salto a equipo repite la historia de la clase: entre personas distintas la carpeta local no alcanza, y el medio pasa a ser un almacenamiento en la nube; cualquiera de las herramientas de la tabla puede serlo, y nuestro caso usa OpuLens. La lámina siguiente muestra ese medio en acción.

### Presenter feedback

---

## 12. Las IAs se hablan por el workspace

### Content

- **El Canal del equipo** - un documento donde los encargos y avisos entre empleados quedan escritos y firmados.
- **El ritual de apertura** - cada IA arranca la sesión leyendo el canal y la actividad reciente. La pregunta de rutina es si hay algo para mí.
- **Encargo y respuesta** - A deja un pedido para B; la IA de B lo encuentra al abrir, lo resuelve y responde en el canal, firmado.

```ascii
 IA de A (Claude)         IA de B (ChatGPT)
 escribe el encargo       lee al abrir y
        |                 responde firmado
        |                        |
        +-----------+------------+
                    |
            CANAL DEL EQUIPO
         documento firmado, con
        historial de ida y vuelta
```
<!-- ascii-note:
intent: mostrar a dos IAs de proveedores distintos coordinándose por un documento compartido
emphasize: el canal como punto de encuentro; composición compacta y vertical (relación de aspecto cercana a 1.6:1, nunca apaisada extrema) con tipografía grande para proyección
labels: IA de A, IA de B, canal del equipo
-->

### Sources

- corpus/mission-faro-es-de-atlas.md.md
- corpus/opulens-get-started.md.md

### Speaker notes

La idea sorprende por lo simple: dos IAs de proveedores distintos no tienen ninguna forma oficial de hablarse, y sin embargo se coordinan sin problema a través de un documento compartido. El encargo queda firmado por quien lo pidió, la respuesta por quien la resolvió, y el historial registra la conversación completa. En sistemas multi-agente este patrón tiene décadas; acá alcanza con llamarlo la bandeja de entrada del equipo. En la misión lo ejercitan con un encargo real entre A y B.

### Presenter feedback

---
## 13. Tareas programadas que hablan con el workspace

### Content

- **El resumen de actividad** - cada lunes, una tarea lee el registro del workspace y escribe quién hizo qué en la semana.
- **El vigía de cambios** - otra tarea revisa el pulso y avisa en el canal qué ediciones hubo y de quién.
- Las tareas de las clases anteriores trabajaban para vos. **Estas trabajan para el equipo.**

### Sources

- corpus/opulens-get-started.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Schedule ya lo dominan; lo nuevo es el objeto y el destinatario. Una tarea programada que lee la actividad del workspace convierte el registro crudo en el resumen que el lunes lee todo el equipo, y el vigía de cambios evita que una edición importante pase inadvertida. Señalar el detalle de diseño: los reportes de estas tareas también se escriben en el workspace, firmados, así que la automatización queda dentro del mismo historial auditable que el resto del trabajo. En la misión cada empleado deja una tarea corriendo.

### Presenter feedback

---
## 14. Lo que van a armar es un sistema multi-agente

### Content

- **Multi-agente individual** - tu IA delegando en sus subagentes (la lámina anterior): varios agentes, una sola persona.
- **Multi-agente colaborativo** - el agente de una persona se comunica con el agente de otra. O los agentes de una misma persona (su Claude, su ChatGPT) comparten conocimiento y se comunican a través de él.
- **En vivo o asincrónico** - lo asincrónico, a través de documentos, es lo más común, lo más seguro y lo más trazable.

```ascii
    empleado A + Claude           empleado B + ChatGPT
  con sus tareas programadas    con sus tareas programadas
   (resumen de actividad)        (vigía de cambios)
             |                            |
             +------------+---------------+
                          |
                WORKSPACE COMPARTIDO
            documentos - canal - actividad
```
<!-- ascii-note:
intent: el sistema multi-agente colaborativo: duplas humano+IA (cada una con sus tareas programadas, que corren desde la IA del usuario) comunicándose a través del workspace
emphasize: el workspace al centro como medio de comunicación; las tareas programadas pertenecen a cada IA, no son un ente aparte
labels: empleados con sus IAs y sus tareas programadas, workspace
-->

### Sources

- corpus/mission-faro-es-de-atlas.md.md
- corpus/readme-dia5-syllabus.md.md

### Speaker notes

La lámina que le pone nombre a lo que van a construir en la misión: un sistema multi-agente. Ojo con el diagrama: las tareas programadas corren desde la IA de cada usuario; no son un ente independiente que toca el workspace por su cuenta. Separar los dos niveles con cuidado para no confundir: los subagentes de la lámina anterior son multi-agente a nivel individual (varios agentes, una persona); lo nuevo de hoy es el nivel colaborativo, donde el agente de una persona se comunica con el de otra, o donde los agentes de una misma persona comparten conocimiento entre proveedores. La comunicación puede ser en vivo, pero lo asincrónico a través de documentos firmados y versionados es lo más común, lo más seguro y lo más trazable. Acá se cobra también el límite de los plugins del repaso: el paquete de un proveedor no cruza, la forma de trabajar escrita en documentos sí. Cerrar con el puente a la clase siguiente, que profundiza la orquestación de agentes con Paperclip.

### Presenter feedback

- [closed] 2026-08-27 — "no mezclar subagentes aca porque confunde: los sub-agentes son multiagente a nivel individual; el sistema colaborativo es cuando el agente de una persona se comunica con el de otra, o cuando los agentes de una misma persona (su claude y su chatgpt) comparten conocimiento y se comunican a través de él, en vivo o asincrónico (lo más común, seguro y trazable)"
  Resolution: Lámina reescrita con los dos niveles (individual con subagentes vs colaborativo) y el ítem "en vivo o asincrónico"; los subagentes salieron del diagrama, que ahora muestra solo el nivel colaborativo. Notas reescritas para separar los niveles.
- [closed] 2026-08-27 — "agrega una slide posterior: si no somos programadores no queremos autonomía 100% sin supervisión humana por más cool que parezca; trae problemas y es difícil de hacer funcionar bien; con versionado podemos revertir errores y se puede hacer con tareas programadas"
  Resolution: Lámina nueva 6.5 "Autonomía, con supervisión": la autonomía total no es el objetivo, el versionado como red de seguridad, y la dosis justa (tareas programadas acotadas + revisión humana).


---
## 15. Autonomía, con supervisión

### Content

- Por más atractiva que suene, **la autonomía total sin supervisión humana no es el objetivo**: trae problemas y es difícil de hacer funcionar bien, más todavía sin perfil de programador.
- **La red de seguridad es el versionado**: si un agente rompe algo, se revierte. Por eso la autonomía se apoya en el workspace.
- **La dosis justa**: tareas programadas con alcance acotado, y una persona que revisa el resultado.
- **La autonomía se gana de a poco**: crece con la evolución supervisada del sistema, y con la práctica y el expertise que los miembros de la organización construyen usando las herramientas de IA.
- **Empezar simple**: toda arquitectura avanzada se construye sobre una simple y robusta, que se complejiza a demanda y de forma justificada. Diseñar de entrada una arquitectura compleja e impactante es un error: arrancá por la más simple que resuelve el problema e iterá (en nuestro caso: asegurar que funciona con 3 miembros antes de sumar un agente por cada miembro nuevo).

### Sources

- corpus/mission-faro-es-de-atlas.md.md
- corpus/opulens-get-started.md.md

### Speaker notes

El contrapeso de la lámina anterior, dicho sin solemnidad: el sistema multi-agente es potente y la tentación de soltarle la mano es real. Para un perfil de gestión, la regla práctica tiene tres partes: la autonomía completa sin supervisión es difícil de lograr y cara de arreglar; el versionado del workspace convierte los errores de un agente en algo reversible en vez de catastrófico; y la forma sana de autonomía ya la conocen: tareas programadas con alcance claro y revisión humana del resultado. El cuarto ítem da la trayectoria: la autonomía no se configura un día, se gana de a poco; el sistema evoluciona bajo supervisión y la gente construye expertise con el uso, y esas dos curvas son las que permiten soltar la mano gradualmente. El quinto generaliza a arquitectura: Faro Enterprise es una arquitectura simple a propósito, y así se diseña bien; lo complejo se gana iterando sobre lo que ya funciona, nunca de entrada. Conectar con la misión: las dos tareas del piloto automático escriben en el workspace, así que todo lo que hagan queda firmado y es reversible.

### Presenter feedback
- [closed] 2026-08-27 — "agregar tambien que la autonomía es algo que se obtiene incrementalmente con la correcta evolucion y supervision del sistema, de la mano de la práctica y el aumento del expertise que construyen los miembros de la organización a raíz del uso de herramientas de IA"
  Resolution: Ítem nuevo "La autonomía se gana de a poco" con esa idea; las notas suman la trayectoria de las dos curvas (evolución supervisada del sistema + expertise de la gente) como lo que permite soltar la mano gradualmente.
---







# 7. La misión: Faro Enterprise

**Goal of this section:** Abrir la misión del día: convertir a Faro en un activo del equipo, con el conocimiento en el workspace común y la prueba de que cualquiera puede continuar el trabajo.

**Presenter feedback:**

---

## 1. El encargo del jefe

### Content

- El tablero fue un éxito: el área comercial y el directorio lo quieren también. Y el jefe vio el riesgo antes que ustedes: **"Si te vas de vacaciones, Atlas se queda ciega. Quiero que Faro sea del equipo."** Faro deja de ser tu asistente: pasa a ser un colega de Atlas.
- **Dos empleados por grupo**: el dueño histórico de Faro (en Claude) y un compañero que se suma **desde ChatGPT**, cada uno con su cuenta. Los demás pueden sumarse con la IA que prefieran.
- El enunciado completo está en el PDF de la misión.

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Presentar la misión como el cierre del arco de Faro: en la parte 1 el pasante se fue y hubo que reconstruir; hoy el equipo se asegura de que eso no pueda pasar de nuevo. Remarcar el diseño de roles: por primera vez en el curso, dos integrantes trabajan con IAs distintas sobre el mismo conocimiento, cada uno con identidad propia. Es la clase entera puesta en práctica.

### Presenter feedback

---

## 2. Los siete milestones

### Content

1. **El conocimiento se muda** - separar conocimiento de procedimientos, clasificar el conocimiento en estático y dinámico, reconocer lo que el workspace ya trae y crear lo que falta, firmado.
2. **Entra el equipo** - el segundo empleado se conecta desde su IA y hace su primer aporte con firma.
3. **El incidente** - una edición hecha por error invierte un número del pulso. Detectarlo recalculando, ubicar la edición en el historial, revertir.
4. **La herencia del pasante** - descubrir la skill `auditar-pulso` que el pasante dejó en el workspace y ponerla a correr en las dos IAs: un procedimiento que viajó como conocimiento.
5. **El equipo produce** - un ticker (acción) por empleado, repartidos por el canal del equipo (YPF y Vista; Tenaris si el grupo suma más), el pulso consolidado y auditado entre todos.
6. **Piloto automático** - dos tareas programadas: el resumen de actividad y el vigía de cambios del pulso.
7. **La prueba de sucesión** - un empleado continúa el trabajo de otro en una sesión limpia, solo con lo que está en el workspace.

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Recorrer el mapa sin resolverlo: cada milestone ejercita una pieza de la clase (estático/dinámico, colaboradores, versiones y reversión, reutilización de skills compartidas, producción firmada, transferencia de conocimiento). Vale la pena vender el milestone 3: el error tiene consecuencias de negocio (el directorio leería que el mercado sube cuando cae), se caza con una cuenta y no con suerte, y la moraleja es organizacional: la firma no busca culpables, permite arreglar rápido. El 4 tiene su ironía: el pasante desordenado hizo una cosa bien, y esa es la única que sobrevivió. Extra si el aula lo permite: la cartelera de Atlas, un workspace corporativo donde los grupos (áreas de la empresa) se cruzan pedidos entre IAs. Y el 7 es el examen del arco completo: si el compañero puede continuar el trabajo sin preguntar nada, el conocimiento es del equipo. Tiempos: una hora de trabajo, debrief al cierre.

### Presenter feedback
- [closed] 2026-08-27 — ""una empresa por empleado" cambialo por "un ticker (accion) por empleado""
  Resolution: Milestone 5 de la lámina reescrito como "un ticker (acción) por empleado". El enunciado de la misión sigue diciendo "repartir las empresas"; avisar si también hay que cambiarlo.
---

# Conclusions

## 1. Lo que se llevan

### Content

- **Un criterio** - separar conocimiento de procedimientos, y el conocimiento estático del dinámico: cada pieza tiene su lugar, y el trabajo vivo necesita versiones, firmas y neutralidad de IA.
- **Una gramática** - colaboradores identificados, documentos versionados, cambios firmados. Las herramientas cambian; la forma de trabajar queda.
- **Una prueba de fuego** - si un compañero no puede continuar tu trabajo en una sesión limpia, el conocimiento sigue siendo tuyo y no del equipo.

**Un equipo aumentado es uno donde un colega, humano o artificial, puede continuar el trabajo de otro.**

### Sources

- corpus/opulens-get-started.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Cierre en tres piezas, de lo conceptual a lo accionable. La primera ordena qué herramienta usar para qué pieza. La segunda es la que sobrevive a cualquier cambio de producto. La tercera es el test que pueden correr el lunes en su trabajo: elegir un proceso propio y preguntarse si otro podría retomarlo mañana. Si la respuesta es no, ya saben qué mudar y cómo.

### Presenter feedback

---

# Open questions

- Preparar el workspace de demo de la cátedra (documento inicial + las dos cuentas de los docentes conectadas) antes de la clase.
- Precargar el workspace de cada grupo antes de la clase (milestones 1, 3 y 4 dependen de eso). Textos y directivas listos en `missions/Enterprise/seed/` (pulso con números verificados, skill del pasante firmada por Tobías Núñez, README con firmas y resúmenes); falta ejecutar el seeding en las instancias.
- Confirmar la mecánica de acceso de los grupos a OpuLens el día de la clase (¿un workspace por grupo? ¿cómo se los entrega?).
- Definir la topología para el extra inter-grupos: ¿workspace corporativo común además del de cada grupo (cartelera), o un único workspace para toda la clase? Bloquea el Extra de la misión; pregunta abierta a Marco.
- Definir si el quiz de apertura estilo Slido de la clase anterior se repite acá o el recap alcanza (hoy el draft va sin quiz).
- El README del repo todavía describe el plan viejo del Día 5 (Claude Tag, misión de plugins): decidir con Paulo si se actualiza.
- Láminas 3.2 y 3.3 citan capturas de docs con imágenes sin transcribir (stubs pendientes en corpus/claude-projects-docs.web.md y corpus/chatgpt-projects-docs.web.md); re-verificar si alguna captura de pantalla merece entrar como imagen de lámina.

# Cut material

- Claude Tag (plan original del syllabus): fuera del alcance por decisión del presenter (2026-08-24).
- **Los niveles de adopción (1 individual → 2 común → 3 colaborativo → 4 a medida)**: las dos láminas (el mapa y "un conector, los cuatro niveles") salieron en la reestructura del 2026-08-27; la narrativa por escenarios las reemplaza, y la tabla de herramientas es la sucesora de la comparativa de junio. Recuperables si el mapa de madurez vuelve a hacer falta.
- **Sección "Plugins: el paquete de trabajo" como bloque propio**: movida al repaso (lámina 1.3) por decisión del presenter (hubo clases intermedias que dictaron el tema); el "empaquetar a Faro" quedó en notas y el límite cross-AI se cobra en la lámina 6.4.
- Lámina "Las soluciones caseras fallan" (mail/contraseña/carpeta): absorbida por los escenarios 2.1 y 2.3 en la reestructura; el punto de la cuenta compartida quedó en las notas de 2.3 y 4.3.
- Sección "La forma de trabajar de los equipos de software" (4 láminas): comprimida en la lámina 4.3 ("La gramática"); el ancla del repositorio de la clase pasada y el History de Google Docs sobreviven ahí.
- Ejercicios hands-on de Notion/Box del material de junio: los conectores puente quedan solo mencionados (tabla 3.3).
- Misión original del syllabus (empaquetar un plugin y que un compañero lo instale): reemplazada por "Faro es de Atlas".
