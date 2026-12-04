# Contexto habitual del equipo TECRO-BLP

Valores por defecto para proyectos que TECRO desarrolla para el Banco de La Pampa (BLP). **Confirmarlos
en el arranque** (iniciar-discovery los pregunta) y registrar en el `CLAUDE.md` del proyecto los que
apliquen. Nunca asumirlos en silencio en un documento para el cliente.

## Equipo y roles (genéricos)

| Rol | Hace |
|---|---|
| PM / TL | Conduce el discovery, decide alcance técnico, aprueba borradores, escribe prompts |
| Dev BE | Implementa backend (vía Claude Code en el repo) |
| Dev FE | Implementa el portal (vía Claude Code en el repo FE) |
| Usuarios operativos (cliente) | Hacen hoy el proceso; validan reglas y cuestionarios |
| Referente técnico (cliente) | Conoce tablas, queries, ambientes, accesos |
| Sponsor / PM del cliente | Aprueba alcance y fechas; destraba responsables |

## Stack habitual

- **Backend**: Java 21 · Spring Boot 3.x · Spring Batch para procesos batch · JTOpen + dialecto DB2 for i ·
  Gradle. SQL externalizado en `src/main/resources/sql/`.
- **Base**: DB2 for i (AS400). Schemas por área (p. ej. `PRESTAMOS`). Consultas de diagnóstico de sólo
  lectura con `WITH UR`. Ojo: `EXISTS` dentro de `CASE` en el SELECT no es válido; reescribir con
  `LEFT JOIN` a un `SELECT DISTINCT`.
- **Tests**: Mockito puro para services, `@WebMvcTest` para controllers, `@DataJpaTest` + H2 `MODE=DB2`
  con datasets por test para repositorios. Lo que H2 no cubre (dialecto real, locks, performance, mails,
  E2E) se lista como tests especiales.
- **Frontend**: sección dentro del portal `blp-ui-admin-elstar` (React + Vite + TS + Tailwind + Redux
  Toolkit + TanStack Table), desarrollado y mantenido por TECRO. **No confundir con la web del banco**,
  que mantiene BLP.
- **Autenticación**: la API de Login del banco emite el JWT; el backend sólo lo valida.
- **Autorización**: allowlist única de roles por variable de entorno (`ALLOWED_ROLES`, con prefijo
  `ROLE_`). Los roles reales los confirma el referente técnico del banco por ambiente.
- **Ejecución de procesos**: el scheduler es del banco; el sistema expone endpoints de lanzamiento.
- **Mail**: SMTP del banco (credenciales y ambiente de QA suelen ser un pendiente externo).
- **Exportes del cliente**: CSV del cliente DB2 suelen venir en Latin-1.

## Herramientas

- **Jira**: un proyecto por sistema, con prefijo `<COD>-`. Épica por MVP. Tickets tipo `Task`. Links
  `is blocked by` sólo para dependencias reales.
- **Confluence**: espacio por proyecto. Se documentan definiciones finales de producto (no la historia).
- **GitHub**: repos BE y FE separados. Los PRs pueden ir en cadena; los tickets nuevos se apilan sobre la
  punta de la cadena, no sobre `develop`.
- **Claude Code en el repo**: implementación, re-baseline de borradores, carga en Jira, Confluence.
- **Cowork**: discovery, análisis, documentos, borradores, prompts.

## Convenciones de documentación del repo

- `docs/DECISIONS.md` (tier 1): decisiones de diseño técnico, numeradas por sección (`§N`). El primer
  ticket de cada épica las registra.
- `CLAUDE.md` del repo (tier 2) y `.claude/skills/` (tier 3).
- OpenAPI versionado; todo PR que cambia un endpoint lo regenera.
- Prefijo de tablas por sistema (p. ej. `SEPADIG_`).

## Formato de documentos al cliente

El documento de alcance que se entrega usa el formato "Documento de estimación / propuesta técnica":
01 Contexto · 02 Objetivos · 03 Alcance · 04 Fuera de alcance · 05 Roadmap · 06 Limitaciones y supuestos ·
07 Entregables · 08 Planificación – tiempos y dedicaciones · 09 Maquetado UI · 10 Glosario. Ver
redactar-alcance.
