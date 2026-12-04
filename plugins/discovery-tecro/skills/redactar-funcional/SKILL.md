---
name: redactar-funcional
description: >
  Redacta el documento funcional de un MVP (alcance funcional detallado) que sirve de base para generar
  los tickets de Jira: proceso actual, reglas de negocio, modelo de datos, flujo y estados, interfaces,
  backend y frontend, decisiones y supuestos, tickets candidatos, definiciones abiertas y trazabilidad.
  Usar cuando el usuario dice "armá el funcional del MVP2", "documento funcional", "alcance funcional",
  "bajemos el MVP a detalle", "qué tickets salen de esto", o cuando un MVP del alcance está listo para
  pasar a backlog.
metadata:
  version: "0.1.0"
---

# Redactar el documento funcional de un MVP

Salida: `02-alcance/<COD>_Funcional_MVP<n>.md`, con la plantilla de `references/plantilla-funcional.md`.
Es el insumo directo de **generar-tickets**: lo que no esté acá no debería aparecer en un ticket.

## Requisitos previos

- El MVP está en el alcance vigente, con su fuera de alcance.
- Las reglas del MVP están en la wiki con fuente; las dudas que lo bloquean están identificadas.
- Para evolutivos: estado de partida leído del repo (rama, commit, fecha). Si la copia local puede estar
  vieja, pedir actualización antes.

## Cómo redactarlo

1. **Decisiones de alcance** del MVP primero (§1), agrupadas por ronda con fecha y quién decidió. Las que
   todavía no están, como supuestos provisorios con "se confirma con / si cambia, se toca" (§1.x).
2. **Contexto y objetivo** (§2) en lenguaje de negocio, con una cita del usuario si la hay.
3. **Estado de partida** (§3): qué existe hoy (sistemas, repos, tablas, procesos ya construidos) que el
   MVP reusa o modifica.
4. **El proceso hoy** (§4), según el tipo de proyecto: as-is con cómo se obtiene cada dato (proceso
   manual), casos de uso (sistema nuevo), comportamiento actual y qué cambia (evolutivo), o flujo entre
   sistemas (integración). Citar fórmulas, queries o contratos.
5. **Alcance funcional backend** (§5): reglas, modelo de datos, flujo de la ejecución y **máquina de
   estados**, endpoints/interfaces, salidas, manejo de fallas (fuente vacía, datos incompletos,
   reintentos, idempotencia). Preguntar por cada fuente: unidad, período, cobertura, vacío (H12).
6. **Alcance funcional frontend** (§6): pantallas, qué muestra y qué permite, estados vacíos y de error,
   permisos.
7. **Tickets candidatos** (§7): tabla `C-##` con título, BE/FE, dependencias y supuesto que lo afecta.
   Granularidad: cada ticket entregable y verificable por sí solo; los que tocan MVPs anteriores, chicos
   y temprano. Primer ticket: registrar las decisiones de diseño en `docs/DECISIONS.md` del repo.
8. **Definiciones abiertas** (§8) con su `D-###` y qué tickets bloquean.
9. **Fuera de alcance** del MVP (§10) y **trazabilidad** (§11): cada tema con su fuente.

Para diagramas de flujo o estados, usar Mermaid en el documento (y guardar el `.mmd` en `09-diagramas/`
si se reutiliza).

## Revisión antes de entregar

- Cada regla de negocio tiene fuente del cliente (no un comentario de nuestro código).
- Cada supuesto está en `DECISIONES.md` y enlazado a la pregunta que lo confirma.
- Ningún ticket candidato sin regla o capacidad que lo justifique en §5/§6.
- Los términos coinciden con el glosario; los derogados no aparecen.
- Si el MVP toca código existente, está dicho qué no se puede romper.

## Reglas

- Iterar con el usuario por secciones en documentos largos: primero §1-§4, luego §5-§6, luego §7-§11.
- Al reescribir una versión revisada: archivar y agregar "§0 Qué cambió".
- Las decisiones técnicas que salen acá se documentan en el repo con el primer ticket; este documento
  queda como registro y como fuente hasta entonces.
