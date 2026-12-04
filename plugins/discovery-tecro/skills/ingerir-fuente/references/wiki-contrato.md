# Contrato de la wiki

Este contenido es el `wiki/CLAUDE.md` que crea iniciar-discovery (adaptar `<PROYECTO>`), más las
plantillas de sus archivos fijos.

---

## `wiki/CLAUDE.md`

````markdown
# Wiki <PROYECTO> · Esquema y reglas

> Leer antes de tocar cualquier archivo de `wiki/`.

## Qué es
Páginas markdown **una por cosa** (un proceso, una regla, un concepto, un dato, una interfaz, una
persona, una duda que necesita más que un renglón), enlazadas con `[[nombre]]`. La mantiene Claude a
partir de las fuentes; los humanos la leen (idealmente en Obsidian sobre la carpeta del proyecto) y la
corrigen.

| Capa | Dónde | Regla |
|---|---|---|
| Fuentes crudas | `01-discovery/input-cliente/`, `11-reuniones/transcripts/`, `12-notas/`, repos, Jira | No se editan. Se citan |
| Documentos de trabajo | `01-discovery/` … `13-prompts/` | Registro de un momento. Para la wiki son fuentes |
| Wiki | `wiki/` | Dice **lo vigente hoy**, con fuente en cada afirmación |

## Fronteras
| Tema | Dueño | La wiki… |
|---|---|---|
| Decisiones de negocio | `01-discovery/DECISIONES.md` | Resume y enlaza `DEC-###` |
| Dudas | `01-discovery/DUDAS.md` | Enlaza `D-###`; crea página en `dudas/` sólo si necesita análisis |
| Decisiones técnicas | `docs/DECISIONS.md` del repo | Resume en una línea y enlaza |
| Tickets | Jira | Mapea `C-## → <COD>-###`; no copia descripciones |
| Significado vigente de dominio | **La wiki** | Es el dueño |

Si contradice a un dueño, gana el dueño y la página se corrige.

## Carpetas
`procesos/` · `reglas/` · `conceptos/` · `datos/` (tablas, fuentes, archivos) · `interfaces/` (sólo si
hay integraciones) · `personas/` · `dudas/` · `lint/` · y en la raíz `index.md`, `log.md`, `glosario.md`.

## Formato de página
```markdown
---
tipo: proceso | regla | concepto | dato | interfaz | persona | duda | lint
estado: vigente | provisorio | abierta | respondida | derogado | parcial
aliases: [nombres viejos o alternativos]
mvp: [MVP1]
actualizado: AAAA-MM-DD
fuentes:
  - ruta/archivo §sección
---
# Título
Una o dos oraciones: qué es.

## … (cuerpo corto, lo vigente)

## Historia
(lo reemplazado, con fecha y motivo)

## Fuentes
- `ruta` §x — qué se tomó
```

## Reglas de escritura
- Lo vigente arriba, la historia abajo.
- Cada afirmación no obvia con fuente.
- Lo provisorio se marca con 🟡 y enlaza al `SUP-##` o `D-###`.
- Términos derogados: en `aliases` de la página vigente y en el glosario.
- Páginas cortas (partir si pasa de ~120 líneas). Nombres kebab-case, únicos.
- Personas: rol, lado, qué deciden o saben. Nada personal.

## Operaciones
**Ingest** (llega o cambia una fuente): leer completa → listar páginas que toca → crear las que faltan →
actualizar (vigente arriba, reemplazado a Historia) → dudas respondidas: quitar 🟡 donde dependía →
entrada en `log.md` → `index.md` si hay páginas nuevas.

**Consulta** ("¿cómo es X hoy?"): responder desde la wiki citando la página y su fuente. Si la wiki no
lo cubre, decirlo y buscar en las fuentes; si la respuesta es durable, ingerirla.

**Lint** (periódico): ver la skill revisar-consistencia. Resultado en `lint/AAAA-MM-DD.md`.
````

---

## `wiki/index.md`

````markdown
# <PROYECTO> · Índice

> Punto de entrada. Una línea por página. Actualizado: AAAA-MM-DD.

## Procesos
- [[<proceso>]] — <qué hace, cadencia>

## Reglas
## Conceptos
## Datos
## Interfaces
## Personas
## Dudas con página propia
````

## `wiki/log.md`

````markdown
# Log de la wiki

Más reciente arriba.

## AAAA-MM-DD · <fuente ingerida>
- Páginas nuevas: [[…]]
- Páginas actualizadas: [[…]] (qué cambió)
- Registros: DEC-### …, D-### (alta/cierre) …
- Queda abierto: …
````

## `wiki/glosario.md`

````markdown
# Glosario · <PROYECTO>

## Términos del dominio
| Término | Significa | Página |
|---|---|---|

## Distinciones críticas
### `<TERMINO>` vs "<término>"
| Forma | Significa |
|---|---|

## Siglas
| Sigla | Significa |
|---|---|

## Frases del cliente
| Dice | Quiere decir |
|---|---|

## Términos derogados
| Si leés… | Lo vigente es… | Desde |
|---|---|---|
````

## `wiki/personas/<nombre>.md`

````markdown
---
tipo: persona
estado: vigente
aliases: [<alias>]
actualizado: AAAA-MM-DD
fuentes: [<fuente>]
---
# <Nombre canónico>

- **Rol**: <…> · **Lado**: cliente / proveedor / otro equipo
- **Decide / sabe**: <…>
- **Dudas asignadas**: D-### …
````
