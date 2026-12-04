---
name: revisar-consistencia
description: >
  Audita la consistencia de la documentación de un proyecto en discovery del equipo TECRO-BLP: dudas
  envejecidas o sin responsable, decisiones sin fuente, supuestos sin pregunta, términos derogados en uso,
  wiki desactualizada, alcance/funcional/borradores desalineados entre sí o con el repo y Jira. Usar cuando
  el usuario dice "hacé un lint", "revisá la consistencia", "auditá la documentación", "qué está
  desactualizado", "está todo alineado?", antes de enviar un documento al cliente, o antes de generar
  tickets.
metadata:
  version: "0.1.0"
---

# Revisar consistencia (lint)

Producir `wiki/lint/AAAA-MM-DD.md` con hallazgos por severidad y reportar un resumen al usuario.
**Reportar, no corregir** lo sustantivo; corregir sólo lo mecánico (links rotos, índice de wiki, IDs
mal formados) y decirlo.

## Alcance de la revisión

Por defecto, todo el proyecto. Si el usuario pide algo puntual ("antes de mandar la propuesta", "antes de
los tickets del MVP2"), limitarse a los chequeos de ese momento (marcados en el checklist).

## Procedimiento

1. Leer `CLAUDE.md`, `INVENTARIO.md`, `DUDAS.md`, `DECISIONES.md`, `wiki/index.md`, `wiki/log.md` y los
   documentos de `02-alcance/` y `04-backlog/` vigentes.
2. Recorrer `references/checklist.md`. Para cada hallazgo: severidad, qué, dónde (archivo §sección o
   línea), evidencia, acción propuesta.
3. Si hay repos o Jira involucrados, decir qué se pudo verificar y qué no (fecha del último commit leído;
   Jira no es accesible desde Cowork: proponer la verificación como prompt para Claude Code).
4. Escribir el archivo de lint con `references/checklist.md` §Formato y agregar la entrada en
   `wiki/log.md`.
5. Reporte al usuario: cantidad por severidad, los críticos en una línea cada uno y qué se corrigió solo.

## Severidades

- 🔴 **Crítico**: puede producir un ticket, una entrega o una respuesta al cliente incorrecta (contradicción
  entre fuentes vigentes, regla sin fuente que entra en un ticket, dato al cliente con IDs internos).
- 🟡 **Importante**: deuda que se vuelve crítica si se deja (duda bloqueante envejecida, supuesto vencido,
  wiki atrasada respecto de una decisión).
- ⚪ **Menor**: formato, links, índices.

## Reglas

- No reabrir decisiones cerradas: si algo las contradice, es un hallazgo con la evidencia.
- Los documentos históricos (registros de un momento) no se corrigen línea por línea: sólo se verifica
  que los términos derogados estén en el glosario.
