---
source_file: atlas-org-setup.md
source_type: article
ingested_at: 2026-08-27
---

# Atlas — Functional Setup

## Provenance
- Original location: `research/articles/atlas-org-setup.md`
- Format: markdown
- Author / source (if known): documento de setup del facilitador para la misión de Paperclip (`missions/Paperclip/atlas-org-setup.md`)
- Date of original (if known): sin fecha explícita; describe la company `f820a4ff` de la instancia

## Key claims

- **Qué es Atlas.** Vende insumos de perforación de pozos petroleros. Opera en español, enfocada en el sector de petróleo y gas argentino — específicamente **Vaca Muerta**. Corre como workspace autenticado y gobernado por board, prefijo de issues **ACMA**; los agentes nuevos requieren aprobación del board.
- **Su goal operativo actual** es el posicionamiento orgánico de marca vía contenido técnico: rankear a Atlas como referencia técnica para las búsquedas que hacen los compradores de oilfield (ingenieros de perforación, compras, operadores), y convertir eso en tráfico orgánico calificado.
- **Dos humanos** en Atlas: **Austral Admin** (owner — instance admin / dueño del board, crea la org y los agentes, autoridad máxima) y **Content Reviewer** (operator — **la compuerta humana de sign-off**, aprueba o rechaza cada brief, cada draft y cada pedido de publicación).
- **Los agentes son todos IA, corriendo sobre DeepSeek.** El organigrama de agentes reporta hacia arriba a un agente CEO, que despliega a los líderes funcionales.
- **Funciones por agente:** CEO fija dirección y levanta agentes funcionales nuevos. CMO es dueño del marketing punta a punta (audiencia, posicionamiento, dirección editorial, mix de canales, metas de crecimiento, análisis competitivo) y **delega la producción — no escribe**. Blog Content Manager es dueño de la estrategia de contenido del blog, la creación, el calendario editorial, y de embarcar los posts vía el pipeline de publicación. CLO cubre riesgo legal, revisión de contratos, cumplimiento regulatorio y gobierno corporativo del negocio de insumos. Director of Institutional Relations cubre asuntos gubernamentales del sector argentino de petróleo y gas. Relacionista Institucional (terminated) era el rol previo de lobby/advocacy, reemplazado por el Director.
- **Cómo fluye el trabajo (el pipeline del blog).** Marketing es la línea de producción activa. Un pedido se convierte en **un ticket** que lleva el trabajo punta a punta a través de **tres compuertas aprobadas por humanos**: (1) el CMO convierte el pedido en un ticket de delegación y se lo entrega al Blog Content Manager; (2) el Blog Content Manager produce dos documentos vivos sobre ese ticket — **concept brief** → *gate 1*, y **full draft** → *gate 2*, ambos aprobados por el Content Reviewer; (3) **revisión final y publicación** → *gate 3*, donde la aprobación del Content Reviewer **es** la autorización de publicar: el post sale en vivo y el ticket cierra.
- **El ticket queda asignado al Blog Content Manager todo el camino**; cada aprobación humana simplemente lo despierta para la fase siguiente.
- **Qué produjo efectivamente.** Los dos proyectos activos son **Onboarding** y **«Aumentar el reconocimiento de marca»**. Trabajo entregado y cerrado: blogs sobre transparencia en la cadena de suministro de Vaca Muerta y sobre el ángulo de corrupción gubernamental; blogs sobre certificaciones **IRAM / API / ISO** en Argentina y las certificaciones como llave de acceso a Vaca Muerta; un **análisis de riesgo mensual** y un **plan editorial Q3** que prioriza contenido a partir de él; y el levantamiento del agente de **Enterprise Lobby / relaciones institucionales**.

## Definitions and terminology

- **Board-governed workspace** — los agentes nuevos requieren aprobación del board para existir.
- **Compuerta humana (human-approved gate)** — punto del pipeline donde el operator humano aprueba o rechaza antes de que el trabajo siga.
- **Documento vivo** — brief y draft viven como documentos sobre el ticket, con revisiones, no como adjuntos.

## Evidence and examples

Organigrama verbatim de la fuente:

```
CEO  (strategy / top of agent chain)
├── CMO — Chief Marketing Officer
│     └── Blog Content Manager
├── CLO — Chief Legal Officer
├── Director of Institutional Relations   (active)
└── Relacionista Institucional            (terminated — superseded by the Director role)
```

## Inconsistencies / open questions

- **El organigrama de esta fuente está desactualizado contra la instancia viva.** Lista *Director of Institutional Relations* como `active`; en la captura del 2026-08-27 ese agente está **terminated** y el rol vigente es el **DRI** (*Director de Relaciones Institucionales*), que la fuente no menciona. Hubo dos iteraciones del rol, no una. Ver `atlas-instancia-viva.md.md`.
- **Dice que los agentes corren sobre DeepSeek**; la instancia registra `adapter_type = codex_local` en los siete. Son dos capas distintas (el adapter es el programa, DeepSeek el modelo detrás vía OpenRouter) y no se contradicen, pero la fuente no lo distingue.
- **Le atribuye al Blog Content Manager la estrategia de contenido y el calendario editorial**; su `capabilities` vigente en la base dice explícitamente lo contrario. Ver `atlas-instancia-viva.md.md`.
- **Describe tres compuertas y omite las del CMO** — la elección de ángulo por el board y el chequeo legal bloqueante con el CLO no aparecen. El procedimiento real del CMO tiene esas etapas antes de que arranquen las tres. Ver `cmo-blog-request-procedure.md.md`. Una lámina que se base sólo en esta fuente subcuenta las compuertas.
- Los proyectos «Onboarding» y «Aumentar el reconocimiento de marca» no se verificaron contra la instancia (la captura del 2026-08-27 leyó `companies`, `agents` y `goals`, no `projects`).

## Images / diagrams

Ninguna.

## Raw / preserved excerpts

Sobre el pipeline, verbatim:

> Marketing is the active production line. A request becomes **one ticket** that carries the work end-to-end through three human-approved gates […] The ticket stays assigned to the Blog Content Manager the whole way; each human approval simply wakes it to the next phase.

Cierre de la fuente, verbatim:

> **In short:** Atlas is a Spanish-language oilfield-supply company whose AI staff is organized like a real company — a CEO over marketing, legal, and government-affairs functions — with a human operator acting as the editorial approver on a gated content pipeline, currently focused on SEO-driven technical blogging for the Vaca Muerta market.
