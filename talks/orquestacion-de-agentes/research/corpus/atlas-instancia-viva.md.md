---
source_file: atlas-instancia-viva.md
source_type: article
ingested_at: 2026-08-27
---

# Atlas en Paperclip — captura de la instancia viva (2026-08-27)

## Provenance
- Original location: `research/articles/atlas-instancia-viva.md`
- Format: markdown (volcado de base de datos)
- Author / source (if known): captura directa de la base embebida de la instancia de Paperclip del presenter (tablas `companies`, `agents`, `goals`)
- Date of original (if known): 2026-08-27

## Key claims

- La instancia corre **Paperclip 2026.824.0**, self-hosted en la máquina del presenter. Dos companies: **Acme** (`8d537c0a`, archived) y **Atlas** (`f820a4ff`, active). Atlas es la única activa.
- Atlas vende **insumos de perforación de pozos petroleros**, opera en español, enfocada en **Vaca Muerta**. Prefijo de issues **ACMA**; los agentes nuevos requieren aprobación del board.
- Atlas tiene **siete filas** en `agents`: cinco activos (`idle`) y dos `terminated`.
- Los cinco activos y sus líneas de reporte: **CEO** (sin jefe) → **CMO** (`role=cmo`), **CLO**, **DRI** cuelgan del CEO; **Blog Content Manager** cuelga del **CMO**.
- Los dos `terminated` — *Relacionista Institucional* y *Director of Institutional Relations* — son versiones anteriores del mismo rol de relaciones institucionales, reemplazadas por el **DRI**. Terminar un agente **no lo borra**: la fila sigue en la base, fuera de circulación.
- **Los siete agentes usan el mismo adapter, `codex_local`.** El organigrama no está mezclando runtimes en esta instancia.
- El campo **`capabilities` es la descripción de puesto** y **persiste en cada corrida** del agente — no se reescribe por tarea.
- El **CEO tiene `capabilities` vacío**: es el único puesto del organigrama que no está escrito.
- Atlas tiene **una escalera de goals de dos niveles**: un goal `company` («Mejorar el posicionamiento orgánico…», `479877bf`, activo desde 2026-06-25) con **tres sub-goals** `level=task` colgando de él — *Cobertura* (planned), *Tráfico* (planned) y ***Anticipación regulatoria*** (`f7ad82d6`, **active**, creado 2026-08-26).
- El goal del DRI cuelga del goal de compañía: el agente nuevo **no queda suelto**, su objetivo se justifica contra el objetivo del negocio.
- **Dos humanos** están en el board de Atlas con funciones separadas: `austral-admin@example.com` (owner / instance admin) toca la **estructura**; `content-reviewer@example.com` (operator) es la **compuerta** que aprueba brief, draft y publicación.

## Definitions and terminology

- **`capabilities`** — el campo de texto plano que define el comportamiento del agente. Es la descripción de puesto; persiste entre corridas.
- **`reports_to`** — la línea de reporte, una columna real de la tabla `agents`. Es lo que hace que el organigrama sea un árbol y no una lista.
- **`role`** — etiqueta del puesto (`ceo`, `cmo`, `general`). Sólo CEO y CMO tienen rol tipado; el resto es `general`, incluso el CLO y el DRI, que son cargos de nivel C.
- **`adapter_type`** — el puente hacia el programa que ejecuta al agente. Acá, `codex_local` en los siete.
- **`terminated`** — estado terminal de un agente. Sale de circulación pero la fila persiste.
- **Escalera de goals** — un goal de nivel `task` con `parent_id` apuntando a un goal `company`.

## Evidence and examples

Organigrama de los cinco activos, verbatim de la captura:

```
CEO
├── CMO ──── Blog Content Manager
├── CLO
└── DRI
```

Tabla de agentes (verbatim):

| Agente | Título | `role` | `reports_to` | Estado | Adapter |
|---|---|---|---|---|---|
| CEO | — | `ceo` | — | idle | `codex_local` |
| CMO | Chief Marketing Officer | `cmo` | CEO | idle | `codex_local` |
| Blog Content Manager | Blog Content Manager | `general` | CMO | idle | `codex_local` |
| CLO | Chief Legal Officer | `general` | CEO | idle | `codex_local` |
| DRI | Director de Relaciones Institucionales | `general` | CEO | idle | `codex_local` |
| Relacionista Institucional | Relacionista Institucional | `general` | CEO | terminated | `codex_local` |
| Director of Institutional Relations | Director of Institutional Relations | `general` | CEO | terminated | `codex_local` |

Goals, con la escalera:

- `company` / active — «Mejorar el posicionamiento orgánico de la empresa publicando contenido técnico en el blog que rankee para las búsquedas que hacen los compradores del sector oilfield.» (`479877bf`, 2026-06-25)
  - `task` / planned — «Cobertura: rankear para el set correcto de búsquedas.» *Medido por:* N.º de keywords objetivo en top 10 (y cuántas en top 3), % del backlog de temas prioritarios ya cubierto.
  - `task` / planned — «Tráfico: convertir esa cobertura en visitas calificadas.» *Medido por:* tráfico orgánico mensual, clics desde Search Console, engagement.
  - `task` / **active** — «Anticipación regulatoria» (`f7ad82d6`, 2026-08-26). *Mide:* cobertura semanal sin gaps, riesgos materiales detectados antes del impacto comercial, y tiempo entre detección y publicación.

## Inconsistencies / open questions

- **El `capabilities` del Blog Content Manager está corrupto en la base.** Quedó guardado como una sintaxis de link markdown mal formada, que arrastra una versión anterior del texto dentro del rótulo: `[Owns blog content strategy, creation, and editorial calendar…](<Responsible solely for publishing the company's blog content…>)`. El texto vigente es el del paréntesis. Es un artefacto de edición, no dos puestos.
- **Dos definiciones distintas del alcance del Blog Content Manager conviven en la misma fila.** La vieja dice que es dueño de estrategia, creación y calendario editorial; la nueva dice explícitamente lo contrario («Does not own content strategy, writing, or the editorial calendar» — solo publica drafts aprobados). El procedimiento real que corre el agente (ver `cmo-blog-request-procedure.md.md` y `blog-content-manager-procedure.md.md`) le hace **escribir** el brief y el draft, así que la descripción vigente subestima lo que el agente efectivamente hace.
- **El CEO no tiene `capabilities`.** No está claro si es intencional (el CEO no corre) o un puesto sin escribir.
- **`role` está tipado sólo para CEO y CMO.** CLO y DRI son `general`. No surge de la captura si el tipado hace algo funcional o es decorativo.
- **La captura no incluye heartbeats ni presupuestos.** El `capabilities` del DRI declara un heartbeat semanal, pero la cadencia configurada y los budgets no se consultaron. Verificar antes de afirmar en lámina.
- **Los dos roles `terminated` se solapan casi por completo** con el DRI vigente. La captura no dice por qué se rehízo dos veces.

## Images / diagrams

Ninguna. La fuente es un volcado de base de datos.

## Raw / preserved excerpts

`capabilities` del **CMO**, verbatim:

> Owns end-to-end marketing strategy: audience definition, positioning, editorial direction, channel mix, growth targets, brand consistency, and competitive analysis. Delegates content production to the Blog Content Manager.

`capabilities` del **Blog Content Manager**, verbatim (texto vigente, extraído del campo corrupto):

> Responsible solely for publishing the company's blog content — taking approved blog drafts and shipping them live via the publishing pipeline. Does not own content strategy, writing, or the editorial calendar.

`capabilities` del **CLO**, verbatim:

> Owns legal risk, contract review, regulatory compliance, and corporate governance for Atlas's oil well drilling supply business

`capabilities` del **DRI**, verbatim:

> Vigilancia regulatoria de Atlas. Corre un heartbeat semanal que investiga desarrollos regulatorios argentinos relevantes para la perforación en Vaca Muerta (RIGI, régimen hidrocarburífero, compliance ambiental, certificaciones), evalúa su materialidad comercial con nivel de riesgo, y ante riesgo material abre una nota de riesgo y delega un blog al CMO. Sin riesgo material, documenta "sin acción". Contenido técnico y factual, nunca militancia política; temas de corrupción o transparencia requieren revisión obligatoria del CLO. No escribe ni publica contenido.

`capabilities` del **Relacionista Institucional** (terminated), verbatim:

> Gestiona relaciones institucionales y actividades de lobby: investiga procesos legislativos, desarrolla estrategias de advocacy, mapea stakeholders, y prepara position papers. Requiere aprobacion del board (gate legal) antes de ejecutar acciones externas.

`capabilities` del **Director of Institutional Relations** (terminated), verbatim:

> Owns government affairs and institutional relations for Atlas in Argentina's oil & gas sector: regulatory monitoring, stakeholder engagement, and institutional positioning with Argentine government bodies and industry associations.

Regla de las dos cuentas humanas, verbatim de la captura:

> El organigrama se toca con admin; el trabajo del día a día, con content reviewer.
