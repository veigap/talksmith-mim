---
topic: Claude Code y delegar la construcción de software, qué produce, vocabulario mínimo, ciclo de trabajo y cómo se revisan los cambios
language: Español
sources:
  - talk: claude-cowork-part2
    date: 2026-08-11
    contributed: Claude Code como el mismo patrón de delegación aplicado a software, el criterio para elegir superficie, el vocabulario mínimo de software para un público de gestión, los tipos de software, el ciclo leer-entender-planear-editar-probar y la doble revisión de producto y técnica.
last_updated: 2026-08-11
---

# Claude Code y la construcción de software delegada

Mismo patrón de delegación que en Cowork, aplicado a construir o modificar software: brief, plan, cambios revisables. Este archivo cura lo que un público de gestión con fundamentos de programación necesita para conversar con esa superficie.

## Elegir la superficie

| Trabajo | Superficie |
|---|---|
| Conversar o redactar | Chat |
| Investigar y producir entregables | Cowork |
| Construir o modificar software | Claude Code |

## Qué es

Claude Code es el entorno de Claude para construir o modificar software a partir de un pedido en lenguaje natural.

- **Trabaja sobre una carpeta de proyecto.** Lee los archivos, entiende cómo funciona y propone cambios.
- **Convierte un brief en cambios revisables.** Puede planear, editar, ejecutar comandos y probar el resultado.
- **La persona conserva el control.** Revisa el plan, los cambios y el comportamiento final antes de usarlo.

**Para quién:** alguien de negocio con fundamentos de programación que conoce un problema de trabajo y puede describir el resultado que necesita.

**Qué produce:** código que implementa una aplicación, un prototipo o una automatización que se puede abrir y probar.

| Trabajo a resolver | Código que produce |
|---|---|
| Convertir una tarea manual en una herramienta | Una aplicación interna, prototipo o automatización funcional |
| Mejorar una herramienta existente | Código nuevo o modificado sobre una base de código |
| Validar una idea antes de invertir más | Una primera versión para abrir y probar |

## Vocabulario mínimo

Una aplicación es un conjunto de archivos con funciones distintas: pantallas, reglas, datos y pruebas.

| Término | Qué significa |
|---|---|
| Lenguaje de programación | El idioma en que se escriben las instrucciones (Python, JavaScript) |
| Código fuente | Los archivos de texto con esas instrucciones |
| Dependencias | Piezas ya hechas por otros que la aplicación reutiliza |
| Repositorio | La carpeta versionada donde viven el código y su historia |

## Tipos de software

Una misma necesidad se puede resolver de formas distintas, y la elección depende de dónde se usa y cómo se distribuye.

| Tipo | Qué resuelve | Dónde se usa |
|---|---|---|
| **Script** | Automatiza una tarea puntual o repetitiva | Terminal, tarea programada o flujo interno |
| **Mobile app** | Ofrece una experiencia desde el teléfono | iOS o Android |
| **Web app** | Reúne una herramienta compartida y actualizable | Navegador, por una URL |
| **Extensión** | Agrega una capacidad a una herramienta existente | Navegador, editor o plataforma |

## Genera código aunque nadie lo pida en esos términos

Ante un pedido de automatización, Claude Code puede escribir un script, ejecutarlo sobre los archivos del proyecto y dejar el resultado para revisar.

1. **Pedido en lenguaje natural.** «Cada lunes, consolidá estas planillas y prepará el reporte.»
2. **Código generado.** Claude crea el programa que lee, transforma y combina los datos.
3. **Ejecución repetible.** El script corre otra vez sobre el siguiente conjunto de archivos, sin rehacer el trabajo manual.
4. **Resultado revisable.** Quedan el código, los archivos producidos y las pruebas para verificar.

## De escribir código a que alguien lo use

| Etapa | Qué significa | Ejemplo |
|---|---|---|
| **Lenguaje de programación** | El código expresa las instrucciones de la aplicación | Python, JavaScript, TypeScript |
| **Ejecución** | Un runtime y sus dependencias convierten ese código en algo que corre | Node.js ejecuta una aplicación web |
| **Deployment** | La aplicación se publica en un entorno para que otras personas la usen | Un sitio interno disponible por URL |

La entrega no termina al escribir código: tiene que ejecutar, verse y quedar disponible en el entorno acordado.

## El ciclo de una tarea

Leer → entender → planear → editar → probar. La planificación va antes de la edición y la prueba va al final. La documentación oficial recomienda el mismo orden: explorar primero, después planear, después escribir código.

**Modos de permiso** que ofrece la aplicación de escritorio, de más control a menos: **Manual** (Claude pregunta antes de editar archivos o correr comandos, y cada cambio se acepta o rechaza sobre un diff), **Plan** (Claude explora y propone un plan sin tocar el código fuente, bueno para tareas complejas donde primero se quiere revisar el enfoque), y después *accept edits*, *auto* y *bypass*.

## Revisar los cambios

Dos revisiones distintas, y las dos hacen falta:

| Revisión de producto | Revisión técnica |
|---|---|
| ¿Hace lo pedido? | ¿Qué archivos cambiaron? |
| ¿Respeta los límites? | ¿Qué pruebas corrieron? |
| ¿La pantalla resulta usable? | ¿Aparecieron errores? |

La vista de diff muestra las modificaciones archivo por archivo y admite comentarios por línea: Claude lee esos comentarios y devuelve un diff nuevo con los cambios pedidos. También puede levantar un servidor de desarrollo y abrir el resultado en el panel de navegador para verificar lo que hizo.

## Imágenes

- `talks/claude-cowork-part2/images/s5-4-1-software-son-archivos.png`. La aplicación como conjunto de archivos con funciones distintas.
- `talks/claude-cowork-part2/images/s5-8-1-ciclo-tarea-claude-code.png`. Leer, entender, planear, editar, probar.
- `talks/claude-cowork-part2/images/s5-2-1-aside.png`. Una herramienta que toma forma a partir de una idea encargada.

## References

- [`../../talks/claude-cowork-part2/final.md`](../../talks/claude-cowork-part2/final.md). Sección 5 completa.
- [`../../talks/claude-cowork-part2/research/corpus/claude-code-desktop.web.md`](../../talks/claude-cowork-part2/research/corpus/claude-code-desktop.web.md). Pestañas y paneles, los cinco modos de permiso, vista de diff con comentarios por línea y previsualización.
- Claude Code docs, *Desktop application*: https://code.claude.com/docs/en/desktop
