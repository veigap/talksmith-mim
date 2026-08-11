---
topic: Artifacts en Claude, Chat Artifact contra Cowork Artifact, ciclo de vida, compartición y con qué credenciales consultan los datos
language: Español
sources:
  - talk: claude-cowork-part2
    date: 2026-08-11
    contributed: La distinción entre Chat Artifact y Cowork Artifact, la tabla de compartición por plan, el ciclo de vida completo, el comportamiento de permisos al refrescar y el modelo de credenciales por persona.
  - talk: claude-cowork
    date: 2026-08-11
    contributed: El Artifact como entregable final de una misión, generado a partir de los archivos .md de trabajo.
last_updated: 2026-08-11
---

# Artifacts en Claude

Un **Artifact** es una pieza de trabajo que Claude crea y que se abre fuera de la respuesta del chat, para volver a usarla, modificarla o compartirla. Hay dos tipos y se eligen por cuatro criterios: qué datos necesita, cuánto tiene que durar, con quién se comparte y qué permisos hereda.

## Los dos tipos

| | Chat Artifact | Cowork Artifact (Live Artifact) |
|---|---|---|
| Uso | Crear o editar una pieza | Consultar una vista persistente |
| Datos | Contexto de la conversación | Connectors y archivos locales autorizados |
| Actualización | Edición dentro del chat | Refresco al abrirse |
| Disponibilidad | Chat y vista de Artifacts | Solo Claude Desktop |
| Compartir | Publicación según plan | Solo Team y Enterprise, dentro de la organización |

**Chat Artifact.** Contenido autosuficiente: un documento, un diagrama, una calculadora de pricing, una mini aplicación. Los datos vienen del contexto de la conversación. Se edita en el chat, se reutiliza y se publica o comparte según el plan.

**Cowork Artifact.** La documentación oficial los describe como «paneles HTML persistentes e interactivos que Claude construye», con la forma del trabajo concreto de quien los pide. Solo existen en la aplicación de escritorio y no aparecen en la vista de Artifacts de web ni de móvil. Al abrirse consultan datos frescos de las aplicaciones conectadas, con un caché corto que acelera la carga. Cada iteración guarda la versión anterior y se puede restaurar. **Viven en la computadora donde se crearon**: al cambiar de dispositivo no viajan.

## Ciclo de vida

Crear → iterar → poner a disposición → abrir → retirar acceso. Qué cambia en cada paso según el tipo: en Chat se edita dentro de la conversación y se publica o comparte; en Cowork se guardan versiones y se comparte solo en Team o Enterprise. Para retirar acceso, en Chat se despublica o se deja de compartir; en Cowork se retira el acceso de la organización.

**Despublicar es de ida:** un artifact despublicado no se puede volver a publicar. Para publicarlo otra vez hay que crear uno nuevo.

## Quién puede verlo

| Acción | Chat Artifact | Cowork Artifact |
|---|---|---|
| Publicar con enlace público | Free, Pro y Max | Ningún plan |
| Compartir dentro de la organización | Team y Enterprise | Team y Enterprise |
| Publicación pública en Team/Enterprise | No | No |
| Quién puede verlo | Cualquiera con el enlace | Solo cuentas de la organización |

Un visitante sin cuenta puede ver un artifact publicado; el registro se le pide solo para funciones avanzadas. Si el artifact nació dentro de un Project, quien lo abre también necesita acceso a ese Project.

## Permisos al refrescar (el punto que hay que entender antes de crear uno)

- **Aprobación inicial.** Un Live Artifact usa los Connectors aprobados en el momento de crearlo o actualizarlo, y **solo** esos.
- **Refresco sin preguntar.** La documentación es explícita: los live artifacts usan los conectores **sin pedir permiso**, incluso cuando el modo de sesión normalmente exigiría aprobación.
- **Riesgo.** Un Connector con permiso de escritura amplía el daño posible.
- **Regla práctica.** El primer Artifact, con fuentes de solo lectura y privilegios mínimos.

## Con qué credenciales se conecta

Cada servicio se conecta por un Connector que la persona autentica una vez, con su propia cuenta. El Artifact **hereda** esos conectores ya autenticados y la autenticación no viaja dentro de él. Cuando alguien más lo abre, la consulta corre con **las credenciales de quien lo abre** y su propio acceso a los datos, tal como dice la fuente oficial: *«Shared artifacts use the viewer's access, not yours.»*

Consecuencia de gestión: dos personas de la misma organización pueden abrir el mismo panel y ver conjuntos de datos distintos, y eso es correcto, porque el permiso lo pone la persona y no el artifact.

## Imágenes

- `talks/claude-cowork-part2/images/s3-6-1-ciclo-vida-artifact.png`. Los cinco pasos y qué cambia entre Chat y Cowork.
- `talks/claude-cowork-part2/images/s3-9-1-credenciales-persona.png`. Creador y visitante autenticando cada uno sus propios conectores.
- `talks/claude-cowork-part2/images/s3-1-1-aside.png`. Vista de trabajo que permanece mientras cambia la información.

## References

- [`../../talks/claude-cowork-part2/final.md`](../../talks/claude-cowork-part2/final.md). Sección 3 completa.
- [`../../talks/claude-cowork-part2/research/corpus/live-artifacts-cowork.web.md`](../../talks/claude-cowork-part2/research/corpus/live-artifacts-cowork.web.md). Comportamiento de refresco, permisos sin aprobación, versionado, localidad y límites de compartición.
- [`../../talks/claude-cowork-part2/research/corpus/publish-share-artifacts.web.md`](../../talks/claude-cowork-part2/research/corpus/publish-share-artifacts.web.md). Publicar contra compartir por plan, acceso de visitantes y la irreversibilidad de despublicar.
- Anthropic Support, *Use live artifacts in Claude Cowork*: https://support.claude.com/en/articles/14729249-use-live-artifacts-in-claude-cowork
- Anthropic Support, *Publish and share artifacts*: https://support.claude.com/en/articles/9547008-publish-and-share-artifacts
