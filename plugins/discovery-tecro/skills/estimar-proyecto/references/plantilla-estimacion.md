# Plantilla · estimación interna (`02-alcance/<COD>_Estimacion.md`)

````markdown
# <PROYECTO> · Estimación

> Versión <N> · <DD/MM/AAAA>. Base: `<COD>_Alcance.md` v<N> (+ funcionales MVP<n> si existen).

## 0 · Qué cambió respecto de la versión anterior

## Resumen ejecutivo
<Total SP de desarrollo + UAT/cierre · sprints · semanas calendario por escenario · equipo.>

## 1 · Supuestos de la estimación
- Sprint de <2> semanas. Capacidad por persona sólo si está confirmada; si no, hipótesis explícita de horas netas y sensibilidad de calendario.
- Factor SP → horas, sólo si está acordado. Sin factor, horas por tareas y Fibonacci por separado; no inventar velocidad.
- Equipo: <roles y dedicación>.
- Lo que depende de dudas abiertas está marcado con ⚠️.

## 2 · Plan de sprints

### Sprint 1 — <título>
**Objetivo**: <una línea>
**Tareas BE (<n> SP)**:
- <tarea> — <SP>
**Tareas FE (<n> SP)**:
- <tarea> — <SP>
**Gestión**: <si aplica>
**Entregable**: <verificable: qué se puede ver/probar al final>
**Dependencias**: <sprints / dudas>

## 3 · Resumen de capacidad
| Sprint | Foco | BE (SP) | FE (SP) | Total |
|---|---|---:|---:|---:|
| **Total desarrollo** | | | | |
| + UAT / cierre | | | | |
| **Total proyecto** | | | | |

## 4 · Camino crítico y paralelización
```
S1 → S2 → S3 → …
     ↘ S5 (paralelo)
```
| Escenario | Duración calendario | Staffing |
|---|---|---|

## 5 · Bloqueadores por sprint
| D | Qué falta | Responsable | Bloquea | Fecha límite |
|---|---|---|---|---|

## 6 · Riesgos
| Riesgo | Mitigación |
|---|---|

## 7 · Horas para la propuesta
| # | Tarea | Horas |
|---|---|---:|
| | Discovery (consumido, no sumado al pendiente; por relevar si no hay registro) | |
| 1 | Gestión y análisis | |
| 2 | Desarrollo (<N> sprints) | |
| 3 | Testing, deployment y documentación | |
| | **Total** | |

## 8 · Hallazgos de PoC / spikes (si hubo)
````

## Checklist de tareas que se olvidan

**Arranque**: setup de repos y ramas · CI · ambientes y accesos · wiring de autenticación/autorización
(JWT del banco, allowlist de roles) · sección nueva en el portal y routing · seeds iniciales.

**Datos**: DDL y naming · scripts para el repo de schemas del cliente · carga inicial o migración de
históricos (o decisión explícita de arrancar limpio) · guarda de cobertura de fuentes · consultas de
diagnóstico.

**Procesos**: endpoint de lanzamiento por proceso · idempotencia y locks · estados de la ejecución ·
manejo de fallas parciales · reintentos manuales · auditoría.

**Salidas**: archivos para importadores (layout + formatos) · mails (SMTP de QA, textos, adjuntos) ·
reportes.

**Calidad**: tests unitarios/integración del patrón del equipo · tests especiales que H2 no cubre (dialecto
real, locks, performance, mails, E2E) · corrida de validación contra el proceso manual (paralelo) · UAT.

**Documentación**: `docs/DECISIONS.md` · OpenAPI · manuales de usuario por MVP · documentación operativa ·
Confluence.

**Gestión**: reuniones de cierre de dudas · cuestionarios · coordinación con equipos del cliente · releases
a test y prod.

## Propuesta TECRO-BLP
Para la versión de presentación, leer formato-equipo-tecro.md. Mantener horas pendientes, reserva, consumido y calendario separados. No copiar números, dedicaciones o exclusiones de ejemplos.
