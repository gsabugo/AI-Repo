# Plantillas de arranque

Reemplazar `<…>`. Dejar `TODO` donde falte información; no inventar.

---

## 1 · `CLAUDE.md` del proyecto

````markdown
# Proyecto <PROYECTO> — Guía operativa

> Referencia para sesiones de trabajo (PM/TL, devs, agentes). Lo crítico está acá; el resto, en los
> documentos que lista el mapa. Última actualización: <DD/MM/AAAA>.
>
> ⚠️ **Modelo de trabajo**: la sesión de Cowork actúa como **manager** (discovery, análisis, documentos,
> decisiones, borradores de tickets y prompts en `13-prompts/`). La **implementación** y los MCPs de
> **Jira/GitHub** van por **Claude Code en el repo**. Cowork no codea en el repo ni toca Jira.
>
> Repos: BE `<ruta local>` (rama principal `<rama>`) · FE `<ruta local>` · TODO si todavía no existen.

## 1 · Mapa de la documentación

| Si necesitás… | Leé… |
|---|---|
| Cómo es hoy algo del dominio (procesos, reglas, datos, personas) | `wiki/index.md` |
| Qué inputs entregó el cliente y cuál es la línea base | `01-discovery/INVENTARIO.md` |
| Qué está pendiente de definir | `01-discovery/DUDAS.md` |
| Qué se decidió y por qué | `01-discovery/DECISIONES.md` |
| El alcance vigente | `02-alcance/<COD>_Alcance.md` |
| La propuesta entregada al cliente | `02-alcance/<COD>_Propuesta.md` |
| La estimación | `02-alcance/<COD>_Estimacion.md` |
| El funcional de un MVP | `02-alcance/<COD>_Funcional_MVP<n>.md` |
| Los borradores de tickets | `04-backlog/BORRADORES_Tickets_MVP<n>.md` (después de la carga manda Jira) |
| Plantilla de prompt para Claude Code | `13-prompts/PROMPT_TEMPLATE.md` |

## 2 · Lo mínimo para trabajar

> Se completa a medida que el discovery cierra definiciones. Cada punto con su fuente.

- **Qué es**: <una línea> · TODO
- **Procesos (lista cerrada)**: TODO
- **Stack**: <confirmado en el arranque>
- **Autorización**: <confirmado en el arranque>
- **Naming**: prefijo de tablas `<PREFIJO>_` · TODO

## 3 · Estructura

<árbol de carpetas efectivamente creado>

## 4 · Convenciones

- `01-discovery/input-cliente/` y `11-reuniones/transcripts/` son read-only. `archive/` no se edita.
- **Línea base del alcance**: <IN-## …> (ver `INVENTARIO.md`). Lo que aparezca fuera de la línea base va
  a anexo como antecedente, sin generar tareas, salvo decisión explícita.
- Precedencia ante conflicto: artefactos del cliente > transcripciones > resúmenes > notas. El repo manda
  sobre "cómo está construido"; Jira sobre el backlog cargado; la wiki sobre el significado vigente.
- Los comentarios de nuestro código no son evidencia de reglas de negocio.
- Términos derogados: como `aliases` en la página vigente de la wiki y en la tabla de §5.

## 5 · Términos derogados

| Si leés… | Lo vigente es… |
|---|---|
| — | — |

## 6 · Estado del proyecto

### <DD/MM/AAAA> · Arranque
- Estructura creada. Línea base: <…/pendiente (D-001)>.
- Próximo paso: <primera reunión / pedido de inputs>.
````

---

## 2 · `00-gobierno/ONBOARDING.md`

````markdown
# Onboarding <PROYECTO>

> Leelo de arriba abajo en ~15 min.

## Qué es
<2-4 líneas: qué problema resuelve y para quién. TODO hasta la primera reunión.>

## Quién es quién
| Persona | Rol | Lado | Decide / sabe |
|---|---|---|---|

## Dónde están las cosas
Ver el mapa en `CLAUDE.md` §1.

## Qué hacer primero
1. Leer `CLAUDE.md` y `wiki/index.md`.
2. Revisar las dudas abiertas de prioridad alta en `01-discovery/DUDAS.md`.
````

---

## 3 · `01-discovery/INVENTARIO.md`

````markdown
# Inventario de inputs · <PROYECTO>

> Un renglón por archivo o fuente que entregó el cliente. Los archivos viven en `input-cliente/` y no se
> modifican. **Línea base** = define el alcance; lo demás es referencia.

| ID | Archivo / fuente | Qué es | Entregó | Fecha | Línea base | Estado | Notas |
|---|---|---|---|---|---|---|---|
| IN-01 | `input-cliente/<archivo>` | <descripción> | <persona> | <DD/MM/AAAA> | Sí / No | Vigente / Reemplazado por IN-## | <hoja descartada, encoding, etc.> |

## Regla de alcance
<Se completa al declarar la línea base: qué input/s la forman y qué pasa con lo que aparezca después.>
````

---

## 4 · `13-prompts/PROMPT_TEMPLATE.md`

````markdown
# Plantilla de prompt one-off para Claude Code

> Para tareas que no cubre una skill del repo. Copiar el bloque, completar los `<…>`.

## Reglas
1. No repetir lo que ya está en el `CLAUDE.md` del repo; el agente lo lee.
2. Linkear el ticket, la skill aplicable y los archivos afectados.
3. Acotar el alcance: qué **no** hacer.
4. Definition of Done concreto: tests, verificación local, documentación.
5. Pedir un informe en archivo (no sólo en el chat) cuando el resultado se revisa después.

## Plantilla

```markdown
# [<COD>-XXX] <Título>

## Rol
Sos un dev <BE/FE> en el proyecto <PROYECTO>. Antes de escribir código leé `CLAUDE.md` del repo.

## Fuentes (en este orden)
1. Ticket `<COD>-XXX`.
2. `<documento del workspace>` §<sección>.

## Contexto vinculante (no lo re-decidas)
- <decisiones ya tomadas>

## Tarea
<qué hacer, por pasos si aplica>

## Fuera de alcance
- <qué no tocar>

## Definition of Done
- [ ] <criterio>

## Reportar al terminar
1. Archivos tocados. 2. Resultado de tests. 3. Lo que no se pudo hacer y por qué.
```
````
