---
source_type: live-system-capture
captured_at: 2026-08-27
system: Paperclip 2026.824.0 — instancia self-hosted en el host del presenter
company: Atlas (f820a4ff-367a-4fd5-9623-470581e99ee4)
method: consulta directa a la base de datos embebida de la instancia (tablas `companies`, `agents`, `goals`)
---

# Atlas en Paperclip — captura de la instancia viva (2026-08-27)

Volcado de la instancia de Paperclip que corre en la máquina del presenter, tomado el 2026-08-27.
No es documentación de producto ni un ejemplo: son las filas reales de las tablas de la instancia
que la clase va a tener abierta durante la misión.

## Companies

| Company | id | Estado | Creada |
|---|---|---|---|
| Acme | `8d537c0a` | archived | 2026-06-23 |
| Atlas | `f820a4ff` | active | 2026-06-25 |

Atlas es la única compañía activa. Vende insumos de perforación de pozos petroleros, opera en
español y está enfocada en Vaca Muerta. Prefijo de issues: **ACMA**. Los agentes nuevos requieren
aprobación del board.

## Agentes de Atlas

| Agente | Título | `role` | `reports_to` | Estado | Adapter |
|---|---|---|---|---|---|
| CEO | — | `ceo` | — | idle | `codex_local` |
| CMO | Chief Marketing Officer | `cmo` | CEO | idle | `codex_local` |
| Blog Content Manager | Blog Content Manager | `general` | CMO | idle | `codex_local` |
| CLO | Chief Legal Officer | `general` | CEO | idle | `codex_local` |
| DRI | Director de Relaciones Institucionales | `general` | CEO | idle | `codex_local` |
| Relacionista Institucional | Relacionista Institucional | `general` | CEO | **terminated** | `codex_local` |
| Director of Institutional Relations | Director of Institutional Relations | `general` | CEO | **terminated** | `codex_local` |

Los dos `terminated` son versiones anteriores del rol de relaciones institucionales, reemplazadas
por el **DRI**. Siguen en la base: terminar un agente no lo borra, lo saca de circulación.

Organigrama de los cinco activos:

```
CEO
├── CMO ──── Blog Content Manager
├── CLO
└── DRI
```

## `capabilities` verbatim de cada agente

El campo `capabilities` es la descripción de puesto, y persiste en cada corrida del agente — no se
vuelve a escribir por tarea.

**CEO** (idle) — campo vacío. Fija dirección y abre roles nuevos; el puesto no está escrito.

**CMO** (idle)

> Owns end-to-end marketing strategy: audience definition, positioning, editorial direction,
> channel mix, growth targets, brand consistency, and competitive analysis. Delegates content
> production to the Blog Content Manager.

**Blog Content Manager** (idle)

> Responsible solely for publishing the company's blog content — taking approved blog drafts and
> shipping them live via the publishing pipeline. Does not own content strategy, writing, or the
> editorial calendar.

*(El campo quedó guardado con una sintaxis de link de markdown mal formada, que arrastra un texto
anterior — "Owns blog content strategy, creation, and editorial calendar…" — dentro del rótulo.
El texto vigente es el citado arriba.)*

**CLO** (idle)

> Owns legal risk, contract review, regulatory compliance, and corporate governance for Atlas's
> oil well drilling supply business

**DRI** (idle)

> Vigilancia regulatoria de Atlas. Corre un heartbeat semanal que investiga desarrollos
> regulatorios argentinos relevantes para la perforación en Vaca Muerta (RIGI, régimen
> hidrocarburífero, compliance ambiental, certificaciones), evalúa su materialidad comercial con
> nivel de riesgo, y ante riesgo material abre una nota de riesgo y delega un blog al CMO. Sin
> riesgo material, documenta "sin acción". Contenido técnico y factual, nunca militancia política;
> temas de corrupción o transparencia requieren revisión obligatoria del CLO. No escribe ni
> publica contenido.

**Relacionista Institucional** (terminated)

> Gestiona relaciones institucionales y actividades de lobby: investiga procesos legislativos,
> desarrolla estrategias de advocacy, mapea stakeholders, y prepara position papers. Requiere
> aprobacion del board (gate legal) antes de ejecutar acciones externas.

**Director of Institutional Relations** (terminated)

> Owns government affairs and institutional relations for Atlas in Argentina's oil & gas sector:
> regulatory monitoring, stakeholder engagement, and institutional positioning with Argentine
> government bodies and industry associations.

## Goals

Escalera de goals de Atlas — un goal de compañía con tres sub-goals colgando de él:

- **[Atlas] company / active** — «Mejorar el posicionamiento orgánico de la empresa publicando
  contenido técnico en el blog que rankee para las búsquedas que hacen los compradores del sector
  oilfield.» (`479877bf`, creado 2026-06-25)
  - **task / planned** — «Cobertura: rankear para el set correcto de búsquedas.»
    *Medido por:* N.º de keywords objetivo en top 10 (y cuántas en top 3), % del backlog de temas
    prioritarios ya cubierto con contenido publicado.
  - **task / planned** — «Tráfico: convertir esa cobertura en visitas calificadas.»
    *Medido por:* tráfico orgánico mensual al blog, clics desde Search Console, y engagement como
    señal de que es el visitante correcto.
  - **task / active** — «Anticipación regulatoria» (`f7ad82d6`, creado 2026-08-26). Detectar
    cambios regulatorios relevantes para la perforación en Vaca Muerta y la cadena de insumos de
    Atlas antes de que impacten al negocio, evaluar su materialidad comercial y convertir los
    materiales en contenido técnico oportuno. *Mide:* cobertura semanal sin gaps, riesgos
    materiales detectados antes del impacto comercial, y tiempo entre detección y publicación.

El goal del DRI («Anticipación regulatoria») cuelga del goal de compañía. Es la escalera: el
agente nuevo no queda suelto, su objetivo se justifica contra el objetivo del negocio.

- **[Acme] company / active** — «We are a marketing company specialized on branding.» (compañía
  archivada; queda como resto de la instancia anterior)

## Humanos en el board de Atlas

| Cuenta | Rol | Qué hace |
|---|---|---|
| `austral-admin@example.com` | Owner / instance admin | Toca la estructura: crea la compañía, los agentes, los goals y los proyectos. |
| `content-reviewer@example.com` | Operator | Es la compuerta: crea y sigue los tickets, y aprueba o rechaza cada brief, cada draft y cada publicación. |

La regla de la instancia: **el organigrama se toca con admin; el trabajo del día a día, con
content reviewer.** Los dos humanos son parte del organigrama, no espectadores.
