# Estructura de carpetas y convenciones

Todas las skills del plugin asumen esta estructura. `<COD>` es el código corto del proyecto (el prefijo
de Jira, p. ej. `SPD`), `<PROYECTO>` su nombre.

## Árbol

```
<PROYECTO>/
├── CLAUDE.md                     # Guía operativa del proyecto (mapa de docs, lo mínimo, estado)
├── 00-gobierno/
│   └── ONBOARDING.md             # Día 1 para alguien que se suma (15 min de lectura)
├── 01-discovery/
│   ├── input-cliente/            # ⭐ READ-ONLY. Lo que entregó el cliente, tal cual
│   ├── INVENTARIO.md             # Un renglón por input · marca la LÍNEA BASE
│   ├── DUDAS.md                  # Registro de dudas (D-###)
│   ├── DECISIONES.md             # Registro de decisiones (DEC-###) y supuestos (SUP-###)
│   ├── analisis/                 # Análisis de artefactos (fórmulas, queries, contratos, trazabilidad)
│   └── cuestionarios/            # Cuestionarios a usuarios: .md interno + .xlsx para enviar
├── 02-alcance/
│   ├── <COD>_Alcance.md          # Alcance interno vivo
│   ├── <COD>_Propuesta.md        # Documento para el cliente (formato propuesta TECRO)
│   ├── <COD>_Estimacion.md       # Estimación interna (SP, sprints, capacidad)
│   └── <COD>_Funcional_MVP<n>.md # Documento funcional por MVP
├── 03-planificacion/             # Sprints, roadmap, checklist
├── 04-backlog/
│   ├── BORRADORES_Tickets_MVP<n>.md
│   └── AJUSTES_Tickets_MVP<n>.md # Informe de re-baseline de Claude Code
├── 05-analisis/                  # Análisis posteriores (QA, corridas, comparativas)
├── 06-especificacion/            # Contratos de API / archivos, definiciones de pantallas
├── 07-ddl/                       # Sólo si hay base propia: DDL fuente
├── 08-datos-pruebas/
├── 09-diagramas/                 # .mmd fuente + render
├── 10-mockups/
├── 11-reuniones/
│   ├── transcripts/              # ⭐ READ-ONLY. Crudo
│   └── resumenes/                # AAAA-MM-DD_<tema>.md
├── 12-notas/                     # Notas sueltas de humanos (read-only para Claude)
├── 13-prompts/                   # PROMPT_TEMPLATE.md + prompts one-off para Claude Code
├── wiki/                         # Conocimiento vigente por concepto (ver ingerir-fuente)
└── archive/                      # Versiones superseded. No se editan
```

Adaptaciones por tipo de proyecto (las decide **iniciar-discovery**):

| Tipo | Ajuste |
|---|---|
| Automatizar proceso manual | `01-discovery/analisis/` es central: trazabilidad columna → campo, fórmula por fórmula |
| Sistema nuevo (greenfield) | `input-cliente/` guarda requerimientos, minutas y referencias; `06-especificacion/` gana peso (casos de uso, pantallas) |
| Evolutivo sobre sistema existente | Agregar en `CLAUDE.md` la sección "Sistema actual" (repos, ramas, estado en prod); el estado de partida se lee del repo |
| Integración entre sistemas | `06-especificacion/contratos/` con un archivo por interfaz (sentido, formato, frecuencia, errores, idempotencia, dueño) |

Un proyecto puede ser de varios tipos a la vez; se aplican todos los ajustes.

## Qué se edita y qué no

| Carpeta | Regla |
|---|---|
| `01-discovery/input-cliente/` | Read-only. Sólo se agregan archivos; nunca se modifican. Cada archivo nuevo entra al `INVENTARIO.md` |
| `11-reuniones/transcripts/` | Read-only |
| `12-notas/` | Los escriben humanos. Claude las lee y cita |
| `archive/` | No se edita. Se archiva con sufijo `_v<N>-AAAA-MM-DD` |
| Resto | Editable por Claude, siguiendo la skill correspondiente |

Antes de reescribir un documento que ya tuvo una versión revisada por el usuario, copiarla a `archive/`
con el sufijo de versión y fecha.

## Identificadores (nunca se reusan)

| Prefijo | Qué | Dónde vive |
|---|---|---|
| `IN-##` | Input del cliente | `01-discovery/INVENTARIO.md` |
| `D-###` | Duda | `01-discovery/DUDAS.md` |
| `DEC-###` | Decisión de negocio / alcance | `01-discovery/DECISIONES.md` |
| `SUP-##` | Supuesto provisorio | `01-discovery/DECISIONES.md` §Supuestos |
| `P-##` | Pregunta de un cuestionario (numeración estable entre versiones) | `01-discovery/cuestionarios/` |
| `RSG-##` | Riesgo | `02-alcance/<COD>_Alcance.md` |
| `C-##` | Ticket en borrador (trazabilidad interna, **nunca** en el texto del ticket) | `04-backlog/BORRADORES_*.md` |

Las decisiones **técnicas** de diseño no viven en `DECISIONES.md`: viven en `docs/DECISIONS.md` del repo,
y las escribe el primer ticket de cada épica (ver generar-tickets).

## Nombres de archivo

- Documentos de trabajo: `<COD>_<Tema>[_MVP<n>].md`.
- Resúmenes de reunión: `AAAA-MM-DD_<tema-kebab>.md`.
- Wiki: kebab-case, **únicos en todo el proyecto** (los `[[links]]` resuelven por nombre).
- Fechas en el contenido: `DD/MM/AAAA`; en nombres de archivo y frontmatter: `AAAA-MM-DD`.

## Precedencia de fuentes ante conflicto

| Tema | Gana |
|---|---|
| Qué entra en el alcance | Línea base declarada en `INVENTARIO.md` + `DECISIONES.md` |
| Cómo funciona hoy el proceso del cliente | Artefactos vivos del cliente (fórmulas, queries, contratos) > transcripciones > resúmenes |
| Decisiones de negocio | `DECISIONES.md` (con fuente) |
| Decisiones de diseño técnico | `docs/DECISIONS.md` del repo; antes de que exista, el documento funcional §Decisiones |
| Cómo está construido hoy | El repo (rama y commit citados) |
| Backlog (después de la carga) | Jira. Los borradores quedan como registro |
| Qué significa algo hoy en el dominio | La wiki, que se corrige si contradice a cualquiera de las anteriores |

Comentarios del código propio, tickets propios y documentos propios **no** sirven como evidencia de una
regla de negocio.

## Citas

Toda afirmación no obvia en un documento o página de wiki lleva fuente:
`` `ruta/archivo.md` §sección ``, `` `input-cliente/archivo.xlsx` hoja!columna «rótulo» ``,
`transcript AAAA-MM-DD (min ~mm)`, `D-###`, `DEC-###`, `<COD>-###` (Jira). Lo del repo, con la rama si no
está en la rama principal.
