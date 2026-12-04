# Plantillas de los registros

## `01-discovery/DUDAS.md`

````markdown
# Registro de dudas · <PROYECTO>

> Una fila por duda. ID correlativo, nunca se reusa. Respuesta siempre con fuente. Detalle largo en
> `wiki/dudas/<nombre>.md`. Último ID: **D-###**.

## Abiertas

| ID | Categoría | Tema | Pregunta | Por qué importa | Responsable | Bloquea | Prio | Estado | Alta |
|---|---|---|---|---|---|---|---|---|---|
| D-001 | Alcance | Línea base | ¿Qué artefacto define el alcance? | Sin línea base el alcance crece solo | <persona> | Alcance | Alta | Abierta | DD/MM/AAAA |

## Cerradas

| ID | Tema | Pregunta | Respuesta / decisión | Fuente | Cierre |
|---|---|---|---|---|---|
````

**Categorías sugeridas**: Estratégico · Alcance · Funcional · Datos · Integración · Técnico · Seguridad ·
Operación · Organización.

**Estados**: `Abierta` · `En cuestionario <archivo>` · `Respondida` (falta reflejar en documentos) ·
`Cerrada` · `Convertida en SUP-##` · `Descartada` (con motivo) · `Escalada a RSG-##`.

Al cerrar, mover la fila de *Abiertas* a *Cerradas*.

---

## `01-discovery/DECISIONES.md`

````markdown
# Registro de decisiones y supuestos · <PROYECTO>

> Decisiones de negocio y de alcance. Las de diseño técnico van a `docs/DECISIONS.md` del repo.
> Último ID: **DEC-###** · **SUP-##**.

## Decisiones

| ID | Fecha | Decisión | Motivo | Decidió | Fuente | Cierra | Impacta | Estado |
|---|---|---|---|---|---|---|---|---|
| DEC-001 | DD/MM/AAAA | La línea base del alcance es IN-01 | <…> | <persona> | <reunión / mail> | D-001 | Alcance | Vigente |

**Estado**: `Vigente` · `Reemplazada por DEC-###` · `Interna` (la tomó el equipo sin consultar al
cliente; se puede validar después).

## Supuestos provisorios

> Se avanza con lo que creemos mientras no haya definición. Cada uno acotado a un ticket.

| ID | Supuesto | Por qué lo asumimos | Se confirma con | Si cambia, se toca | Firme si no responden antes de | Estado |
|---|---|---|---|---|---|---|
| SUP-01 | <…> | <…> | D-### / P-## | <ticket o sección> | DD/MM/AAAA / — | Provisorio |

**Estado**: `Provisorio` · `Confirmado` (fuente) · `Descartado` → lo reemplaza DEC-###.
````
