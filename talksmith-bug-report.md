# Talksmith — reporte de bugs observados

**Versión auditada:** `0.84.1` (`/root/.claude/plugins/synced/talksmith/.claude-plugin/plugin.json`)
**Contexto:** tercera corrida de Step 6 (Polish) + Step 7 (Render `html-strict`) sobre `talks/orquestacion-de-agentes` (43 láminas).
**Fecha:** 2026-08-24

---

## 1. `strip_feedback.py` destruye `# Cut material` — VIVO en 0.84.1

**Severidad:** alta. Pérdida de contenido silenciosa en cada Polish.
**Archivo:** `skills/feedback-cycle/strip_feedback.py`, línea **36**.
**Estado:** reproducido en 0.84.1. No aparece en el CHANGELOG; el fix de 0.84.1 es otro (ver §3).

### Causa raíz

Tres regex deciden dónde termina un bloque de feedback. Dos toleran indentación y una no:

```python
_H3_FEEDBACK = re.compile(r"^\s{0,3}#{3}\s+Presenter feedback\s*:?\s*$", re.I)  # tolera indent
_HEADING     = re.compile(r"^\s{0,3}#{1,6}\s")                                  # tolera indent
_HR          = re.compile(r"^-{3,}\s*$")                                        # NO tolera indent  <-- bug
```

El barrido del bloque H3 (línea 70) corta sólo con `_HEADING` o `_HR`:

```python
while j < len(lines) and not (_HEADING.match(lines[j]) or _HR.match(lines[j])):
    j += 1
```

`# Cut material` archiva láminas cortadas **con todo indentado**, incluidos sus `### Presenter feedback`
y sus separadores `---`. El heading indentado sí matchea, así que el barrido arranca; pero el `---`
indentado **no** matchea, y un bullet de nivel 0 tampoco corta. Resultado: el barrido se come el
registro archivado siguiente entero.

Lo delator es que el propio docstring de la función (líneas 45–52) declara el contrato contrario:

> *"a heading or a `---` boundary ends it **no matter how it is indented**"*

El código no cumple lo que su docstring promete.

### Reproducción mínima

```markdown
# Cut material

- **Lámina 2.2** — cortada en la ronda 2.

  ### Content

  - Un punto.

  ### Presenter feedback

  - "sacar Cognition" [closed]

  ---

- **Lámina 2.4** — cortada en la ronda 2.

  ### Content

  - Otro punto.

  ---

- **Lámina 2.6** — cortada en la ronda 2.
```

`python3 strip_feedback.py t.md` → **3 bullets de nivel 0 quedan en 2**. La Lámina 2.4 desaparece
entera y los dos `### Content` quedan fusionados bajo un solo registro.

### Impacto medido en este Talk

| `Cut material` | Antes | Después del strip | Tras reparación manual |
|---|---|---|---|
| bullets de nivel 0 | 20 | **1** | 20 |
| `---` indentados | 9 | **0** | 9 |
| láminas archivadas | 19 | 19 | 19 |

19 de 20 descripciones de qué se cortó y por qué, borradas. Tercera corrida consecutiva con el mismo
daño y la misma reparación a mano.

### Fix propuesto (una línea)

```python
_HR = re.compile(r"^\s{0,3}-{3,}\s*$")
```

Verificado: con ese cambio la reproducción de arriba conserva los 3 bullets y borra únicamente el
bloque `### Presenter feedback`. Complemento recomendado: cortar también el barrido ante un dedent
a columna 0 (un bullet de nivel 0 después de contenido indentado es fin de registro).

### Test faltante

`tests/skills/feedback-cycle/test_strip_feedback.py` (143 líneas) no tiene **ningún** caso con
headings, `---` o bullets indentados. Por eso el bug pasa la suite. El caso de arriba sirve tal cual
como test de regresión.

---

## 2. `polish_ascii.py gc` es seguro sólo después de `cleanup` — y no se defiende

**Severidad:** media. No destruye por sí solo (pide `--apply`), pero la trampa está armada.
**Archivo:** `skills/polish-ascii/polish_ascii.py`, `cmd_gc` (línea 772).

`gc` calcula los huérfanos comparando los stems generados en `images/` contra las referencias de
imagen que encuentra en `final.md`. Pero **antes** del `cleanup` del Editor, `final.md` todavía tiene
los bloques ```` ```ascii ```` sin convertir: cero referencias de imagen. Entonces `gc` ve **todos**
los stems como no referenciados, incluidos los 7 vivos.

Con `--apply` en ese momento se borran los diagramas del deck. El orden correcto (cleanup → gc) no
está forzado por el código, sólo por disciplina del operador. El Diagram-Illustrator lo detectó y se
negó a correr `gc` por su cuenta — o sea que el riesgo es real y ya obligó a una decisión manual.

**Fix propuesto:** `gc` debería fallar (o al menos advertir fuerte) si `final.md` todavía contiene
fences ```` ```ascii ```` vivos — eso es prueba de que `cleanup` no corrió y el cálculo de referencias
no es confiable todavía.

---

## 3. Ya arreglado en 0.84.1 — confirmado en el código

El fix declarado en el CHANGELOG de 0.84.1 (la lámina sólo-imagen que desperdiciaba media pantalla
por un `:has()` anidado que los browsers descartaban) **está efectivamente en el código**:

- `skills/md-to-deck/templates/html/_macros.j2:64` — el macro renderiza el body, ve que salió vacío y
  lo declara con una clase `bodyless`.
- `skills/md-to-deck/templates/html/theme.css:132` — `.stage.d-split.bodyless{grid-template-columns:1fr}`

Ya no se pregunta en CSS con `:has()` anidado. La lámina `image-full` de este deck renderizó a ancho
completo.

---

## 4. Observado, pero NO son bugs del plugin

- **El crítico ciego de clasificación no corrió aislado.** En el render de este Talk, el paso REVIEW
  no pudo despachar subagentes `slide-classifier-critic` independientes y se degradó a una re-caminata
  del catálogo en el mismo contexto. Es una limitación de profundidad de despacho del entorno, no del
  plugin — pero vale saber que las 41 confirmaciones de clasificación son menos independientes de lo
  que el diseño pretende. La única revocación que produjo (lámina 44 → `pros-cons`) sí es válida.
- **`build_index.py` no pisó el `index.html` curado a mano** del root y escribió su versión generada
  en `talksmith-index.html`. Comportamiento correcto y deseable; se anota sólo para confirmar que es
  intencional y no una regresión.
