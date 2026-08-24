# Paperclip — README (lectura asistida, no verbatim)

_Source: <https://github.com/paperclipai/paperclip> (espejo: https://github.com/agencyenterprise/paperclip-ai)_
_ADVERTENCIA: este archivo NO es una captura verbatim. GitHub devolvió 403 al fetcher. El contenido de abajo proviene de una lectura asistida del README. Las frases entre comillas fueron reportadas como citas del README pero deben re-verificarse contra el repo antes de ir a una lámina._

## Qué es

Servidor Node.js con UI en React para orquestar equipos de agentes AI que operan un negocio.
Frase central del README: **"If OpenClaw is an employee, Paperclip is the company."**

## Conceptos centrales

- **Org chart / jerarquía** — los agentes tienen rol, título, línea de reporte y job description.
- **Missions and goals** — "Every task traces back to the company mission. Agents know what to do and why."
- **Tickets y estado persistente** — el trabajo es ticket-based con conversación hilada; las sesiones sobreviven al reboot. "Agents resume the same task context across heartbeats instead of restarting from scratch."
- **Budgets** — presupuesto mensual por agente. "When they hit the limit, they stop. No runaway costs."
- **Heartbeats y scheduling** — los agentes despiertan en un horario, revisan trabajo y actúan.
- **Governance / approvals** — el humano actúa como directorio: aprueba contrataciones, revierte estrategia, pausa o termina agentes. Los cambios son versionados y reversibles.
- **Audit trail** — cada conversación, decisión y tool call queda trazada de forma inmutable.

## Agentes soportados

"Any agent with a heartbeat": OpenClaw, Claude, Codex, Cursor, Bash, endpoints HTTP.
"If it can receive a heartbeat, it's hired." La plataforma es agent-agnostic — cada uno trae su propio agente y runtime.

## Arquitectura

- **Local** — un solo proceso Node.js con PostgreSQL embebido y storage local de archivos.
- **Producción** — apuntás a tu propio Postgres; deploy donde quieras.
- **Multi-company** — un deployment corre N compañías con aislamiento total de datos.

## Instalación

`npx paperclipai onboard --yes` · Requisitos: Node.js 20+, pnpm 9.15+.
Manual: clonar el repo, instalar deps, `pnpm dev` levanta la API en http://localhost:3100.

## Licencia

MIT © 2026 Paperclip. Codebase 96% TypeScript.
