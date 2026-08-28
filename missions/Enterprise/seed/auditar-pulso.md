# Skill: auditar-pulso

**Qué hace:** controla la calidad de un "Pulso semanal" antes de que salga hacia el directorio. Usala siempre sobre la última versión del documento, después de cualquier edición y antes de dar el pulso por cerrado.

**Cómo usarla:** dale este procedimiento a tu asistente de IA y pedile que lo ejecute sobre el documento del pulso. Sirve en cualquier IA; son instrucciones en texto plano.

## Procedimiento

1. **Recalcular las variaciones.** Para cada empresa de la tabla resumen, calculá la variación semanal con los precios de la misma tabla: variación = (cierre − apertura) / apertura. Compará contra la variación publicada. Cualquier diferencia mayor a 0,1 punto porcentual es un hallazgo grave: un número que no cierra contra sus propios precios cambia la lectura del mercado que hace el directorio.
2. **Verificar fuentes y fechas.** Cada afirmación de las secciones por empresa tiene que citar fuente y fecha. Una afirmación sin fuente es un hallazgo.
3. **Verificar la aclaración legal.** El documento tiene que cerrar con la aclaración de que no es una recomendación de inversión. Si falta, hallazgo grave: el pulso no puede circular sin ella.
4. **Verificar la estructura.** El pulso completo tiene: resumen ejecutivo, una sección por empresa con su "lectura para Atlas", tabla resumen con apertura, cierre y variación, fuentes y aclaración. Sección faltante, hallazgo.

## El reporte de auditoría

El resultado es un reporte corto con este formato:

- **Veredicto:** APTO PARA CIRCULAR o CON HALLAZGOS.
- **Hallazgos:** lista numerada, cada uno con la sección afectada y qué corregir. Si no hay, decirlo.
- **Verificación de cálculo:** la tabla recalculada, columna publicada contra columna recalculada, para que cualquiera pueda ver que los números cierran.

Si trabajás sobre un workspace compartido, guardá el reporte como documento firmado; el que consolida el pulso tiene que poder encontrarlo.

---

*Lo escribí porque dos veces estuve a punto de mandar el pulso con un número mal pasado de la planilla. El paso 1 me salvó las dos veces. - T.N.*
