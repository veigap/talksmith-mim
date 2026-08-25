# Talksmith — reporte de bugs observados

**Versión auditada:** `0.85.0` (`/root/.claude/plugins/synced/talksmith/.claude-plugin/plugin.json`)
**Última verificación:** 2026-08-25, sobre `talks/orquestacion-de-agentes` (43 láminas).

> Archivo vivo. Los bugs verificados como arreglados se borran de acá y quedan como una línea en
> el historial del final. Los bugs nuevos se agregan arriba, con causa raíz en el código,
> reproducción mínima e impacto medido.

---

## Abiertos

*Ninguno al 2026-08-25.*

---

## Observado, pero NO es un bug del plugin

- **El crítico ciego de clasificación no corrió aislado.** En el render de este Talk, el paso REVIEW
  no pudo despachar subagentes `slide-classifier-critic` independientes y se degradó a una
  re-caminata del catálogo en el mismo contexto. Es una limitación de profundidad de despacho del
  entorno, no del plugin — pero vale saber que las 41 confirmaciones de clasificación son menos
  independientes de lo que el diseño pretende. La única revocación que produjo (lámina 44 →
  `pros-cons`) sí es válida.
- **`build_index.py` no pisa el `index.html` curado a mano** del root: escribe su versión generada
  en `talksmith-index.html`. Comportamiento correcto y deseable; se anota para confirmar que es
  intencional y no una regresión.

---

## Historial de verificación

- **0.85.0** (2026-08-25) — `strip_feedback.py` destruía `# Cut material` (`_HR` anclado a columna 0
  no cortaba ante un `---` indentado, así que el barrido de un `### Presenter feedback` archivado se
  comía el registro siguiente). **Arreglado y verificado**: `_HR` ahora tolera indentación y un
  bullet más superficial que el heading también cierra el registro. Corrido contra el `draft.md`
  real de 43 láminas — censo de `Cut material` intacto (20 bullets de nivel 0, 9 `---` indentados,
  19 láminas + 1 sección archivadas, 19+19+19 campos, 0 Presenter feedback) y `sha1` del bloque
  idéntico al `survivor_sha1` que las cuatro reparaciones manuales producían a mano
  (`5cb912ef100844b552381b5d27c550af3f5da695`). Step 6 ya no necesita reparación.
- **0.85.0** (2026-08-25) — `polish_ascii.py gc` podía correr antes de `cleanup` y ver todos los
  diagramas vivos como huérfanos. **Arreglado y verificado**: `cmd_gc` ahora trata una fence
  ```` ```ascii ```` viva como prueba de que `cleanup` no corrió y sale con error nombrando los
  bloques, en vez de responder desde datos que no puede confiar.
- **0.84.1** (2026-08-24) — la lámina sólo-imagen desperdiciaba media pantalla por un `:has()`
  anidado que los browsers descartaban. Arreglado con la clase `bodyless` en `_macros.j2` + `theme.css`.
