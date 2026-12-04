# Plantilla · prompt para Claude Code: re-baseline y carga en Jira

Archivo: `13-prompts/PROMPT_Creacion_Tickets_MVP<n>.md`. Completar todos los `<…>`; los anclajes del
Paso 1 se sacan de los borradores (clases, archivos, tests, secciones de `DECISIONS.md` que citan).

````markdown
# Prompt para Claude Code — Crear el backlog del MVP<n> (épica <COD>-<n> · <nombre>) desde los borradores

> **Cómo usarlo:** ejecutalo desde Claude Code en el repo BE `<ruta>`, con el MCP de Jira conectado
> (instancia `<instancia>`, proyecto `<COD>`). Necesitás lectura del repo FE `<ruta>` y del workspace
> `<ruta del proyecto>`.
>
> Los borradores **ya están revisados**. Tu trabajo no es redactar: es **verificar** que siguen anclados al
> repo y a Jira, **proponer** ajustes mínimos y **cargar** después del "aprobado".
>
> **Regla de oro 1:** NO se escribe nada en Jira hasta el "aprobado" explícito sobre el informe del Paso 2.
> **Regla de oro 2:** el texto de cada ticket es el bloque **Descripción** del borrador, **literal**. Sólo
> se toca lo listado como ajuste y aprobado.
> **Regla de oro 3:** trabajás sólo sobre la épica **<COD>-<n>**. No toques otros tickets.
> **Regla de oro 4:** leé primero las reglas de trabajo del `CLAUDE.md` del repo; mandan en todo lo que no
> sea el gate.
> **Regla de oro 5:** este prompt no modifica código, docs ni DDL, y no hace commits.

## Rol
Sos un dev <stack> en el proyecto <PROYECTO> para el equipo TECRO.

## Fuentes (en este orden)
1. Borradores: `<ruta>/04-backlog/BORRADORES_Tickets_MVP<n>.md` (**versión <N>**), completo. <aclarar
   IDs que no existen a propósito, si los hay>.
2. Contexto vinculante (sólo lectura): `<ruta>/02-alcance/<COD>_Funcional_MVP<n>.md` §1 (decisiones y
   supuestos). **No las re-decidas.**
3. Repos BE y FE: estado real. `docs/DECISIONS.md` gana en hechos técnicos.
4. Jira: estado de la épica, último id real, formato de tickets recientes.

## Contexto vinculante (no lo re-decidas)
- <nombres canónicos, nombres viejos que sólo aparecen como "lo que se renombra">
- <formato de tickets>
- Los supuestos provisorios marcados se cargan tal cual.

## Tarea

### Paso 1 — Re-baseline (antes de tocar Jira)
Los borradores se escribieron contra BE `<rama · commit · fecha>` y FE `<rama · commit>`. Verificá:
1. **BE**: punta actual y qué entró después. Por ticket, que existan las clases, archivos, tests y
   secciones que cita:
   - C-##: `<anclajes>`
   - `DECISIONS.md` §<N>: confirmar que está libre; si no, el primer libre y todas las referencias cambian.
2. **FE**: punta y anclajes (`<componentes, rutas, servicios>`).
3. **Jira**: último id; estado de la épica (hijos existentes: reportar, no tocar); tipos de issue
   disponibles; cómo se renderizan tablas y bloques de código.
4. **Referencias por nombre** entre tickets: identificarlas todas.

### Paso 2 — Informe de ajustes (archivo, no chat)
Escribí `<ruta>/04-backlog/AJUSTES_Tickets_MVP<n>.md` con:
1. Punta BE y FE usada y lo que entró desde la base.
2. Anclajes rotos o cambiados: ticket · texto actual · qué hay en el repo · **ajuste propuesto** (texto
   exacto). Si está bien, no lo listes.
3. Estado de la épica y último id.
4. Plan de carga: orden, tipo de issue, mapa `is blocked by` del índice.
5. Cómo se resuelven las referencias por nombre (segunda pasada con claves reales).
6. Renderizado de tablas y bloques de código.
7. Inconsistencias que **no** corregís (sólo reportás).

### Paso 3 — Aprobación (gate)
No escribas nada en Jira hasta el "aprobado" sobre el Paso 2. Si hay cambios, iterá sobre ese archivo; los
borradores los actualiza el workspace.

### Paso 4 — Carga (post-aprobación)
1. Épica: crear/renombrar y cargar la descripción del borrador.
2. Crear los tickets en el orden aprobado: Summary y Tipo del borrador · Parent la épica · Descripción
   literal. Sin sprint, SP ni assignee. El `C-##` no va en ningún texto.
3. Links `is blocked by` según el mapa.
4. Segunda pasada: reemplazar referencias por nombre por la clave real (sólo eso).
5. Comentario en la épica con el índice `C-## → <COD>-###` + summary + depende de.
6. Completar la columna "Jira" del índice en el archivo de borradores, sin tocar el resto.

## Reportar al terminar
1. Punta BE/FE usada. 2. Mapeo `C-## → <COD>-###` con links. 3. Ajustes aplicados. 4. Hijos preexistentes
y qué se hizo (nada, sólo reportar). 5. Inconsistencias no corregidas. 6. Lo que no se pudo hacer.

## Recordatorios después de la carga (no son parte del prompt)
- <avisos al cliente, tickets que no se toman sin una definición, cuestionario pendiente>
````
