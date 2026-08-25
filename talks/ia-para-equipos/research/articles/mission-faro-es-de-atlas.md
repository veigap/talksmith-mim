# 🏢 Misión: "Faro es de Atlas" — el conocimiento se vuelve del equipo

*Paulo Veiga · Marco Sánchez Sorondo · Claudio Righetti · Juan Pablo Cosentino*

> **Tu desafío laboral:** Faro funciona. El email llega solo, el tablero deslumbra, y el jefe te felicita delante de todos. Hasta que suelta la frase: *"Esto ya no puede vivir en tu computadora. Si te vas de vacaciones, Atlas se queda ciega. Quiero que Faro sea del equipo."* Traducción: no repitas la historia del pasante. **Empezamos.**

---

## 🎬 La situación

El tablero de los lunes fue un éxito tal que el área comercial y el directorio también lo quieren. Pero hay un problema que el jefe vio antes que vos: **todo Faro depende de una sola persona**. El Project está en tu cuenta. La carpeta está en tu disco. Las decisiones están en tu cabeza y en tus chats.

Suena conocido: es **exactamente** lo que pasó con el pasante. Se fue, y el conocimiento se fue con él. Vos heredaste una carpeta de archivos sueltos y tuviste que reconstruir todo. El jefe no quiere que Atlas pase por eso de nuevo — y esta vez el cuello de botella sos vos.

La solución no es compartir tu contraseña ni mandar archivos por mail. Es lo que hacen los equipos que trabajan en serio con documentos: **un espacio común, versionado, donde cada cambio queda firmado** — la misma idea que hace años usan los equipos de software, aplicada al conocimiento de un área de negocio.

En esta misión son **dos empleados de Atlas** (uno por integrante del grupo; si el grupo quiere, pueden sumarse más). Cada uno trabaja **desde su propia cuenta y su propia IA** — y acá está la gracia: no hace falta que sea la misma. Uno puede estar en Claude y otro en ChatGPT, y los dos trabajan sobre el mismo conocimiento.

---

## 👥 Los roles

- **Empleado A** — el dueño histórico de Faro (el protagonista de las partes 1 y 2). Arranca la mudanza.
- **Empleado B** — un compañero del área que se suma al equipo de Faro. Trabaja con **ChatGPT** (si nadie del grupo tiene cuenta de ChatGPT, también vale Claude — pero se pierde la mejor parte: ver dos IAs distintas sobre el mismo conocimiento).
- **Empleados C, D, ...** *(opcional)* — los demás integrantes del grupo que quieran sumarse, cada uno con su cuenta de ChatGPT o Claude.

---

## ✅ Antes de despegar (checklist)

- [ ] Cada empleado con **su propia cuenta**: A con Claude, B con **ChatGPT** (idealmente; si no, Claude). Lo importante es que cada uno entre con su cuenta, no con una compartida.
- [ ] Saber **agregar un conector** en su IA (lo viste en clase). El conector de la misión es **OpuLens**: no pide credenciales por persona ni requiere pagar nada.
- [ ] El conector **Massive** disponible para quien arme análisis de mercado.

---

### 📦 Milestone 1 — El conocimiento se muda
**Desbloqueás: el workspace compartido · conocimiento estático vs dinámico**

**El objetivo:** que el trabajo de Faro deje de vivir en la carpeta de una persona y pase a un espacio común del equipo.

**Tu misión (empleado A):**

1. Conectar **OpuLens** en tu IA y pedirle que te explique cómo funciona el workspace (tiene una guía de bienvenida; tu IA sabe pedirla).
2. Antes de mudar nada, separar el conocimiento de Faro en dos pilas:
   - **Estático** — lo que casi no cambia: las instrucciones de Faro, el formato del reporte, la regla de oro ("nunca da consejos de inversión"). Eso ya vive bien donde está (el Project, las Skills).
   - **Dinámico** — donde se plasma el trabajo y evoluciona todo el tiempo: los reportes semanales, los análisis, las decisiones del equipo. **Eso es lo que se muda.**
3. Crear en OpuLens los documentos del equipo: el último **pulso semanal** (completo, con su tabla de **precio de apertura, precio de cierre y variación semanal** por empresa), y un documento de **decisiones de Faro** (qué empresas se siguen, qué se decidió y por qué). Cada creación va **firmada con tu nombre real**: en este workspace nada es anónimo.

**🏁 Lo lográs cuando:** el conocimiento dinámico de Faro está en el workspace común, cada documento tiene su firma, y podés explicar con tus palabras qué dejaste en el Project y qué mudaste — y por qué.

---

### 🤝 Milestone 2 — Entra el equipo
**Desbloqueás: colaboradores · firmas · trabajo cross-AI**

**El objetivo:** que el segundo empleado entre al mismo conocimiento **desde otra cuenta y otra IA**, sin pedirle la contraseña a nadie.

**Tu misión (empleado B, y los opcionales):**

1. Conectar **OpuLens** en **tu** IA (la distinta). Sin credenciales de A, sin pagar, sin pedir permiso a un administrador.
2. Listar los documentos del workspace y leer lo que A migró. Estás viendo, desde otra IA, **el mismo conocimiento vivo**.
3. Hacer tu primer aporte: una edición real al documento de decisiones (una empresa a vigilar, una observación del mercado), **firmada con tu nombre**.
4. Entre todos: mirar el **historial** del documento y comprobar que se ve quién hizo cada cambio, cuándo, y qué resumen dejó.

**🏁 Lo lográs cuando:** el mismo documento tiene ediciones firmadas por al menos dos personas hechas **desde dos IAs distintas**, y el historial lo cuenta.

---

### ⏪ Milestone 3 — El incidente: revertir
**Desbloqueás: versiones · comparación · reversión**

**El objetivo:** vivir el accidente que tarde o temprano pasa en todo equipo — y comprobar que acá no destruye nada.

Un viernes a la tarde, un empleado le pide a su IA que *"prolije el pulso semanal antes de que lo vea el directorio"*... y en la pasada un número clave queda mal. **Simúlenlo de verdad**, así:

1. Elijan en secreto al **empleado saboteador** (cualquiera del grupo).
2. El saboteador edita el pulso semanal y **invierte el signo de la variación semanal de una empresa** (por ejemplo: YPF pasa de **-8,2%** a **+8,2%**), sin tocar los precios de apertura y cierre, y sin avisar qué cambió.

El error no es cosmético: ese pulso es el que lee el directorio el lunes. Con el signo invertido, Atlas leería que su mercado **sube** cuando en realidad **cae** — y sobre ese número se deciden stock, producción y conversaciones con clientes. Un carácter cambiado, una decisión de negocio equivocada.

**Tu misión (el resto del equipo):**

1. Auditar el pulso **por cálculo**: la variación semanal se verifica con los precios que están en la misma tabla (*variación = (cierre − apertura) / apertura*). Pidan a su IA que recalcule las tres variaciones y marque cuál **no cierra** contra sus propios precios.
2. Confirmarlo **en el historial**: qué edición introdujo el número falso, quién la firmó y cuándo.
3. **Revertir** el documento a su versión sana, con una edición firmada que explique en su resumen qué pasó.

Pensá en el History de Google Docs, que ya usás: versiones anteriores, quién cambió qué, restaurar. La misma idea, pero para **todo el conocimiento del equipo** — y sin haber tenido jamás una carpeta con `pulso_FINAL_v3_AHORA-SI(2).md`.

**🏁 Lo lográs cuando:** encontraron el número falso **recalculando**, el historial señala la edición exacta que lo introdujo, y el documento volvió a su estado sano con la reversión firmada. **Nada se perdió.** Nunca hubo copias con nombres raros.

---

### 📈 Milestone 4 — El equipo produce
**Desbloqueás: trabajo distribuido · el reporte de actividad**

**El objetivo:** el primer pulso semanal armado **de verdad entre varios**, cada uno desde su máquina y su IA.

**Tu misión:**

1. Repartir las empresas: **YPF, Vista y Tenaris** entre los empleados del grupo.
2. Cada uno, por su lado: conseguir precios y noticias de su empresa (**Massive** + búsqueda web) y escribir su análisis **firmado** en el workspace.
3. Consolidar: un empleado (o su IA) arma el **pulso semanal del equipo** en un documento común, integrando los tres análisis, con el formato de siempre.
4. Pedirle a la IA el **reporte de actividad** del workspace: qué se hizo esta semana, quién aportó qué, en qué orden.

**🏁 Lo lográs cuando:** existe un pulso semanal consolidado que ninguna persona armó sola, y el reporte de actividad muestra el aporte firmado de cada empleado.

---

### 🎓 Milestone 5 — La prueba de sucesión
**Desbloqueás: la transferencia de conocimiento**

**El objetivo:** demostrar que Atlas ya no depende de nadie — ni siquiera de vos.

La prueba con la que se cierra el arco de Faro. El empleado A "se va de vacaciones" (se levanta de la silla, literal). El empleado B abre una **sesión nueva** en su IA, sin historia previa, y tiene que **continuar un trabajo que hizo A** — por ejemplo, actualizar el pulso o extender el documento de decisiones — **solo con lo que está en el workspace**. Sin preguntarle nada a A. Sin que A le haya explicado nada.

Si B puede, la transferencia de conocimiento está hecha: lo que A sabía ya no está solo en su cabeza ni en sus chats — está en documentos vivos, versionados y firmados, que cualquier empleado (y cualquier IA) puede retomar.

Es la respuesta a la historia del pasante: cuando se fue, hubo que reconstruir todo. Cuando A se va de vacaciones, **no pasa nada**.

**🏁 Lo lográs cuando:** B produce una continuación real del trabajo de A en una sesión limpia, apoyándose únicamente en el workspace — y A no abrió la boca.

---

## 📦 La entrega

- El **workspace de Atlas** en OpuLens, con su historial mostrando: la migración inicial, ediciones firmadas por al menos dos empleados desde IAs distintas, el incidente y su reversión, y el pulso consolidado del equipo.
- La **prueba de sucesión** demostrada en vivo (o grabada): la sesión limpia de B continuando el trabajo de A.

---

## 📏 Las reglas del juego

- **Conversá, no programes.** Todo se consigue describiéndole a tu IA lo que querés.
- **Firmá siempre.** Cada cambio lleva el nombre real de quien lo pidió. El historial vale lo que valen sus firmas.
- **Leé antes de editar.** Si dos personas editan a ciegas, una pisa a la otra. La forma de trabajar (leer, editar sobre lo leído, resumir el cambio) es tan importante como la herramienta.
- **Respetá el orden.** Los milestones se apoyan entre sí.
- **Tomá nota mientras avanzás.** Qué te sorprendió, qué no salió y cómo lo resolviste.

---

## ⚠️ La letra chica (que importa)

La regla de oro de Faro sigue vigente: sus reportes **no son recomendaciones de inversión**. Y una nueva, de equipo: el workspace es de todos — lo que rompas, se recupera; lo que firmes, queda. Trabajá como si tu jefe fuera a leer el historial. Porque puede.

---

> 🚀 **Cuando completes los cinco milestones**, Faro habrá dejado de ser tuyo para ser de Atlas: conocimiento común, vivo, versionado y firmado, que cualquier empleado continúa desde cualquier IA. La herramienta es una; la forma de trabajar es el estándar. **Que empiece la misión.**
