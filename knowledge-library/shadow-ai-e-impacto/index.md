---
topic: Shadow AI e impacto de filtraciones — estadísticas verificadas, tipos de daño y responsabilidad
language: Español
sources:
  - talk: seguridad-governance-ai
    date: 2026-07-06
    contributed: Cifras IBM 2025 y LayerX verificadas contra fuentes primarias (con la corrección del 83%→63%), tipología de daños, modos de falla, la respuesta gerencial al shadow AI y respuesta a incidentes.
  - talk: agent-fundamentals
    date: 2026-08-11
    contributed: La "economía del shadow AI" medida por el MIT NANDA (40 % de empresas con suscripción oficial contra más del 90 % de empresas cuyos empleados usan herramientas personales), con el matiz de que ese uso individual funciona donde la adopción institucional falla.
last_updated: 2026-08-11
---

# Shadow AI e impacto de filtraciones

## Qué es el shadow AI

**Shadow AI**: empleados usando herramientas de IA **no autorizadas** con datos de la empresa. Es invisible — nadie lo reporta, no deja registro donde vos mirás. El nombre "shadow" no es por malicia: es porque no se ve. Está pasando en cualquier organización ahora mismo, esté o no autorizado el uso de IA.

## Estadísticas verificadas (estado a julio 2026)

Verificadas contra fuentes primarias en el benchmark del Talk de origen — reutilizables con confianza:

- ✅ Costo promedio global de una filtración de datos: **USD 4,44 millones** (bajó 9% desde 4,88M en 2024) — *IBM Cost of a Data Breach 2025*.
- ✅ En EE. UU.: **USD 10,22 millones** — récord histórico (IBM 2025).
- ✅ Una brecha con **shadow AI** cuesta **+USD 670.000** extra en promedio (promedio USD 4,63M) — IBM 2025.
- ✅ **97%** de las brechas relacionadas con IA ocurrieron en organizaciones **sin controles de acceso de IA adecuados** (IBM 2025).
- ✅ **63%** de las organizaciones estudiadas **sin política de gobernanza de IA** (o aún en desarrollo) — IBM/Ponemon 2025, n=600.
- ✅ ~**18%** de los empleados enterprise pega datos en herramientas GenAI; **más de la mitad** de esos pegados incluye información corporativa — LayerX (vía eSecurityPlanet).

⚠️ **Cifra corregida — no reutilizar**: "83% sin controles básicos" (síntesis de Kiteworks) **no pudo verificarse** contra el informe primario de IBM 2025; se reemplazó por el 63% verificado. Otras cifras de la agenda original sin verificación primaria: "20% de organizaciones con filtración vinculada a shadow AI", "65% más PII / 40% más IP comprometida" — verificar antes de fijar en lámina.

Regla editorial que dejó el Talk: **cada estadística en lámina lleva su fuente visible en forma corta.**

## La economía del shadow AI (MIT NANDA, julio 2025)

Segunda fuente primaria sobre el mismo fenómeno, y la que mejor muestra su escala:

- Solo el **40 %** de las empresas dice haber comprado una suscripción oficial a un LLM, mientras que trabajadores de **más del 90 %** de las empresas encuestadas reportan uso regular de herramientas personales de IA para tareas de trabajo. Cita textual: *«In fact, almost every single person used an LLM in some form for their work.»*
- El informe lo llama **shadow AI economy** y lo define como empleados usando suscripciones personales para automatizar partes de su trabajo, «a menudo sin conocimiento ni aprobación de IT». Es la misma definición de esta página, con datos.
- Detalle que agrega textura: muchos usuarios de shadow AI reportan usar el modelo varias veces por día, todos los días, mientras las iniciativas oficiales de sus empresas siguen estancadas en piloto.
- Dato del mismo informe que se lee igual desde el otro lado: más del **40 %** de los trabajadores del conocimiento usa herramientas de IA por su cuenta.

**Metodología y límites:** 52 entrevistas estructuradas a organizaciones, 153 líderes encuestados en cuatro conferencias de industria y más de 300 iniciativas públicas analizadas, período enero a junio de 2025. La propia fuente advierte que sus cifras son «direccionalmente correctas, basadas en entrevistas individuales y no en reportes oficiales de las empresas», y que la muestra puede no representar a todos los segmentos ni regiones. Además el informe lo produjo Project NANDA, que construye infraestructura de agentes, así que su recomendación apunta a su propio proyecto.

**El giro que aporta esta fuente y que la lectura de seguridad no debería perder:** el uso individual funciona donde la adopción institucional fracasa. Las mismas personas que esquivan la herramienta autorizada obtienen valor de la que eligieron. El informe registra el argumento de un abogado sobre una herramienta especializada de USD 50.000 contra un chat genérico: *«Our purchased AI tool provided rigid summaries with limited customization options. With ChatGPT, I can guide the conversation and iterate until I get exactly what I need.»*

Eso refuerza la jugada del manager que ya está más abajo en esta página, y le agrega una condición: **proveer una herramienta autorizada no alcanza si es peor que la que la gente ya usa.** El camino seguro tiene que ser también el bueno. Detalle del panorama completo de adopción y retorno en [`../adopcion-retorno-y-fracaso-de-la-ia/index.md`](../adopcion-retorno-y-fracaso-de-la-ia/index.md).

## Los 4 tipos de daño de una filtración

| Daño | Ejemplo |
|---|---|
| 💰 **Financiero** | Costo directo del incidente, multas |
| ⚖️ **Legal / regulatorio** | Incumplimiento GDPR/HIPAA, demandas |
| 📉 **Reputacional** | El más duradero: confianza de clientes |
| ⚙️ **Operativo** | Frenar herramientas, rehacer procesos |

**No es un problema de IT — es un problema de negocio.** El caso Samsung materializó el operativo y el reputacional sin multa ni robo probado: no hace falta que el daño financiero se materialice para que sea caro.

## Modos de falla concretos

1. Datos sensibles pegados en una **herramienta de consumo** que entrena con lo ingresado.
2. Un documento generado que **filtra datos de otro cliente** (que el modelo vio antes, o pegados antes en una cuenta compartida).
3. Un **agente con permisos amplios** ejecutando una acción no deseada (mail, borrado, carpeta expuesta).
4. **Credenciales o claves de API** pegadas en un prompt — quedan en el historial.

Escenario de facilitación (2 min): *"un miembro de tu equipo pega la lista completa de clientes en un chatbot gratuito para 'ordenarla'. Contame qué acaba de pasar — legal, financiera y reputacionalmente."*

## ¿Quién es responsable?

**La organización — y muchas veces el manager que autorizó o toleró el uso. No el proveedor.** Los términos del proveedor casi siempre se desligan de responsabilidad por lo que ingresás. ***"La IA lo hizo" no es una defensa legal ni profesional.*** Este único punto reencuadra cualquier charla sobre el tema: de curiosidad a responsabilidad.

## Consumo vs. enterprise — "la diferencia que más importa"

| Pregunta | Gratis / personal | Business / enterprise |
|---|---|---|
| ¿Entrenan con tus datos? | Normalmente **sí** | Normalmente **no** |
| ¿Cuánto retienen? | Indefinido / poco claro | Definido por contrato |
| ¿Hay contrato (DPA)? | **No** | **Sí** |

La misma marca puede ser gobernable o no según el plan — la pregunta no es "¿qué herramienta?" sino "¿qué plan y con qué contrato?". Confirmado como "la diferencia que más importa" también en fuentes 2026. Matiz importante (mito frecuente): el tier enterprise resuelve retención y entrenamiento, **no la gobernanza** — ni el shadow AI en cuentas personales, ni los conectores mal permisionados, ni la verificación de salidas. **La herramienta no reemplaza la gobernanza.**

## La jugada del manager

- ❌ **Prohibir no funciona**: la gente esquiva las prohibiciones y el uso se vuelve más invisible (Samsung prohibió — y tuvo que construir una IA interna).
- ✅ **Proveer una herramienta autorizada** — con contrato, con controles.
- 🎯 **Hacer que el camino seguro sea el fácil.** Es diseño de incentivos, no policía.

Paso siguiente natural: una **Política de Uso Aceptable de IA (AUP)** de una página — qué está permitido, con qué datos, qué requiere revisión humana. "El artefacto más útil que un manager puede impulsar."

## Cuando algo sale mal: respuesta a incidentes (versión mínima para managers)

- Pegaste lo que no debías / un agente hizo lo que no debía → **avisá ya** (manager / seguridad / IT).
- **La velocidad es el control más barato**: da opciones (cortar acceso, pedir borrado, notificar a tiempo). El plazo existe: GDPR exige notificar brechas en **72 horas** — no podés notificar lo que nadie reportó.
- El manager marca el tono: **quien reporta un error propio no se castiga.** Si reportar da miedo, los incidentes se entierran y se descubren tarde y mal.

## Imágenes

- `talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf/images/exhibit-p08-shadow-ai-economy.png`. Las dos barras del informe: empresas con suscripción comprada (40 %) contra empleados que usan LLMs con regularidad (90 %).

## References

- [`../../talks/seguridad-governance-ai/research/corpus/benchmark-programas-similares-2026-07-06.md.md`](../../talks/seguridad-governance-ai/research/corpus/benchmark-programas-similares-2026-07-06.md.md) — verificación de cifras contra fuentes primarias (incl. corrección 83%→63%).
- [`../../talks/seguridad-governance-ai/research/corpus/security-ai-managers-agenda.md.md`](../../talks/seguridad-governance-ai/research/corpus/security-ai-managers-agenda.md.md) — tipología de daños, modos de falla, rendición de cuentas, jugada del manager, guion del bloque de impacto.
- [`../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md`](../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md). §3.3 «Shadow AI economy» verbatim, el exhibit de la pg. 8 (40 % contra 90 %) y las limitaciones declaradas del estudio.
- IBM — Cost of a Data Breach Report 2025: https://www.ibm.com/reports/data-breach
- eSecurityPlanet — dato LayerX sobre pegado de datos en GenAI: https://www.esecurityplanet.com/news/shadow-ai-chatgpt-dlp/
