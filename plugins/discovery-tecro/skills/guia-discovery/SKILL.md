---
name: guia-discovery
description: >
  Punto de entrada del discovery de un proyecto nuevo del equipo TECRO-BLP. Usar cuando el usuario dice
  "arranquemos el discovery", "estoy empezando un proyecto nuevo", "en qué etapa del discovery estamos",
  "qué sigue", "qué falta para tener el alcance", "cómo encaro este relevamiento", o cuando un discovery
  se siente estancado o confuso. Define las etapas, qué skill del plugin corresponde a cada una, las reglas
  de evidencia y precedencia de fuentes, la división de roles Cowork / Claude Code y las heurísticas para
  detectar problemas temprano.
metadata:
  version: "0.1.0"
---

# Guía del discovery (TECRO-BLP)

Orquestar el discovery de un proyecto desde el día 1 hasta tener **documento de alcance**, **documento
funcional por MVP**, **estimación** y **borradores de tickets** listos para Jira. Esta skill no produce
documentos: ubica al proyecto en una etapa, dice qué falta y deriva a la skill que corresponde.

## Cómo usar esta guía en una sesión

1. Si el proyecto no tiene carpeta ni `CLAUDE.md` propio → derivar a **iniciar-discovery**.
2. Si ya existe, leer el `CLAUDE.md` del proyecto, `wiki/index.md`, `wiki/log.md` (últimas entradas),
   `01-discovery/DUDAS.md` y `01-discovery/DECISIONES.md`. Con eso, diagnosticar la etapa con la tabla de
   salida de cada etapa (abajo) y decirle al usuario en 3-5 líneas: dónde está, qué bloquea, qué sigue.
3. Derivar a la skill de la etapa. No duplicar su trabajo acá.

## Las etapas y su skill

| # | Etapa | Skill | Sale cuando… |
|---|---|---|---|
| 0 | Arranque | **iniciar-discovery** | Existe la estructura, el `CLAUDE.md` del proyecto, el inventario de inputs con la **línea base** marcada, el mapa de personas y la wiki vacía con su contrato |
| 1 | Ingesta de inputs | **ingerir-fuente** | Cada input del cliente está inventariado, leído y citado en la wiki |
| 2 | Relevamiento (reuniones) | **ingerir-fuente** + **gestionar-dudas** | Cada reunión tiene resumen, decisiones registradas y dudas nuevas con responsable |
| 3 | Análisis de artefactos | **ingerir-fuente** (modo artefacto) | Las fórmulas / queries / contratos se contrastaron con lo dicho; cada divergencia es una duda o una decisión |
| 4 | Modelo conceptual | (wiki) **ingerir-fuente** | La wiki tiene los procesos (lista cerrada), reglas, datos, glosario y personas; las homonimias están resueltas |
| 5 | Documento de alcance | **redactar-alcance** | Alcance interno vivo + propuesta para el cliente; MVPs, dentro/fuera, supuestos y riesgos explícitos |
| 6 | Estimación | **estimar-proyecto** | Tareas por MVP/sprint con SP, capacidad, camino crítico; horas para la propuesta |
| 7 | Documento funcional por MVP | **redactar-funcional** | As-is, reglas, datos, flujo y estados, interfaces, tickets candidatos, definiciones abiertas, trazabilidad |
| 8 | Validación con usuarios | **gestionar-dudas** (cuestionario) | Cuestionario enviado; respuestas ingeridas; supuestos confirmados o descartados |
| 9 | Backlog | **generar-tickets** | Épica + borradores aprobados + prompt para que Claude Code haga re-baseline y carga en Jira |
| ∞ | Mantenimiento | **revisar-consistencia** | Auditoría periódica sin hallazgos críticos abiertos |

Las etapas 1-4 son un ciclo (cada reunión reabre algo), no una cascada. Esperar reescribir el modelo y el
alcance varias veces en las primeras semanas. Las etapas 5-9 pueden repetirse **por MVP**.

## Premisas (no negociables)

1. **Los artefactos del cliente son verdad; las conversaciones son interpretación.** Un Excel con
   fórmulas, una query, un contrato de interfaz, un manual vigente, son fuente primaria. Las reuniones
   explican el porqué. Si chocan, gana el artefacto y la diferencia se vuelve duda.
2. **Hay una línea base del alcance declarada desde el día 1** (un input, o un conjunto). Lo que aparezca
   después y no esté en la línea base es **fuera del alcance inicial**: se registra como antecedente en un
   anexo, no genera tarea, estimación ni reapertura de dudas, salvo decisión explícita del PM/TL.
3. **Toda decisión tiene fecha, fuente, quién decidió y motivo.** Sin eso se vuelve a discutir.
4. **Toda duda tiene una persona responsable** (no "el cliente") y qué bloquea.
5. **A falta de definición, se avanza con supuestos provisorios explícitos**: qué se asume, con qué
   pregunta se confirma y qué ticket se toca si cambia. Diseñarlos para que un cambio quede acotado.
6. **Un comentario o un diseño de nuestro propio código no es evidencia del negocio.** Es una suposición
   nuestra endurecida en código. Las fuentes válidas son las del cliente.
7. **Lo vigente arriba, la historia abajo.** Los términos y diseños reemplazados se registran como
   derogados (alias en la wiki), no se borran ni se mezclan con lo vigente.
8. **El glosario es el primer artefacto**, no el último. Homonimias y alias de personas se resuelven
   apenas aparecen.

## Precedencia de fuentes ante conflicto

Ver `references/estructura-y-convenciones.md` §Precedencia. Resumen: línea base del cliente > artefactos
vivos del cliente > transcripciones > resúmenes > notas propias. Para "cómo está construido hoy", el repo
manda. Para el backlog, después de la carga, Jira manda. Para "qué significa algo en el dominio", la wiki
manda (y se corrige si contradice a una fuente de mayor rango).

## División de roles

- **Cowork (esta sesión) actúa como manager**: análisis, discovery, documentos, decisiones, borradores
  de tickets y redacción de prompts one-off en `13-prompts/`.
- **Claude Code en el repo** implementa y es el único que opera Jira/GitHub vía MCP: ejecuta el prompt,
  hace re-baseline contra el código real y carga los tickets aprobados.
- No crear tickets en Jira desde Cowork ni modificar repos del equipo desde Cowork. No volver a preguntar
  esta división.

## Cuándo preguntar al usuario y cuándo avanzar

- Preguntar antes de: declarar o cambiar la línea base, cerrar una duda sin fuente, convertir una duda en
  supuesto, sacar algo del alcance, mandar un cuestionario, dar por aprobados borradores de tickets.
- Avanzar sin preguntar en: resúmenes de reunión, altas de dudas, actualización de wiki y log,
  inventario de inputs, auditorías de consistencia (reportar, no corregir lo sustantivo).
- Usar AskUserQuestion para decisiones con opciones claras; poner la recomendación primero.

## Heurísticas y anti-patrones

Leer `references/heuristicas.md` al diagnosticar un discovery trabado o antes de una reunión con el
cliente. Incluye: homonimias, alias de personas, ownership ambiguo ("lo hacemos acá"), decisiones
latentes, excepciones no documentadas, documentación del cliente desactualizada, personas que se van,
fallas silenciosas de datos, y la tabla de anti-patrones.

## Contexto del equipo

Leer `references/contexto-tecro-blp.md` para los valores habituales del equipo (stack, herramientas,
autorización, convenciones de Jira y documentación). Son **valores por defecto a confirmar** en el
arranque de cada proyecto, nunca supuestos silenciosos.

## Referencias

- `references/estructura-y-convenciones.md` — árbol de carpetas, qué es read-only, IDs, nombres de
  archivo, precedencia de fuentes, versionado y archivo.
- `references/heuristicas.md` — señales tempranas de problemas y anti-patrones, con ejemplos de SEPADIG.
- `references/contexto-tecro-blp.md` — stack y convenciones habituales del equipo.
