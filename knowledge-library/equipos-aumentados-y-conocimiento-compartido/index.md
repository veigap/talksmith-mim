---
topic: Equipos aumentados y conocimiento compartido, por qué el uso personal de IA no escala al equipo, qué herramientas existen y qué pide un repositorio común
language: Español
sources:
  - talk: ia-para-equipos
    date: 2026-08-28
    contributed: Los cinco escenarios que rompen el uso personal, las necesidades destiladas, el estado 2026 de los Projects de Claude y ChatGPT, la tabla de herramientas con la lectura de incentivos, el repositorio independiente con compartir selectivo, las distinciones conocimiento/procedimientos y estático/dinámico, la gramática colaboradores-versiones-firmas y el puente Git/GitHub.
last_updated: 2026-08-28
---

# Equipos aumentados y conocimiento compartido

Todo lo que una persona construye con IA (proyectos, memoria, habilidades, tareas programadas, Cowork sobre carpetas) es potencia **personal**: vive en una cuenta, un disco y una herramienta. El salto al equipo no es un feature más; es un cambio de infraestructura.

## Los cinco escenarios que rompen el uso personal

1. **Editar un archivo con un colega.** El único canal es pasarlo por fuera (WhatsApp, Drive); cada modificación exige el ciclo pasar → copiar → editar → renombrar → devolver, los nombres se degradan (`v2_REVISADO`, `v3_FINAL`) y no queda trazabilidad. El costo por vuelta ronda los 10-15 minutos de fricción pura; compuesto, más de una semana laboral al año por archivo compartido.
2. **Revertir, o seguir desde otro dispositivo.** Sin historial, la reversión es arqueología de copias; la carpeta local ata el trabajo a una máquina.
3. **Compartir la memoria, el conocimiento o una habilidad.** El andamiaje que hace útil a la IA está soldado a una cuenta: la memoria no se exporta, las instrucciones se copian a mano, una skill se manda como archivo suelto.
4. **Cambiar de proveedor de IA.** Cada pieza está en el formato de un proveedor; la mudanza es artesanal. El nombre del costo es lock-in.
5. **Todo depende de una persona.** El caso límite, protagonizado por un colega humano: si se va, el conocimiento se va con él.

![El bucle de pasarse un archivo con un colega](images/s2-1-1-bucle-archivo-colega.png)

## Las necesidades, y el estado de las herramientas (2026)

De los escenarios se destilan cinco necesidades: **versiones y reversión**, **autoría por acción**, **convergencia en un documento**, **cualquier dispositivo**, **cross-AI**. Contra ellas:

- **Claude Projects** (doc jul 2026): RAG en planes pagos (hasta 10x) y permisos ver/editar en Team/Enterprise. **ChatGPT Projects** (oct 2025+): compartir en todos los planes con acceso chat/editar; los chats compartidos se ramifican ("branched, not collaborated on synchronously"). Ambos resuelven el conocimiento **estático**; ninguno versiona work-product por documento, ninguno firma por acción, ambos son silos de proveedor.
- **GitHub** cumple todo el estándar (es el estándar) con costo alto de configuración y aprendizaje para no técnicos. **Notion**: solo `.md`, plan pago, funcionalidades limitadas. **Box**: nicho legal, caro y lento, no pensado para comunicar IAs. **Drive**: versiona a medias según el archivo, autoría parcial, muy lento e inestable para equipos.
- **La lectura de incentivos:** a cada proveedor de IA le conviene que nada de esto se comparta fuera de su plataforma, porque lo portable facilita la fuga de usuarios. La solución no va a venir de ellos.

## La solución superadora: un repositorio independiente

Un repositorio de conocimiento, archivos y funcionalidades que no está encerrado en tu IA ni tu dispositivo. Cada persona tiene su repositorio propio y **decide qué comparte** con el equipo (compartir selectivo: consideración de seguridad); lo compartido converge en el repositorio del equipo, donde colegas humanos y artificiales trabajan sobre el mismo conocimiento.

![Repositorios personales que comparten selectivamente hacia el del equipo](images/s4-1-1-repositorio-equipo.png)

**Qué entra:** conocimiento (lo que el equipo sabe: estático de referencia o dinámico de trabajo vivo), archivos (evidencia inmutable) y procedimientos (lo que el equipo hace) — con el puente clave: **un procedimiento escrito también es conocimiento**, viaja entre personas, dispositivos e IAs.

**La gramática** viene de los equipos de software: **colaboradores** identificados con permiso de escritura, **versiones** (el historial de Google Docs elevado a todo el conocimiento), **firmas** por edición con resumen legible. Git la implementa hace décadas y GitHub/GitLab la corren en internet; cumplen todo, pero están pensados para perfiles muy técnicos. Lo que un equipo de negocio necesita es la misma metodología operada chateando con la IA (ver [`../opulens-workspace-compartido/index.md`](../opulens-workspace-compartido/index.md)).

## References

- [`../../talks/ia-para-equipos/final.md`](../../talks/ia-para-equipos/final.md). El deck completo "Equipos aumentados: colegas humanos, colegas artificiales" (58 láminas), con las notas de orador y las láminas de interacción.
- [`../../talks/ia-para-equipos/research/corpus/claude-projects-docs.web.md`](../../talks/ia-para-equipos/research/corpus/claude-projects-docs.web.md) y [`../../talks/ia-para-equipos/research/corpus/chatgpt-projects-docs.web.md`](../../talks/ia-para-equipos/research/corpus/chatgpt-projects-docs.web.md). Las docs oficiales 2026 con los hallazgos de RAG, permisos y branching.
- [`../../talks/ia-para-equipos/research/corpus/niveles-adopcion-claude-teams.md.md`](../../talks/ia-para-equipos/research/corpus/niveles-adopcion-claude-teams.md.md). El material de junio 2026 (taxonomía de 4 casos y niveles de adopción), antecedente directo de esta clase.
