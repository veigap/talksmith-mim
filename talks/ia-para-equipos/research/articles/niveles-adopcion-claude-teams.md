---
marp: true
title: "IA para Equipos de Trabajo: cómo trabajar con Claude"
author: ""
paginate: true
lang: es
---

# IA para Equipos de Trabajo
## Cómo trabajar con Claude

**Niveles de adopción**

<!-- Notas: Saludo. Pregunta al público para romper el hielo: "¿Cuántos ya probaron Claude alguna vez?" La charla es práctica y honesta: vamos a ver qué se puede hacer hoy de verdad, y qué todavía no. -->

---

# Objetivos

- Entender **qué es Claude** y para qué nos sirve en el trabajo.
- Pensar el uso de Claude como **casos de trabajo**, no como "una app más".
- Recorrer los **niveles de adopción**: de lo individual a lo colectivo.
- Saber **qué funciona hoy**, qué tiene límites y por dónde empezar.

<!-- Notas: El objetivo no es que se vuelvan expertos, sino que salgan sabiendo qué herramienta usar para cada necesidad real. -->

---

# ¿Por qué Claude?

- Es un **asistente de IA conversacional**: le hablás como a un colega y te responde.
- Entiende documentos, los resume, los analiza y te ayuda a producir.
- No reemplaza tu criterio: lo **acelera**. Vos seguís decidiendo.
- No hace falta ser técnico para empezar a usarlo.

<!-- Notas: Bajar la ansiedad. La IA no viene a reemplazar a nadie; viene a sacarte de encima la parte mecánica. -->

---

# ¿Qué podemos hacer con Claude?

- **Redactar y mejorar** textos (mails, informes, comunicados).
- **Resumir** documentos largos en minutos.
- **Analizar** datos, planillas y archivos.
- **Responder dudas** y explicar temas complejos en simple.
- **Organizar** información dispersa.

<!-- Notas: Estas son las tareas universales: sirven a cualquier área, sin importar el rol. -->

---

# Pensémoslo como casos de trabajo

En vez de "qué botón aprieto", arranquemos por **qué necesito hacer**.

Dos preguntas definen casi todo:

1. ¿El conocimiento es **interno** o **externo** a la empresa?
2. ¿Trabajo **solo** sobre los documentos, o **en equipo**?

<!-- Notas: Este es el corazón de la charla. Si saben responder estas dos preguntas, saben qué herramienta les toca. -->

---

# La taxonomía: 4 casos

| Necesidad | Herramienta |
|---|---|
| ① Conocimiento común **interno** | Claude **Team Project** |
| ② Conocimiento común **externo** | **Web Search / curl** |
| ③ Trabajar **individual** sobre documentos | Claude **Cowork** |
| ④ Trabajar **colaborativo** sobre documentos | Conector **GitHub / Notion / Box** |

<!-- Notas: Cada caso es un nivel de adopción. Vamos a recorrerlos de lo más simple a lo más potente. -->

---

# Las combinaciones importan

Los casos no son excluyentes: **se combinan**.

**Ejemplo clave — ③ + ①:**
Trabajar individualmente (Cowork) sobre el conocimiento común interno de la empresa (Team Project), importando ese proyecto a tu chat.

> La potencia real aparece cuando juntás un caso con otro.

<!-- Notas: Adelantar que más adelante vemos cómo se hace esta combinación concreta (slide de "Cowork + Team"). -->

---

# ③ Claude Cowork — individual

Tu espacio de trabajo personal sobre **carpetas locales**.

- Trabajás sobre **tus propios documentos**, en tu máquina.
- Podés importar **varios proyectos a la vez** a un mismo chat (locales o remotos).
- Ideal para producir, analizar y editar de forma individual.

<!-- Notas: Este es el punto de entrada natural. Cada persona empieza acá, sola, con sus archivos. -->

---

# Plugins / Skills de Cowork

Cómo agregarle **capacidades** a Claude **sin programar**.

- Son *power-ups*: amplían lo que Claude sabe hacer sobre tus documentos.
- Se activan cuando los necesitás.
- Permiten armar flujos repetibles para tareas propias de tu área.

<!-- Notas: La idea: Cowork no es estático. Se le pueden sumar habilidades según lo que tu equipo necesite hacer seguido. -->

---

# ② Conocimiento externo

Cuando lo que necesitás **no está adentro** de la empresa.

- **Web Search**: Claude busca en internet información actualizada.
- **curl / herramientas**: trae datos de fuentes externas concretas.

Útil para investigación, contexto de mercado, normativa, referencias.

<!-- Notas: Esto cubre el caso ②. Siempre recordar: verificar lo que viene de afuera. -->

---

# ① Claude Team Projects

Conocimiento común **interno** — el nivel **más rudimentario**.

- Pensado para conocimiento de **poca variabilidad** (cambia poco).
- Solo el **creador** del proyecto puede editarlo.
- "Editar" = borrar el archivo y **resubir** la versión nueva a mano.
  *(Claude no edita esos archivos por chat.)*
- Si lo crea el usuario B, solo **B y el admin** pueden subir archivos.

<!-- Notas: Traducción para no técnicos: es como una carpeta compartida de solo lectura, que cura una sola persona. -->

---

# ① Team Projects — el límite a tener en cuenta

> **Contra fuerte: hay un límite de storage por proyecto.**

**Qué significa para vos:** no metas *toda* la documentación.
Curá lo esencial, lo que de verdad se consulta seguido.

*Novedad:* ahora hay **conectores comunes** (lo vemos en breve).

<!-- Notas: Este es el principal "ojo" del nivel Team. Manejar expectativas: no es un repositorio infinito. -->

---

# ③ + ① Combinar Cowork + Team

- Los Team Projects **viven en Chat**, no en Cowork.
  *(Cowork se para sobre carpetas locales; Team no.)*
- Pero **sí** se pueden **importar a un chat de Cowork**.
- Incluso **varios proyectos** a la vez.

**Resultado:** trabajás individual (Cowork) sobre el conocimiento común interno (Team).

<!-- Notas: Esta es la combinación que adelantamos. Es la forma práctica de unir lo personal con lo común de la empresa. -->

---

# ④ Trabajo colaborativo sobre documentos

Cuando **varias personas** tienen que editar lo mismo.

Para esto, Cowork y Team no alcanzan solos:
hacen falta **conectores puente** — **GitHub**, **Notion** o **Box**.

> Un conector puente conecta a Claude con un servicio donde el equipo edita en simultáneo.

**Ojo:** **Notion** requiere tener su **plan de equipo pago**.

<!-- Notas: Acá entramos al terreno más técnico. Avisar que vamos a ser honestos sobre qué funciona y qué no. -->

---

# Comparativa de conectores puente

| Conector | Qué permite | Para no técnicos |
|---|---|---|
| **GitHub** | Editar en equipo cualquier tipo de archivo | Difícil: pensado para código |
| **Notion** | Editar `.md` y tablas | Limitado: no cualquier archivo · requiere plan de equipo **pago** |
| **Box** | En teoría, "GitHub a prueba de errores" | **Sin probar aún** |
| **Drive** | — | **Hoy no sirve para equipo** |

<!-- Notas: Ser honesto. No vender humo. Drive lo detallamos en la próxima nota mental. -->

---

# Sobre Drive (la letra chica)

Por qué hoy **no** lo recomendamos para trabajo en equipo:

- Solo lee/escribe el **creador** de la carpeta → no accede a carpetas compartidas.
- No lee/descarga cualquier tipo de archivo.
- **Sin RAG**: tendría que descargar y leer el archivo entero para encontrar un dato.
- Muy **inestable**.

<!-- Notas: "Sin RAG" en criollo: no busca con inteligencia adentro del documento; tiene que tragarse todo. Lento y frágil. -->

---

# Conectores comunes (release del 22-jun)

Novedad reciente y muy útil:

- Evitan tener que armar **integraciones uno a uno** (usuario por usuario).
- Una sola configuración sirve para el equipo.

**Tradeoff:** las ediciones **no quedan firmadas**.
*Workaround:* se le puede pedir a Claude que ponga la **firma** del usuario.

<!-- Notas: Qué significa "no firmadas": no se sabe automáticamente quién cambió qué. Hay que pedirlo a mano. -->

---

# La solución superadora: MCP propio

Cuando la empresa quiere hacerlo **bien y a medida**:

Un **MCP propio** con:

- **Storage** dedicado para los documentos.
- **RAG**: búsqueda inteligente dentro del contenido.
- **Versionado colaborativo**: quién cambió qué, y cuándo.

> Construible en poco tiempo. Es el destino natural de la adopción.

<!-- Notas: Este es el "norte". Resuelve de una los límites de Team (storage), de los conectores (firmas) y de Drive (RAG). -->

---

# Resumen: caso → herramienta → estado

| Caso | Herramienta | Estado / límite |
|---|---|---|
| ① Interno común | Team Project | Solo lectura curada; tope de storage |
| ② Externo | Web Search / curl | Verificar resultados |
| ③ Individual | Cowork (+ plugins) | Local; importable |
| ④ Colaborativo | GitHub / Notion / Box | GitHub potente pero técnico |
| Todos juntos | **MCP propio** | La solución completa |

<!-- Notas: Slide de referencia. Si alguien saca una foto, que sea esta. -->

---

# Niveles de adopción: el camino

1. **Individual** — Cowork sobre tus archivos.
2. **+ Conocimiento común** — Team Projects (interno) y Web Search (externo).
3. **+ Colaboración** — conectores puente (GitHub / Notion / Box).
4. **+ A medida** — MCP propio con storage, RAG y versionado.

> Cada equipo avanza a su ritmo. No hace falta saltar al final de una.

<!-- Notas: Mensaje tranquilizador. Empezar por el nivel 1 ya genera valor. -->

---

# Por dónde empezar

- **Esta semana:** abrí Cowork y resolvé **una** tarea real con tus documentos.
- **El equipo:** definí qué conocimiento común vale la pena cargar en un Team Project.
- **A futuro:** evaluá el conector puente que mejor encaje, o el MCP propio.

**Llamado a la acción:** elegí *un* caso de tu día a día y probalo antes de la próxima reunión.

<!-- Notas: Pedido concreto y chico. La adopción se gana con una primera victoria, no con un gran plan. -->

---

# Preguntas abiertas

Cosas que todavía estamos validando:

- **Notion** — ¿permite editar **notas compartidas** vía conector? *(a confirmar)*
- **Box** — prometedor, pero **sin probar** aún.
- **MCP propio** — pendiente de construir.

> Honestidad sobre lo que falta probar = decisiones mejores.

<!-- Notas: Cerrar con transparencia. Invitar a que quien quiera ayudar a probar Box/Notion se sume. Gracias + preguntas. -->
