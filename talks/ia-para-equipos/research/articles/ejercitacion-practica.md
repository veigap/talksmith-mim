# Ejercitación práctica — trabajar con Claude

Material de apoyo para *"IA para Equipos de Trabajo: cómo trabajar con Claude"*.

Ejercicios **prácticos y progresivos**, pensados para audiencia **no técnica**. Siguen los
niveles de adopción: cada bloque arranca donde terminó el anterior. Se pueden hacer en vivo
durante un taller o como tarea posterior.

**Cómo usar esta guía**
- Cada ejercicio tiene: **objetivo**, **herramienta**, **pasos**, **resultado esperado** y un **tip**.
- ⏱️ es el tiempo sugerido. ⭐ marca el ejercicio mínimo "si solo hacés uno".
- No necesitás resultados perfectos: el objetivo es **perder el miedo y agarrar el flujo**.

> **Antes de empezar:** tené Claude **Cowork** instalado y una carpeta con 2–3 documentos
> reales (no sensibles) de tu trabajo: un PDF, una planilla y un texto.

---

## Bloque 0 — Calentamiento (individual) ⏱️ 10 min

### Ejercicio 0.1 — Tu primer pedido ⭐
- **Objetivo:** romper el hielo con una tarea universal.
- **Herramienta:** Cowork (chat simple).
- **Pasos:**
  1. Pedile a Claude: *"Resumime en 5 puntos qué hace mi área para alguien que recién entra"*.
  2. Pedile que lo reescriba *"en tono más formal"* y después *"en dos líneas para un mail"*.
- **Resultado esperado:** ves cómo se ajusta el tono con un pedido en lenguaje natural.
- **Tip:** si la respuesta no te gusta, **decile qué cambiar**. Es conversación, no un buscador.

### Ejercicio 0.2 — Pensar el prompt
- **Objetivo:** notar que un buen pedido da un buen resultado.
- **Pasos:**
  1. Pedí algo vago: *"escribime un mail"*.
  2. Ahora pedilo completo: *"escribí un mail a un proveedor pidiendo una prórroga de 10 días en la entrega, tono cordial pero firme, máximo 6 líneas"*.
  3. Compará las dos respuestas.
- **Resultado esperado:** entendés que **contexto + objetivo + formato** mejora todo.

---

## Bloque 1 — Trabajo individual sobre documentos (③) ⏱️ 20 min

### Ejercicio 1.1 — Analizar un documento ⭐
- **Objetivo:** usar Claude sobre **tus** archivos.
- **Herramienta:** Cowork sobre una carpeta local.
- **Pasos:**
  1. Arrastrá un PDF largo (informe, contrato, política).
  2. Pedí: *"¿Cuáles son los 3 puntos más importantes y qué me estoy perdiendo si no lo leo entero?"*.
  3. Pedí una tabla: *"Listame las fechas y montos que aparezcan"*.
- **Resultado esperado:** sacás conclusiones de un documento sin leerlo entero.

### Ejercicio 1.2 — Cruzar dos archivos
- **Objetivo:** trabajar con varios documentos a la vez.
- **Pasos:**
  1. Tené en la carpeta una planilla y un texto relacionados.
  2. Pedí: *"Compará lo que dice el texto contra los números de la planilla y marcá inconsistencias"*.
- **Resultado esperado:** Claude relaciona fuentes distintas.
- **Tip:** sé explícito con los nombres de archivo (*"según `presupuesto.xlsx`…"*).

### Ejercicio 1.3 — Plugins / skills (opcional, según tu setup)
- **Objetivo:** ver cómo se le suman **capacidades** a Cowork sin programar.
- **Pasos:**
  1. Si tu equipo tiene un plugin/skill propio, activalo sobre una tarea repetida de tu área.
  2. Observá cómo automatiza un armado que normalmente harías a mano.
- **Resultado esperado:** identificás **una tarea repetida** que valdría la pena convertir en skill.

---

## Bloque 2 — Conocimiento común (① + ②) ⏱️ 20 min

### Ejercicio 2.1 — Crear un Team Project ⭐
- **Objetivo:** montar un conocimiento común interno.
- **Herramienta:** Team Project (en Chat).
- **Pasos:**
  1. Creá un Team Project "Manual de mi equipo".
  2. Subí 2–3 documentos de poca variabilidad (un protocolo, una plantilla, un FAQ).
  3. Preguntale algo que esté en esos documentos: *"¿Cómo se pide una licencia?"*.
- **Resultado esperado:** cualquiera del equipo obtiene la respuesta sin preguntarle a una persona.
- **Recordá:** solo el **creador** y el **admin** editan; "editar" = borrar y **resubir**.

### Ejercicio 2.2 — El límite de storage
- **Objetivo:** entender qué cargar y qué no.
- **Pasos:**
  1. Mirá tu carpeta de equipo y decidí: ¿qué 5 documentos son los que **de verdad** se consultan seguido?
  2. Esos van al proyecto. El resto, no.
- **Resultado esperado:** criterio de **curaduría** (el storage por proyecto tiene tope).

### Ejercicio 2.3 — Conocimiento externo
- **Objetivo:** traer datos de afuera y verificarlos.
- **Herramienta:** Web Search.
- **Pasos:**
  1. Pedí algo que requiera info actual de tu rubro (una norma, un precio de referencia).
  2. Pedí siempre: *"¿De qué fuente sale esto?"* y verificá.
- **Resultado esperado:** sabés cuándo Claude busca afuera y por qué hay que chequear.

### Ejercicio 2.4 — Combinar ③ + ①
- **Objetivo:** unir lo común con lo individual.
- **Pasos:**
  1. Abrí un chat de **Cowork** con la carpeta de un caso/cliente.
  2. **Importá** el Team Project "Manual de mi equipo".
  3. Pedí algo que use **las dos** fuentes: *"Armá este informe siguiendo nuestra plantilla y con los datos de esta carpeta"*.
- **Resultado esperado:** ves la potencia de la **combinación** (lo que el deck llama ③+①).

---

## Bloque 3 — Trabajo colaborativo (④) ⏱️ 25 min

### Ejercicio 3.1 — Elegir el conector ⭐
- **Objetivo:** decidir bien antes de configurar.
- **Pasos:** respondé en equipo:
  1. ¿Editamos solo textos y tablas, o **cualquier tipo de archivo**?
     - Solo `.md` y tablas → **Notion** *(requiere plan de equipo pago)*.
     - Cualquier archivo → **GitHub** (potente, pero más técnico) o **Box** (a evaluar).
  2. ¿Tenemos perfiles que puedan asistir con el setup técnico (sobre todo GitHub)?
- **Resultado esperado:** una decisión fundamentada, no por defecto.
- **Ojo:** **Drive** hoy no es opción para equipo (no accede a carpetas compartidas, sin RAG, inestable).

### Ejercicio 3.2 — Editar en simultáneo
- **Objetivo:** ver a Claude escribiendo en un documento compartido.
- **Pasos (ejemplo con Notion):**
  1. Conectá Claude a una página/tabla de Notion del equipo.
  2. Pedí: *"Completá esta tabla de tareas con responsables y fechas según estas notas"*.
  3. Que otra persona del equipo edite la misma tabla y vean el resultado conjunto.
- **Resultado esperado:** trabajo colaborativo real sobre el mismo documento.

### Ejercicio 3.3 — Firmar los cambios
- **Objetivo:** manejar el tradeoff de los conectores comunes.
- **Pasos:**
  1. Notá que, con conectores comunes, los cambios **no quedan firmados** solos.
  2. Pedile a Claude: *"Firmá cada cambio que hagas con mi nombre y la fecha"*.
- **Resultado esperado:** trazabilidad mínima, hecha a propósito.

---

## Bloque 4 — A medida (MCP propio) ⏱️ debate, 15 min

> Este bloque es **conceptual** (no hands-on): no todos tienen un MCP propio todavía.

### Ejercicio 4.1 — ¿Lo necesitamos?
- **Objetivo:** evaluar el salto al Nivel 4.
- **Pasos:** discutan en grupo:
  1. ¿Nuestra documentación **cambia seguido**? (si sí, Team se queda corto)
  2. ¿Chocamos contra el **tope de storage** de los proyectos?
  3. ¿Necesitamos **saber quién cambió qué** (versionado real)?
  4. ¿La búsqueda dentro de los documentos tiene que ser **rápida e inteligente** (RAG)?
- **Resultado esperado:** si respondieron "sí" a varias, el **MCP propio** (storage + RAG + versionado) es el camino.

---

## Cierre — Tu compromiso de la semana ⭐

Antes de irte, escribí:

1. **Un caso real** de tu trabajo que vas a resolver con Claude esta semana.
2. **Qué nivel** te toca (1 a 4) y cuál sería tu **próximo paso**.
3. **Una tarea repetida** que podría convertirse en plugin/skill o en conocimiento común.

> La adopción no se gana con un gran plan, sino con una **primera victoria concreta**.

---

## Anexo — Buenas prácticas transversales

- **Verificá** lo importante: Claude acelera, vos decidís.
- **No subas datos sensibles** a lugares que no correspondan; cuidá la privacidad.
- **Sé específico:** contexto + objetivo + formato.
- **Iterá:** si no sale a la primera, corregí en la conversación.
- **Curá:** en conocimiento común, menos y mejor (hay tope de storage).
