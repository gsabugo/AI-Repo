---
name: generar-tickets
description: >
  Genera el backlog de un MVP como borradores de épica y tickets para Jira con el formato del equipo
  TECRO-BLP (contexto breve · Alcance · Reglas de Negocio · Criterios de Aceptación Dado/Cuando/Entonces ·
  Validaciones · Consideraciones Especiales), con índice de dependencias, gate de aprobación y el prompt
  para que Claude Code haga el re-baseline contra el repo y la carga en Jira. Usar cuando el usuario dice
  "generá los tickets del MVP", "armá los borradores", "pasemos el funcional a Jira", "redactá la épica",
  "revisá estos tickets", "preparame el prompt de carga", o "aprobado" sobre unos borradores.
metadata:
  version: "0.1.0"
---

# Generar tickets (borradores → aprobado → Claude Code → Jira)

Cowork redacta; **no** escribe en Jira. La carga la hace Claude Code en el repo, después del "aprobado"
del PM/TL y de un re-baseline contra el código real.

## Flujo

| Paso | Quién | Salida |
|---|---|---|
| 1 · Borradores | Cowork (esta skill) | `04-backlog/BORRADORES_Tickets_MVP<n>.md` |
| 2 · Revisión | PM/TL | Correcciones → nueva versión de borradores |
| 3 · Prompt de carga | Cowork | `13-prompts/PROMPT_Creacion_Tickets_MVP<n>.md` |
| 4 · Re-baseline | Claude Code | `04-backlog/AJUSTES_Tickets_MVP<n>.md` (sin tocar Jira) |
| 5 · Resolución | PM/TL + Cowork | Ajustes aprobados aplicados a los borradores (nueva versión) |
| 6 · Carga | Claude Code | Épica + tickets + links en Jira; columna "Jira" con `C-## → <COD>-###` |

## Paso 1 · Redactar los borradores

**Insumo**: el documento funcional del MVP (redactar-funcional), su §7 de tickets candidatos y los
supuestos de `DECISIONES.md`. Si no hay funcional, decirlo y proponer hacerlo primero; sólo se pueden
generar tickets sin funcional para cambios chicos y claros.

1. Estructura del archivo con `references/plantilla-borradores.md`: encabezado de estado, índice,
   épica, tickets.
2. **Épica** con `references/plantilla-epica.md`. El contexto general vive acá: objetivo, qué es y qué
   no es, cómo funciona, estados, vocabulario, decisiones (resumen + puntero a `docs/DECISIONS.md`),
   supuestos provisorios, fuera de alcance, dependencias externas.
3. **Primer ticket (`C-00`)**: registrar las decisiones de diseño del MVP en `docs/DECISIONS.md` del
   repo (sección nueva; confirmar el número libre en el re-baseline). Los demás tickets citan esa sección
   para los "por qué".
4. **Cada ticket** con `references/plantilla-ticket.md`. Reglas clave:
   - **Autosuficiente**: se entiende con la épica y el repo; no depende de documentos del workspace.
   - **Reglas de Negocio**: sólo las propias del ticket; las generales están en la épica.
   - **Criterios de Aceptación**: Dado / Cuando / Entonces, **verificables sin leer código**, cubren el
     caso feliz, los bordes y las fallas relevantes.
   - **Validaciones**: técnicas (tests del patrón del equipo, OpenAPI regenerado si cambia un endpoint).
   - **Consideraciones Especiales**: supuesto provisorio que lo afecta y qué cambiaría, alternativas si
     una dependencia técnica no está, riesgos de tocar código compartido.
   - El `C-##` es trazabilidad del archivo: **nunca** aparece en el summary ni en la descripción. Entre
     tickets no creados, referenciar **por nombre**.
   - Tickets que tocan MVPs anteriores: chicos y primero en el orden.
5. **Índice**: `C-##` · Summary · Tipo · Depende de · Jira (vacío). Sólo dependencias reales (`is
   blocked by`).
6. Autorrevisión con el checklist de `references/plantilla-ticket.md` antes de mostrar.

Entregar al usuario un resumen corto: cantidad de tickets, orden sugerido, supuestos que atraviesan
varios tickets y dudas que bloquean alguno.

## Paso 2 · Revisión del PM/TL

Aplicar correcciones en una nueva versión (archivar la anterior con `_v<N>-AAAA-MM-DD`). Si una
corrección cambia una decisión, registrarla en `DECISIONES.md` y propagar al funcional.

## Paso 3 · Prompt para Claude Code

Sólo cuando el usuario diga que los borradores están listos para re-baseline. Generar el prompt con
`references/prompt-carga-jira.md`, completando: repo y ruta, instancia y proyecto de Jira, épica, versión
de los borradores, punta del repo contra la que se escribieron, anclajes a verificar por ticket
(clases, archivos, secciones de `DECISIONS.md` citadas) y recordatorios post-carga.

## Paso 5 · Resolución del re-baseline

Leer `AJUSTES_Tickets_MVP<n>.md`. Para cada ajuste: aplicarlo a los borradores si es mecánico (anclaje
renombrado, sección movida); si implica una decisión, presentarla al usuario con opciones. Agregar al
archivo de ajustes una sección "Resolución (<persona> · fecha)" y subir la versión de los borradores.

## Reglas

- **Gate**: nada se carga en Jira sin el "aprobado" explícito del PM/TL sobre el informe de ajustes.
- La descripción se carga **literal**; Claude Code no re-redacta.
- Sin sprint, story points ni assignee en la carga, salvo pedido explícito.
- Español; términos del glosario; ningún término derogado salvo como "lo que se renombra".
