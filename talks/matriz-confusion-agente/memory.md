# memory.md — matriz-confusion-agente

**Current step:** 8 — Learnings complete
**Topic:** La matriz de confusión adentro del agente — lectura adicional de la Clase 4
**Folder:** talks/matriz-confusion-agente/
**Started:** 2026-08-11

---

## Talk briefing

El presenter trajo el deck terminado de la lectura adicional (`Lectura adicional Clase 4: La matriz de confusión adentro del agente`, 14 slides) y pidió migrarlo con el mismo proceso que la Clase 4: «Hagamos ahora la migracion de una nueva presentacion. Sigamos el mismo proceso.»

Encuadre heredado de la Clase 4, aplicado sin volver a preguntar:

- El deck es **fuente**, no molde: redraft desde cero.
- **Estructura fija, contenido libre**, sin cambios mayores, cantidad de slides similar.
- Carpeta: `matriz-confusion-agente`.

Diferencia clave con la Clase 4: esto es **material de lectura para la plataforma**, no se dicta. El lector está solo. Eso gobierna el registro, las Speaker notes y la decisión de reveal.

---

## 2026-08-11 — Steps 1 a 3 (Frame, Collect, Corpus)
- Status: complete
- Asks log:
  - 2026-08-11 — "Nombre de carpeta: matriz-confusion-agente, ¿confirmás?" → sin objeción; se procedió.
- What was decided: Talk nuevo. El pptx entra como fuente única. Un registro de corpus lossless con las 14 slides, la anatomía repetida de las cuatro láminas de módulo, las 4 notas del orador verbatim, 13 frases-ancla y 5 candidatos a diagrama.
- Key inputs: `research/articles/lectura-matriz-confusion.pptx` (14 slides, 1 imagen: el logo)
- Files created/modified: árbol del Talk, `research/corpus/lectura-matriz-confusion.pptx.md`
- Pending open questions: el deck original no cita ninguna fuente.

## 2026-08-11 — Step 4 (Draft)
- Status: complete
- What was decided: Modo B. 3 secciones (Qué se mide · Dónde se mide · Cómo se lee) más Conclusions, 13 láminas de contenido, 5 diagramas ASCII. El Composer corrió a `scope=full` y devolvió 3 blockers, 8 majors y 4 minors.
- Key inputs: corpus, `config/profile.md`, `config/learnings.md` (7 reglas), `principles.md`, `talksmith:desrobotizar`
- Files created/modified: `draft.md`
- Correcciones del Composer aplicadas: gloss de jailbreak / toxicidad / fuga de datos en el módulo 3; atribución del 60 %/95 % en lámina y en la tesis; borrado de tres afirmaciones que el corpus no sostiene (la de los logs de invocación quedó archivada en Cut material); reconciliación de las 5 decisiones de la cadena contra los 4 módulos, resuelta con un diagrama nuevo que marca cuál queda sin módulo propio; gloss de RAG y chunk movida a 2.1 para devolverle a 2.3 la anatomía de cuatro bloques; rótulo «Módulo N de 4» restituido en las cuatro láminas; Speaker notes reescritas de cara al lector en vez de al editor; diagrama nuevo del eje precision-recall en 3.2; bullets de 1.3 y 3.1 recortados a la consecuencia; fórmula de transformación quitada del Claim; em-dashes y rótulos de párrafo corregidos.
- Descartado del punch-list: «Es la métrica que le mostrás al jefe» — el Composer lo marcó como no sostenido por el corpus, pero está verbatim en la slide 2 del deck original.
- Pending open questions: 3, en `# Open questions`.

## 2026-08-11 — Step 6 (Polish)
- Status: complete
- What was decided: `final.md` derivado. 5 diagramas renderizados a SVG con companion PNG.
- Files created/modified: `final.md`, `images/*.svg` (5), `images/*.png` (5), `images/*.ascii` (5), `images/.critique/*`
- Detalle: las cinco críticas ciegas se despacharon desde el orquestador. Una limpia en la primera pasada; cuatro con un defecto cada una, todos corregidos y limpios en la re-crítica: gris apagado que se lavaba sobre el panel (cuadrantes), conector punteado que no llegaba a la caja (mapeo), «PRECISION» sin acento (precision y recall), y una objeción de prosa extra en el eje que se descartó porque esas coletillas están en el ASCII fuente, o sea son etiquetas del diagrama.
- Nota preventiva: los cinco renders se pidieron explícitamente sin prosa horneada, aplicando el learning que salió de `agent-fundamentals`. Ninguno la trajo.

## 2026-08-11 — Step 7 (Render)
- Status: complete
- What was decided: render `html-strict`. 18 slides: portada + 3 divisoras de sección + 13 de contenido + 1 divisora de cierre.
- Files created/modified: `output/slide-model.json`, `output/html/index.html` (520 KB), tarjeta en el `index.html` de la raíz
- Defecto encontrado en la verificación visual y corregido: las láminas renderizaban **vacías al abrir**, porque el reveal progresivo de Reveal.js oculta las tarjetas hasta que se avanza. Para material de lectura eso está mal: nadie clickea. Se agregó `<!-- reveal: together -->` a las 13 láminas de contenido; `fragment fade-up` pasó de 32 a 0.
- Segundo arreglo: la divisora de cierre decía «Conclusions» en inglés dentro de un deck en español. Renombrada a «Cierre».
- Auditorías del modelo: `degenerate_enum`, `field_coverage` e `image_coverage` en ok.

## 2026-08-11 — Step 8 (Learnings)
- Status: complete
- What was decided: sin promociones nuevas. Las dos reglas promovidas ese mismo día desde `agent-fundamentals` ya se aplicaron preventivamente acá (verificación de cifras y prosa fuera del SVG). La promoción a `knowledge-library/` de este Talk queda para cuando la lectura se publique, porque su contenido se solapa por completo con `metricas-y-evals-de-agentes`, que ya cubre la matriz de confusión desde la Clase 4.
- Pending open questions: 3, en `# Open questions` del draft. La que gatilla trabajo es la falta de fuente para «el contexto sucio es uno de los motores conocidos de la alucinación».
