# Precarga de los workspaces de grupo (seeding)

Qué tiene que tener cargado cada instancia de OpuLens de grupo antes de la clase, y con qué directivas. Los textos viven en esta carpeta; se cargan vía las herramientas MCP (`create_document`) o por el script de aprovisionamiento.

## Documentos a precargar (por instancia de grupo)

| # | Título del documento | Contenido | Firma | Resumen de creación |
|---|---|---|---|---|
| 1 | `Pulso semanal - Mercado Atlas` | `pulso-semanal.md` | `Dirección de Atlas` | "Carga del pulso vigente de la mesa de inteligencia" |
| 2 | `Skill: auditar-pulso` | `auditar-pulso.md` | `Tobías Núñez` | "Subo mi procedimiento de control del pulso antes de irme" |

Notas:

- **La firma del documento 2 es el pasante.** El nombre ficticio propuesto es Tobías Núñez; si se cambia, mantenerlo consistente porque los alumnos lo descubren por la firma (Milestone 4: "un documento que ningún integrante del grupo creó").
- **El documento de bienvenida** que el aprovisionamiento ya crea se mantiene; no interferir.
- **No precargar** "Instrucciones de Faro", "Decisiones de Faro" ni el "Canal del equipo": los crean los alumnos (Milestones 1 y 5).
- **Timestamps:** ideal sembrar las instancias uno o más días antes de la clase, así el historial no muestra la skill del pasante creada el mismo viernes.
- **Los números del pulso** están verificados a mano: la variación de cada empresa sale de (cierre − apertura) / apertura. YPF −8,2% · Vista +3,8% · Tenaris +1,0%. El error del Milestone 3 invierte el signo de una de estas; el chequeo por cálculo tiene que cerrar antes del error y fallar después.

## Instancia extra (si se habilita el inter-grupos)

| Instancia | Documento | Firma | Contenido |
|---|---|---|---|
| Cartelera corporativa | `Cartelera de Atlas` | `Dirección de Atlas` | Reglas de publicación: cada área publica su pulso resumido con firma, deja pedidos a otras áreas y responde los que recibe. |

## Pendiente de producto (para distinguir instancias)

Si el Extra corre, cada alumno agrega dos conectores OpuLens (grupo + cartelera): el nombre e instructions que declara cada instancia deberían ser configurables para presentarse como "Atlas - Grupo N" y "Atlas - Cartelera".
