---
name: iniciar-discovery
description: >
  Arranque (día 1) del discovery de un proyecto nuevo del equipo TECRO-BLP. Usar cuando el usuario dice
  "arrancamos un proyecto nuevo", "armá la estructura del discovery", "inicializá el proyecto X",
  "creá las carpetas y documentos base", o cuando guia-discovery detecta que el proyecto no tiene
  estructura. Hace las preguntas de arranque, crea el árbol de carpetas, el CLAUDE.md del proyecto, el
  inventario de inputs con la línea base, los registros de dudas y decisiones, la wiki con su contrato y
  el onboarding, y prepara la primera reunión con el cliente.
metadata:
  version: "0.1.0"
---

# Iniciar el discovery

Dejar el proyecto listo para que la primera reunión con el cliente sea productiva: estructura, registros
vacíos pero existentes, personas conocidas, inputs pedidos y línea base declarada.

## Paso 1 · Preguntas de arranque al PM/TL

Antes de crear nada, reunir lo mínimo. Usar AskUserQuestion para lo que tenga opciones y preguntar en
texto lo abierto. No preguntar lo que ya esté en la conversación o en archivos existentes. Lista completa
en `references/preguntas-arranque.md` §A. Lo imprescindible:

1. Nombre del proyecto, código corto (`<COD>`, idealmente el prefijo de Jira) y cliente/área.
2. Tipo de proyecto (uno o varios): automatizar proceso manual · sistema nuevo · evolutivo sobre sistema
   existente · integración entre sistemas.
3. Carpeta donde vive el proyecto (en la computadora del usuario, si la sesión está vinculada).
4. Personas conocidas de ambos lados, con rol y qué deciden.
5. Inputs ya disponibles y **cuál es la línea base del alcance** (si todavía no hay, queda como duda
   D-001 con prioridad alta).
6. Valores del equipo que aplican (ver `../guia-discovery/references/contexto-tecro-blp.md`): stack,
   portal, autorización, Jira, Confluence, repos. Confirmar, no asumir.

## Paso 2 · Crear la estructura

Crear el árbol de `../guia-discovery/references/estructura-y-convenciones.md`, con los ajustes por tipo
de proyecto. Crear sólo carpetas que se vayan a usar en el discovery (07-ddl, 10-mockups, etc. pueden
esperar). Si la carpeta ya tiene contenido, no pisar nada: listar lo existente, proponer dónde encaja cada
cosa y pedir confirmación antes de mover.

Si los archivos del usuario se trabajan a través de la computadora vinculada, crear y escribir ahí
directamente (no en el contenedor) para que queden en su disco.

## Paso 3 · Documentos base

Crear, con las plantillas de `references/plantillas-arranque.md`:

| Archivo | Contenido inicial |
|---|---|
| `CLAUDE.md` | Plantilla completa: roles, mapa de documentación, lo mínimo (vacío con TODO), estructura, convenciones, estado del proyecto con el snapshot del día 1 |
| `00-gobierno/ONBOARDING.md` | Qué es, quién es quién, dónde están las cosas, qué hacer primero |
| `01-discovery/INVENTARIO.md` | Un renglón por input recibido; columna **Línea base** |
| `01-discovery/DUDAS.md` | Plantilla de `../gestionar-dudas/references/plantilla-registro.md`. Cargar como primeras dudas lo que el Paso 1 dejó sin respuesta |
| `01-discovery/DECISIONES.md` | Plantilla de `../gestionar-dudas/references/plantilla-registro.md` §Decisiones. Cargar como DEC-001 la declaración de la línea base (o dejarla pendiente) |
| `13-prompts/PROMPT_TEMPLATE.md` | Plantilla de prompt one-off para Claude Code |
| `wiki/` | `CLAUDE.md` (contrato), `index.md`, `log.md`, `glosario.md` y `personas/<nombre>.md` por cada persona conocida. Contrato en `../ingerir-fuente/references/wiki-contrato.md` |

## Paso 4 · Ingerir lo que ya haya

Si el usuario ya tiene inputs (Excel, queries, minutas, transcripciones), copiarlos a
`01-discovery/input-cliente/` o `11-reuniones/transcripts/` sin modificarlos, registrarlos en
`INVENTARIO.md` y derivar cada uno a **ingerir-fuente**. No analizarlos en esta skill.

## Paso 5 · Preparar el primer contacto

Generar en `11-reuniones/` un archivo `AAAA-MM-DD_preparacion-kickoff.md` con:

- **Pedido de inputs** al cliente según el tipo de proyecto (`references/preguntas-arranque.md` §B):
  qué archivos pedir **antes** de la primera reunión y por qué.
- **Agenda de la primera reunión** (`references/preguntas-arranque.md` §C): demo del proceso actual o
  presentación de necesidades, con las preguntas que hay que llevar.
- Las dudas abiertas que conviene cerrar en esa reunión, por persona.

## Paso 6 · Cerrar

Entregar al usuario, en pocas líneas: qué se creó, cuál es la línea base (o que está pendiente), qué
inputs pedir y la agenda propuesta. Registrar en `wiki/log.md` la entrada de creación.

## Reglas

- No inventar personas, fechas ni inputs. Lo desconocido va como `TODO` o como duda.
- El `CLAUDE.md` del proyecto es corto y operativo: lo crítico para trabajar y punteros al resto.
- Escribir en español rioplatense neutro, sin tecnicismos innecesarios en lo que vaya a ver el cliente.
