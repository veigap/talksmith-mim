# Escenarios de adopción — empresas, personas y flujos

Material de apoyo para *"IA para Equipos de Trabajo: cómo trabajar con Claude"*.

Cinco organizaciones **ficticias**, cada una parada en un **nivel de adopción** distinto.
Para cada una: quién es, qué necesita (mapeado a los casos ①②③④), cómo está configurada
y un **flujo de uso paso a paso**. Sirve para que cada persona del público se reconozca en
alguna y entienda el "para qué", no solo el "qué".

> **Recordatorio de la taxonomía**
> ① Conocimiento común **interno** → Team Project · ② Conocimiento común **externo** → Web Search / curl ·
> ③ Trabajo **individual** sobre documentos → Cowork · ④ Trabajo **colaborativo** → conector GitHub / Notion / Box.

---

## Nivel 1 — Individual · "Estudio Contable Vega"

**Organización:** estudio contable chico, 4 personas.
**Persona:** **Marina**, contadora. No es técnica; vive en Excel y PDFs.
**Caso que resuelve:** ③ (trabajo individual sobre documentos).

**Setup:**
- Claude **Cowork** instalado en su notebook.
- Trabaja sobre una carpeta local con balances, recibos y normativa descargada.

**Flujo de uso — cierre mensual de un cliente:**
1. Marina abre Cowork apuntando a la carpeta del cliente.
2. Arrastra el extracto bancario en PDF y le pide: *"Conciliá estos movimientos contra el mayor que está en `mayor.xlsx`"*.
3. Claude marca diferencias y arma una tabla de pendientes.
4. Marina le pide un borrador de mail al cliente explicando los faltantes.
5. Revisa, ajusta dos cifras y lo envía.

**Límite que enfrenta:** todo vive en su máquina. Si su colega necesita lo mismo, hoy lo tiene
que rehacer por su cuenta — todavía no comparten nada. *(Eso lo resuelve el Nivel 2/3.)*

---

## Nivel 1+ — Individual con plugins · "Despacho Legal Ferro & Asociados"

**Organización:** estudio jurídico mediano.
**Persona:** **Tomás**, abogado junior.
**Caso que resuelve:** ③ + capacidades extra (plugins/skills de Cowork).

**Setup:**
- Cowork + un **plugin/skill** que arma escritos a partir de una plantilla del estudio.
- Carpeta local con jurisprudencia y modelos de contratos.

**Flujo de uso — primer borrador de una demanda:**
1. Tomás activa el skill "armar escrito" sobre la carpeta del caso.
2. Le pasa los hechos y el modelo base.
3. El skill produce el escrito con la estructura y el formato del estudio, sin que Tomás programe nada.
4. Tomás corrige el fondo jurídico y lo pasa al socio.

**Idea clave:** los **plugins/skills** convierten una tarea repetida del área en un flujo de un clic.
No reemplazan el criterio del abogado; le sacan de encima el armado mecánico.

---

## Nivel 2 — Conocimiento común · "Fundación Raíces" (ONG)

**Organización:** ONG de 25 personas, mucha rotación de voluntarios.
**Personas:** **Lucía** (coordinadora, crea el proyecto) · **Diego** (voluntario nuevo).
**Casos que resuelve:** ① (interno común) + ② (externo común).

**Setup:**
- Un **Team Project** llamado "Manual de la Fundación" creado por Lucía: protocolos,
  preguntas frecuentes, plantillas de comunicación.
- **Web Search** habilitado para consultar normativa de donaciones actualizada.

**Flujo de uso — onboarding de un voluntario:**
1. Diego entra al Team Project y pregunta: *"¿Cómo cargo una donación en especie?"*.
2. Claude responde con el protocolo interno (caso ①).
3. Diego pregunta por un cambio reciente en la ley de donaciones → Claude usa **Web Search** (caso ②) y aclara que conviene verificar la fuente.
4. Diego resuelve solo, sin interrumpir a nadie.

**Setup de gobierno (importante para no técnicos):**
- Solo **Lucía** (creadora) y el **admin del Team** pueden subir/editar archivos.
- "Editar" = borrar el archivo viejo y **resubir** la versión nueva a mano.
- El conocimiento del proyecto es de **poca variabilidad** (cambia poco) → ideal para manuales.

**Límite que enfrenta:** **tope de storage por proyecto.** Lucía cura: solo lo esencial entra al
proyecto, no todo el Drive de la Fundación.

---

## Nivel 2+ (combinación ③+①) · "Consultora Norte"

**Organización:** consultora de gestión, 12 personas.
**Persona:** **Sofía**, consultora.
**Caso que resuelve:** combinación **③ + ①** (trabajo individual sobre conocimiento común interno).

**Setup:**
- Un **Team Project** "Metodología Norte" (frameworks, plantillas de informe) vive en **Chat**.
- Sofía lo **importa a un chat de Cowork** junto con la carpeta local del cliente.

**Flujo de uso — informe para un cliente:**
1. Sofía abre un chat de Cowork con los documentos del cliente.
2. **Importa** el Team Project "Metodología Norte" (incluso podría importar varios proyectos a la vez).
3. Pide: *"Armá el diagnóstico siguiendo nuestra metodología, con los datos de este cliente"*.
4. Claude cruza el conocimiento común de la consultora con los documentos puntuales del cliente.

**Idea clave:** los Team Projects **viven en Chat**, no en Cowork (porque Cowork se para sobre
carpetas locales), **pero sí se pueden importar** a un chat de Cowork. Así se une lo común con lo individual.

---

## Nivel 3 — Colaboración · "Agencia Brío" (marketing)

**Organización:** agencia creativa, 18 personas, varios editan los mismos documentos.
**Personas:** **Paula** (content lead) · **Nico** (redactor) · **Caro** (cuentas).
**Caso que resuelve:** ④ (trabajo colaborativo sobre documentos).

**Setup:**
- Conector puente a **Notion** (planes de contenido en `.md` y tablas editables por todo el equipo).
- *Requisito:* **plan de equipo pago** de Notion.
- Para activos que no son `.md` (piezas, archivos varios), evalúan **GitHub** o **Box**.

**Flujo de uso — calendario de contenidos de un cliente:**
1. Paula abre el plan en Notion y le pide a Claude que proponga los posts del mes según el brief.
2. Claude escribe directamente en la tabla de Notion (caso ④).
3. Nico ajusta los copys; Caro deja comentarios desde su lado.
4. Como usan **conectores comunes**, no hace falta una integración por persona.

**Tradeoff que conocen:** con conectores comunes las ediciones **no quedan firmadas**
(no se sabe automáticamente quién cambió qué). *Workaround:* le piden a Claude que **firme**
cada cambio con el nombre del autor.

**Por qué Notion y no Drive:** Notion edita `.md` y tablas de forma estable; **Drive** hoy no
sirve para equipo (solo accede a la carpeta del creador, no a compartidas, sin RAG, inestable).

---

## Nivel 4 — A medida · "Logística Andes"

**Organización:** empresa de logística, 200 personas, documentación que cambia todo el tiempo.
**Personas:** **Equipo de Operaciones** (decenas de usuarios) · **Javier** (responsable de IT).
**Caso que resuelve:** todos los anteriores, pero **a escala y sin los límites** de Team/conectores.

**Setup:**
- Un **MCP propio** construido por Javier: servicio de **storage** dedicado + **RAG**
  (búsqueda inteligente dentro de los documentos) + **versionado colaborativo**.
- Toda la operación consulta y edita contra ese MCP desde Claude.

**Flujo de uso — actualización de un procedimiento operativo:**
1. Un supervisor pide: *"Actualizá el procedimiento de carga peligrosa con la nueva normativa"*.
2. Claude busca con **RAG** el procedimiento exacto (sin tragarse todos los archivos).
3. Propone el cambio; el MCP guarda una **nueva versión** con autor y fecha.
4. El resto del equipo ve la versión vigente al instante.

**Por qué es la "solución superadora":** resuelve de una los tres dolores previos —
el **tope de storage** de Team, las **firmas** de los conectores comunes y la **falta de RAG** de Drive.
Construible en poco tiempo.

---

## Mapa rápido: ¿en qué nivel está tu equipo?

| Si tu equipo… | Estás en | Próximo paso |
|---|---|---|
| Trabaja cada uno por su lado con sus archivos | Nivel 1 (Cowork) | Curar un conocimiento común → Team Project |
| Quiere un "manual único" que todos consulten | Nivel 2 (Team + Web) | Sumar combinación ③+① en Cowork |
| Necesita editar los mismos documentos entre varios | Nivel 3 (conectores) | Elegir GitHub / Notion / Box según el tipo de archivo |
| Tiene mucha documentación que cambia seguido | Nivel 4 (MCP propio) | Diseñar el MCP con storage + RAG + versionado |

> No hace falta saltar al Nivel 4. Cada nivel ya genera valor; se avanza cuando el anterior queda corto.
