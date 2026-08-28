---
topic: Arquitecturas multi-agente para perfiles de gestión, el medio de comunicación entre agentes, y la doctrina de autonomía con supervisión
language: Español
sources:
  - talk: ia-para-equipos
    date: 2026-08-28
    contributed: El mapa de cinco arquitecturas (con la coreografía de pizarrón), el principio del medio de comunicación, el canal entre IAs de proveedores distintos, las tareas programadas que hablan con el workspace, la distinción multi-agente individual vs colaborativo y la doctrina de empezar simple.
last_updated: 2026-08-28
---

# Arquitecturas multi-agente y autonomía

Cómo se enseña multi-agente a un perfil de gestión sin jerga: por arquitecturas dibujables, con el medio de comunicación como concepto central y la autonomía dosificada.

## El mapa de arquitecturas (de lo simple a lo custom)

1. **Un solo agente** — Claude/ChatGPT con conectores.
2. **Supervisor con subagentes** — una IA reparte trabajo interno y consolida (los subagentes son aislados, se comunican solo con su principal, y son efímeros: entregan su resumen y desaparecen). Ejemplo de primera mano: Talksmith arma un deck con un agente central que delinea el contenido en un `.md` y luego un subagente por diapositiva y por diagrama.
3. **Network** — agentes que se comunican libremente: atractiva en demos, caótica e inestable en producción.
4. **Custom** — la arquitectura mínima que resuelve la necesidad.
5. **Faro Enterprise** — la custom del curso: duplas humano+IA (cada una con sus tareas programadas) comunicándose por un workspace compartido.

Didáctica que funcionó: revelar las arquitecturas de a una e ir dibujando cada una en el pizarrón, instanciando en vivo las que se pueden (la investigación profunda para subagentes; la network se dibuja y se descarta con honestidad).

## El medio de comunicación

Dos agentes no se hablan por el aire: necesitan un lugar compartido donde leer y escribir. En una misma computadora, una **carpeta común**; entre personas distintas, un **almacenamiento en la nube** que los conecte (OpuLens u otra herramienta equivalente). El patrón concreto: un documento **Canal del equipo** con encargos y respuestas firmados, más el ritual de apertura (cada IA lee el canal y la actividad reciente al arrancar: "¿hay algo para mí?").

![Dos IAs de proveedores distintos coordinándose por el canal](images/s6-1-1-canal-entre-ias.png)

**Multi-agente individual** (tu IA + sus subagentes: varios agentes, una persona) contra **multi-agente colaborativo** (el agente de una persona se comunica con el de otra, o los agentes de una misma persona comparten conocimiento entre proveedores). Lo asincrónico por documentos es lo más común, seguro y trazable. Las tareas programadas corren **desde la IA de cada usuario** (nunca son un ente independiente contra el workspace) y sus reportes quedan en el mismo historial auditable.

![El sistema colaborativo completo](images/s6-5-1-sistema-multiagente.png)

## Autonomía, con supervisión

- La autonomía total sin supervisión no es el objetivo: difícil de hacer funcionar, cara de arreglar.
- La red de seguridad es el versionado: lo que un agente rompe, se revierte.
- La dosis justa: tareas programadas con alcance acotado y revisión humana.
- Se gana de a poco: evoluciona el sistema bajo supervisión mientras la gente construye expertise.
- **Empezar simple**: toda arquitectura avanzada se construye sobre una simple y robusta, complejizada a demanda y de forma justificada; diseñar de entrada la arquitectura impactante es un error.

## References

- [`../../talks/ia-para-equipos/final.md`](../../talks/ia-para-equipos/final.md). Sección "Sumando múltiples agentes a nuestro equipo" (láminas, quizzes de repaso de subagentes y notas de pizarrón).
- [`../../missions/Enterprise/mission.md`](../../missions/Enterprise/mission.md). Faro Enterprise instanciada: los 7 milestones que la construyen en clase.
