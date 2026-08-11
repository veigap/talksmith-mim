---
topic: Adopción, retorno y fracaso de la IA en empresas, las cifras verificadas contra fuente primaria y las que hay que dejar de citar
language: Español
sources:
  - talk: agent-fundamentals
    date: 2026-08-11
    contributed: Las siete fuentes primarias ingestadas y verificadas (MIT NANDA, Gartner, McKinsey, modelcontextprotocol.io, Anthropic MCP/AAIF, Anthropic Economic Index, GitHub AutoGPT), las seis correcciones de cifras que circulaban mal en el deck original, las cinco causas del fracaso, qué hacen los que sí capturan valor y el filtro de delegabilidad.
  - talk: intro-curso-mim
    date: 2026-08-11
    contributed: Bain Pathfinder 2026 (brecha objetivo-resultado, workflow debt, barrera de datos, financiamiento circular), Zapier 2026 (adopción y presupuesto) y Microsoft Work Trend Index 2026 (la paradoja de la transformación).
last_updated: 2026-08-11
---

# Adopción, retorno y fracaso de la IA en empresas

Bloque de evidencia del curso. Todo lo que sigue está contrastado contra la fuente primaria, con unidad, fecha y muestra. La sección final lista las cifras que el material original tenía mal y cómo quedaron: ese registro existe para que el error no vuelva.

Temas vecinos: la definición de agente en [`../que-es-un-agente-y-niveles-de-autonomia/index.md`](../que-es-un-agente-y-niveles-de-autonomia/index.md); cómo se mide un agente en [`../metricas-y-evals-de-agentes/index.md`](../metricas-y-evals-de-agentes/index.md); el shadow AI y el costo de las filtraciones en [`../shadow-ai-e-impacto/index.md`](../shadow-ai-e-impacto/index.md).

## La cifra ancla: el 95 %

**«95 % de las organizaciones no obtiene retorno medible»**, sobre una inversión empresarial de **USD 30–40 mil millones** en IA generativa.

- Fuente: **MIT · Project NANDA**, *The GenAI Divide: State of AI in Business 2025*. Portada de **julio de 2025** (el PDF se creó el 14 de julio de 2025). Período de investigación: enero a junio de 2025.
- Cita textual del resumen ejecutivo: *«Despite $30–40 billion in enterprise investment into GenAI, this report uncovers a surprising result in that 95% of organizations are getting zero return.»*
- **Metodología, con los tres números correctos:** 52 entrevistas estructuradas a organizaciones, 153 líderes senior encuestados y más de 300 iniciativas públicas analizadas. Los encuestados se juntaron en cuatro conferencias de industria, o sea una muestra de conveniencia, no un panel probabilístico.
- **Advertencia de la propia fuente**, que conviene decir en voz alta al citarla: *«These figures are directionally accurate based on individual interviews rather than official company reporting.»*
- La unidad se mueve dentro del propio informe: el titular dice *organizaciones*; el §3.2 aplica el mismo 95 % a *herramientas empresariales a medida que llegan a producción*; y el complemento aparece como *«5% of integrated AI pilots»*. La formulación segura para lámina es **«de las organizaciones»**.
- El embudo que hay detrás (exhibit pg. 6): herramientas de propósito general 80 % investigadas / 50 % piloteadas / 40 % implementadas; herramientas embebidas o específicas 60 % / 20 % / **5 %**.

**Conflicto de interés declarable:** el informe lo produjo Project NANDA, que construye infraestructura de agentes (MCP, A2A, NANDA) y lo recomienda en sus conclusiones. El hallazgo del 95 % apunta al producto de sus propios autores. Si la clase lo presenta como auditoría neutral, corresponde marcarlo.

## Las otras cifras del panorama

| Cifra | Qué dice exactamente | Fuente, fecha y muestra |
|---|---|---|
| **39 %** | Reporta algún impacto en EBIT atribuible a IA, y la mayoría de ese grupo lo ubica **por debajo del 5 %** del EBIT | McKinsey / QuantumBlack, *The State of AI*, 5 de noviembre de 2025. n = 1.993 en 105 países, campo 25 jun al 29 jul 2025 |
| **88 %** | Usa IA en al menos una función de negocio (era 78 % el año anterior); solo cerca de **un tercio** escaló | McKinsey, ídem |
| **62 %** | Experimenta con agentes o los está escalando (39 % experimenta + 23 % escala). No más del 10 % escala agentes en una función individual | McKinsey, ídem |
| **~6 %** | Son *AI high performers*, definidos por atribuir 5 % o más del EBIT a la IA | McKinsey, ídem |
| **+40 %** | De los proyectos de IA agéntica se cancelará antes de fines de **2027**, por costos crecientes, valor de negocio poco claro y controles de riesgo insuficientes | Gartner, comunicado del **25 de junio de 2025**. Es un pronóstico de analista: el comunicado **no publica muestra ni método** |
| **~130** | Proveedores agénticos reales, de los miles que se presentan como tales | Gartner, ídem. *«only about 130 of the thousands of agentic AI vendors are real»* |
| **15 % / 33 %** | Al menos 15 % de las decisiones cotidianas de trabajo tomadas de forma autónoma **para 2028** (desde 0 % en 2024), y 33 % de las aplicaciones empresariales con IA agéntica para 2028 (desde menos de 1 % en 2024) | Gartner, ídem. Disponible y sin usar en el deck |
| **37 % contra ~40 %** | 37 % apuntó a reducir costos entre 11 % y 20 %; cerca del 40 % **de quienes midieron** aterrizó en la franja de 0 % a 10 % | Bain, *Automation and AI Pathfinder Survey 2026*, n = 951 empresas globales |
| **90 %** | De esas mismas empresas está aumentando otra vez su presupuesto de IA | Bain, ídem |
| **41 %** | Cita acceso e integración de datos como la barrera número uno, por encima de compliance, presupuesto, habilidades y apoyo ejecutivo | Bain, ídem |
| **44 %** | Financia la próxima ola con ahorros de programas de automatización anteriores, que ya vinieron por debajo del objetivo | Bain, ídem |
| **72 % / 84 %** | 72 % usa o está probando agentes; 84 % dice que es probable o seguro que aumente su inversión en los próximos 12 meses | Zapier, encuesta Centiment, 23 al 27 oct 2025, n = 525, C-suite de EE. UU. en empresas de 1.000+ empleados |

**Cuidado con el 44 % de Bain:** el artículo usa ese valor para dos cosas distintas (el 44 % que financia con ahorros previos, y el 44 % de las empresas que **sí** cumplieron y citan datos como barrera, contra 40 % de las que no). Nunca mezclarlas en una lámina.

**Cuidado con el 40 % de Bain:** la afirmación precisa es «cerca del 40 % **de quienes midieron resultados**», no de las 951. El artículo nunca dice qué proporción midió, así que el número absoluto detrás es desconocido.

## Por qué las cifras de adopción no coinciden entre sí

Cuatro estudios dicen responder la misma pregunta y dan 31 %, 51 %, 70 % y 80 %. «Tener un agente en producción» puede ser un piloto con cinco usuarios o un proceso crítico sin supervisión, y los proveedores tienen incentivo a definirlo ancho.

**Regla de criterio, lo único que se lleva el aula:** la pregunta útil no es de dónde salió el número, es qué contaron exactamente. Sirve para cualquier informe de mercado del resto del año.

## Las cinco causas del fracaso

Ninguna es técnica, y ese es el punto.

1. **«Usemos IA», y nadie dijo para qué.** El proyecto se enunció como «implementar IA en el área» en vez de «bajar de 40 a 10 horas el reporte del cierre». Si el proyecto se llama «Proyecto IA», ya arrancó mal.
2. **Nadie definió la métrica.** Se justificó con entusiasmo, apuntado a una tarea que nadie había medido antes.
3. **Nadie era dueño.** Sin un responsable con nombre de si funcionaba o no.
4. **El flujo de trabajo quedó igual.** Se puso IA encima del proceso viejo en lugar de rediseñar el proceso.
5. **Fragilidad ante la excepción.** Anda en el caso típico y se rompe en el borde, que es donde vive el trabajo real.

Respaldo por fuente: el MIT NANDA ubica la barrera central en el **aprendizaje** y no en infraestructura, regulación, presupuesto o talento (*«Most GenAI systems do not retain feedback, adapt to context, or improve over time»*), y su ranking de barreras al escalado pone la resistencia a adoptar herramientas nuevas por encima de la calidad del modelo. Gartner nombra costos crecientes, valor poco claro y controles de riesgo insuficientes. Bain agrega el **workflow debt**, su propio término: los traspasos innecesarios, las aprobaciones redundantes y los parches incrustados que vuelven un proceso más lento y caro de lo necesario. *«AI doesn't fix workflow debt; it locks it in, speeds it up, and makes it vastly more expensive to unwind.»*

## Qué hacen los que sí capturan valor

- **Rediseñan el flujo de trabajo.** Es el predictor más fuerte de impacto en EBIT. Los *high performers* de McKinsey tienen casi el triple de probabilidad de reportar rediseño fundamental del flujo, señalado como «una de las contribuciones más fuertes a lograr impacto de negocio significativo». Es también el hallazgo más ignorado, porque obliga a tocar el proceso antes que la tecnología y eso cuesta político.
- **Empiezan por el back office aburrido.** Los mejores retornos documentados están en soporte, revisión documental y procesos internos, lejos de las demos que se muestran al directorio. El MIT NANDA cuantifica el sesgo contrario: cerca de la mitad del presupuesto de GenAI va a ventas y marketing (el mismo informe dice 70 % en un párrafo y 50 % en otros tres; el 70 % parece un error de tipeo, pero la fuente se contradice a sí misma).
- **Compran antes que construir.** En la muestra del MIT NANDA, las alianzas externas con herramientas personalizadas llegaron a despliegue cerca del 67 % de las veces, contra 33 % de las construcciones internas. La propia fuente advierte que la correlación no prueba causalidad y puede reflejar capacidades organizacionales.
- **Nombran un responsable antes de arrancar.** Bain lo plantea como la pregunta que el área de sistemas no puede contestar por el CEO: quién es personalmente responsable cuando un agente toma una decisión equivocada con consecuencias en producción. Hoy la gobernanza está repartida en partes casi iguales entre IT, funciones de negocio y equipos centrales, sin dueño claro.
- **Miden a nivel empresa, no a nivel programa.** Un programa optimiza lo que se le pidió medir, casi siempre costo y horas ahorradas.

## El filtro de delegabilidad

Cuatro preguntas para decidir si una tarea se le puede delegar a un agente, con lo que significa cada «no»:

| Pregunta | Si la respuesta es no |
|---|---|
| ¿Es de alto volumen? | No justifica el costo |
| ¿El criterio de éxito es claro y verificable? | No se va a poder medir, y sin métrica se cancela |
| ¿Entra y sale texto? | Suma integración |
| ¿El error es reversible y barato? | Aprobación humana obligatoria |

Tres desenlaces posibles: **delegable ya**, **delegable si se rediseña el proceso** (el más común y el menos escuchado) y **no delegable todavía**. Cada «no» es una alerta, no un freno. La segunda pregunta es la que manda: si no se puede escribir qué significa «bien» para esa tarea, el resto no importa, porque el proyecto se cancela por falta de evidencia aunque el agente funcione.

## Agent washing

Gartner define **agent washing** como el rebautizo de productos existentes (asistentes de IA, RPA y chatbots) sin capacidades agénticas sustantivas, y estima en unos 130 los proveedores agénticos reales de entre miles. La taxonomía que la misma fuente recomienda como regla de decisión: **agentes** cuando hacen falta decisiones, **automatización** para flujos rutinarios, **asistentes** para búsqueda simple. Las tres preguntas que hacen caer el disfraz están en [`../que-es-un-agente-y-niveles-de-autonomia/index.md`](../que-es-un-agente-y-niveles-de-autonomia/index.md).

## La brecha organizacional (Microsoft Work Trend Index 2026)

Los factores organizacionales (cultura, apoyo del jefe, prácticas de talento) explican **más del doble** del impacto reportado de la IA que los factores individuales (67 % contra 32 %, importancia por permutación en random forest, validada contra tres familias de modelos). Base: señales de productividad de Microsoft 365 más una encuesta a 20.000 trabajadores que usan IA en 10 países, campo del 18 de febrero al 20 de abril de 2026, por Edelman Data x Intelligence.

La **paradoja de la transformación** que nombra el informe: las personas están listas y las organizaciones no. Solo 26 % dice que su liderazgo está clara y consistentemente alineado sobre IA; 65 % teme quedarse atrás si no se adapta rápido, y 45 % dice que se siente más seguro enfocarse en los objetivos actuales que rediseñar el trabajo. Solo 13 % dice que se lo premia por reinventar aunque no cumpla resultados.

## Correcciones registradas (2026-08-11)

Seis cifras del material original quedaron corregidas al ingestar las fuentes primarias. Se dejan las dos versiones a propósito.

| Lo que decía el deck | Lo que dice la fuente | Fuente |
|---|---|---|
| «150 entrevistas a ejecutivos, 350 empleados encuestados, 300 despliegues públicos» | **52** entrevistas a organizaciones, **153** líderes encuestados, 300+ iniciativas públicas | MIT NANDA, pgs. 2 y 24. El deck inflaba la base de entrevistas unas 3 veces y la de encuesta unas 2,3, y además cruzaba cuál era cuál |
| «MIT Media Lab · Project NANDA» | **MIT NANDA / Project NANDA**. La atribución a Media Lab no aparece en ninguna parte del PDF | MIT NANDA, portada y §8.1 |
| «agosto 2025» | **Julio de 2025** en portada (agosto es cuando el informe se viralizó en prensa) | MIT NANDA, portada |
| «95 % de los pilotos» | **95 % de las organizaciones**. El informe usa la unidad de forma laxa, así que la lámina toma la formulación del titular | MIT NANDA, resumen ejecutivo |
| «Gartner, jun 2025 · 3.400 organizaciones» como base del 40 % | El comunicado **no da muestra para el 40 %**. Los 3.412 que sí figuran son **asistentes a un webinar** de enero de 2025 y miden postura de inversión (19 % significativa / 42 % conservadora / 8 % nula / 31 % expectante), no cancelaciones | Gartner, comunicado del 25-06-2025. Doble error: unidad equivocada y claim equivocado |
| «~97 M de descargas y +5.800 servidores, mar 2026» | **97 M+ de descargas mensuales de SDK** y **más de 10.000 servidores MCP públicos activos**, ambos fechados **nov-dic 2025** | Anthropic, post del 9 de diciembre de 2025. Detalle completo en [`../mcp-y-estandares-abiertos/index.md`](../mcp-y-estandares-abiertos/index.md) |

**Sin resolver:** el **31 % atribuido a S&P Global / McKinsey** en la tabla de adopción no se pudo verificar. La edición de McKinsey capturada reporta 88 % de uso en al menos una función y cerca de un tercio en fase de escalado, y ninguno de los dos da 31 %. Hay que confirmar de qué informe salió o reemplazar la fila.

**Cifras que circulan y no existen:** aggregators atribuyen a un supuesto *«McKinsey Global AI Survey 2026»* y a un *«Bain Agentic AI Benchmark 2026»* números precisos (6,4 horas ahorradas por semana, reducción de costo por tarea de 9x a 66x, repagos de 4,1 / 6,7 / 9,3 meses). Ninguno de los dos estudios existe en mckinsey.com ni en bain.com. El estudio real de Bain se llama **Automation and AI Pathfinder Survey 2026, n = 951**.

**Limitación de trazabilidad:** tres capturas (Gartner, McKinsey, GitHub) no tienen `original.html` porque el fetcher directo fue rechazado. Las citas son de alta confianza y no verificables byte a byte desde el repo; re-chequearlas exige volver a la URL.

## Regla editorial que dejó el bloque

Cada estadística en lámina lleva su fuente visible en forma corta, con edición y fecha. Cuando una cifra viene de una previsión de analista y no de una medición, se presenta como previsión.

## Imágenes

- `talks/agent-fundamentals/images/s3-7-1-filtro-de-delegabilidad.png`. Las cuatro preguntas y los tres desenlaces.
- `talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf/images/exhibit-p06-pilot-to-production-chasm.png`. El embudo investigación-piloto-producción, donde el 95 % vive como gráfico.
- `talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf/images/exhibit-p11-barriers-to-scaling.png`. Las barreras al escalado, con la resistencia a adoptar por encima de la calidad del modelo.
- `talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf/images/page-01-cover.png`. La portada, que prueba «MIT NANDA» y «July 2025».

## References

- [`../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md`](../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md). Informe completo transcripto, con metodología verbatim, las inconsistencias internas (50 % contra 70 %, 2 de 8 contra 7 de 9) y las limitaciones declaradas.
- [`../../talks/agent-fundamentals/research/corpus/gartner-agentic-ai-cancelaciones.web.md`](../../talks/agent-fundamentals/research/corpus/gartner-agentic-ai-cancelaciones.web.md). Comunicado completo, incluida la encuesta de enero 2025 y las previsiones a 2028.
- [`../../talks/agent-fundamentals/research/corpus/mckinsey-state-of-ai.web.md`](../../talks/agent-fundamentals/research/corpus/mckinsey-state-of-ai.web.md). Transcripción en español del artículo; la fuente original está en inglés, así que las frases no se citan como textuales.
- [`../../talks/intro-curso-mim/research/corpus/bain-ai-budget-returns-2026.web.md`](../../talks/intro-curso-mim/research/corpus/bain-ai-budget-returns-2026.web.md). Brief completo, las tres «verdades incómodas» y la advertencia sobre cifras fabricadas.
- [`../../talks/intro-curso-mim/research/corpus/zapier-agentic-ai-adoption-survey-2026.web.md`](../../talks/intro-curso-mim/research/corpus/zapier-agentic-ai-adoption-survey-2026.web.md). Metodología completa y la tensión entre «usando o probando» y «desplegado y operando».
- [`../../talks/intro-curso-mim/research/corpus/microsoft-work-trend-index-2026.web.md`](../../talks/intro-curso-mim/research/corpus/microsoft-work-trend-index-2026.web.md). Factores organizacionales, paradoja de la transformación y perfil de los *Frontier Professionals*.
- MIT NANDA, *The GenAI Divide*: https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf
- Gartner: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- McKinsey: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai
- Bain: https://www.bain.com/insights/your-ai-budget-is-growing-your-returns-arent-heres-why/
