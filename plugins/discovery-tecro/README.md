# discovery-tecro

Plugin para el discovery de proyectos nuevos del equipo TECRO-BLP, destilado de lo aprendido en SEPADIG.
Lleva un proyecto desde el día 1 hasta tener **documento de alcance**, **propuesta para el cliente**,
**estimación**, **documento funcional por MVP** y **borradores de tickets** listos para cargar en Jira
mediante Claude Code.

Cubre cuatro tipos de proyecto: automatizar un proceso manual, sistema nuevo, evolutivo sobre un sistema
existente e integración entre sistemas.

## Skills

| Skill | Cuándo |
|---|---|
| `guia-discovery` | Punto de entrada: "¿en qué etapa estamos?", "¿qué sigue?". Etapas, reglas, heurísticas |
| `iniciar-discovery` | Día 1: preguntas de arranque, carpetas, `CLAUDE.md`, inventario y línea base, registros, wiki, kickoff |
| `ingerir-fuente` | Llega una transcripción, un Excel, queries, un contrato, respuestas de usuarios |
| `gestionar-dudas` | Altas y cierres de dudas, decisiones, supuestos, revisión semanal, cuestionarios (md + xlsx) |
| `redactar-alcance` | Alcance interno vivo + propuesta para el cliente en formato TECRO |
| `estimar-proyecto` | SP por sprint, capacidad, camino crítico, horas para la propuesta |
| `redactar-funcional` | Documento funcional por MVP, base de los tickets |
| `generar-tickets` | Épica + borradores (formato MVP3) → aprobado → prompt de re-baseline y carga para Claude Code |
| `revisar-consistencia` | Lint de la documentación antes de entregar o de generar tickets |

## Flujo típico

```
iniciar-discovery
  └─► ingerir-fuente ⇄ gestionar-dudas      (por cada reunión / input; la wiki se actualiza sola)
        └─► redactar-alcance ─► estimar-proyecto ─► propuesta al cliente
              └─► redactar-funcional (por MVP) ─► gestionar-dudas (cuestionario) ─► ingerir-fuente (respuestas)
                    └─► generar-tickets ─► Claude Code (re-baseline + carga en Jira)
revisar-consistencia: antes de cada entrega
```

## División de roles

Cowork actúa como **manager** (discovery, documentos, decisiones, borradores, prompts). **Claude Code en
el repo** implementa y es el único que opera Jira/GitHub. El plugin no crea tickets en Jira.

## Convenciones principales

- Línea base del alcance declarada desde el día 1; lo que aparece fuera va a un anexo.
- Registros en Markdown (`DUDAS.md`, `DECISIONES.md`); cuestionarios también en Excel limpio para enviar.
- IDs que no se reusan: `IN-##`, `D-###`, `DEC-###`, `SUP-##`, `P-##`, `RSG-##`, `C-##`.
- Wiki por concepto desde el día 1 (compatible con Obsidian).
- Los artefactos del cliente ganan sobre lo dicho en reuniones; los comentarios de nuestro código no son
  evidencia de reglas de negocio.

## Requisitos

Las skills no requieren conectores. El renderizador PDF opcional usa reportlab y fonttools. Para trabajar sobre la carpeta del proyecto en la computadora, la sesión tiene
que estar vinculada a ella. Para la carga en Jira se usa Claude Code con el MCP de Atlassian.


## Actualización 0.1.1 - formato TECRO-BLP
Se incorpora la convención de estimaciones observada en Sepadig, Mailing y PPEE: identidad visual, ocho secciones comunes, alcance por componentes, anexo técnico y tabla # / TAREA / HORAS.
El recurso está en skills/estimar-proyecto/references/formato-equipo-tecro.md. Incluye marca, fuente Space Grotesk con licencia OFL y un renderizador PDF local opcional que requiere reportlab y fonttools.
Se precisan los límites de estimación sin velocidad medida: Fibonacci separado de horas, discovery por relevar cuando no haya registro, reservas explícitas y equipo confirmado sin duplicar BE/FE. Las plantillas de otros proyectos no aportan requisitos ni exclusiones por sí solas.
Esta distribución no contiene copias completas de las propuestas de referencia, credenciales ni información de PRECA. No requiere Drive; puede consultar referencias conectadas cuando la sesión tenga autorización.
