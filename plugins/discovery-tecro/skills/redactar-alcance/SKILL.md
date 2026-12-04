---
name: redactar-alcance
description: >
  Redacta y mantiene el documento de alcance de un proyecto del equipo TECRO-BLP, en dos vistas: el
  alcance interno vivo y la propuesta para el cliente con el formato "Documento de estimación / propuesta
  técnica" de TECRO. Usar cuando el usuario dice "armá el documento de alcance", "actualizá el alcance",
  "qué entra y qué no", "definamos los MVPs", "preparame la propuesta para el cliente", "pasá el alcance
  al formato TECRO", o cuando un cambio de decisión afecta lo que entra en el proyecto.
metadata:
  version: "0.1.1"
---

# Redactar el alcance

Dos archivos en `02-alcance/`, uno derivado del otro:

| Archivo | Para quién | Contenido |
|---|---|---|
| `<COD>_Alcance.md` | Equipo | Vivo. MVPs, procesos, dentro/fuera con motivo, decisiones, supuestos, bloqueadores, riesgos, hitos, trazabilidad. Plantilla: `references/plantilla-alcance-interno.md` |
| `<COD>_Propuesta.md` | Cliente | Formato TECRO 01-08 y secciones opcionales, sin IDs internos ni nombres técnicos innecesarios. Plantilla: `references/plantilla-propuesta.md` |

## Requisitos previos

Verificar y, si falta algo, decirlo antes de redactar (no rellenar):
- Línea base declarada (`INVENTARIO.md` + DEC). Sin línea base, el alcance es borrador con advertencia.
- Procesos identificados en la wiki como **lista cerrada**.
- Dudas de categoría Alcance/Estratégico: cuáles están abiertas y qué bloquean.
- Para la propuesta: estimación hecha con **estimar-proyecto** (sección 08). Si no existe, dejar la
  sección como pendiente y avisar.

## Cómo redactar el alcance interno

1. Leer `wiki/index.md`, páginas de procesos, `DECISIONES.md`, `DUDAS.md`, `INVENTARIO.md` y los
   resúmenes de reunión recientes.
2. **MVPs**: agrupar procesos/capacidades en entregables con valor por sí mismos; asignar peso relativo y
   dependencias. Un MVP debería poder ir a producción solo.
3. **Dentro / fuera**: cada ítem fuera de alcance con **motivo y fuente** (decisión, fuera de línea base,
   lo hace otro equipo, se gestiona por script, etc.). Lo que apareció fuera de la línea base va a un
   **Anexo · antecedentes fuera de la línea base**.
4. **Responsabilidades**: tabla de quién hace qué cuando intervienen equipos del cliente o terceros.
5. **Supuestos provisorios** vigentes (de `DECISIONES.md`) y **bloqueadores** (dudas que bloquean un
   MVP), con responsable.
6. **Riesgos** con mitigación. Toda duda escalada es un riesgo.
7. **Métrica de éxito** acordada (o duda abierta si no la hay).
8. Cada afirmación no obvia con fuente.

Al reescribir una versión ya revisada: archivar la anterior y agregar arriba "Qué cambió respecto de la
versión anterior" con fecha.

## Cómo derivar la propuesta para el cliente

- Tomar del alcance interno lo que el cliente necesita saber; nunca IDs `D-`/`DEC-`/`SUP-`, nombres de
  personas del equipo en riesgos, ni decisiones internas sin validar.
- Redacción clara y en negocio. Mantener los nombres del dominio del cliente (con el glosario al final).
- Sección 06 (limitaciones y supuestos): incluir los supuestos que el cliente debe conocer y las
  limitaciones verificadas del proyecto; no copiar exclusiones de otras propuestas (`references/plantilla-propuesta.md`).
- Sección 08: copiar la tabla de horas de la estimación; agregar la observación estándar.
- Antes de entregar, recorrer el checklist de la plantilla.

## Reglas

- El alcance no se agranda por acumulación: todo ítem nuevo necesita una decisión con fuente.
- Si una decisión cambia un MVP ya estimado, avisar que hay que re-estimar.
- Preguntar al usuario antes de sacar algo del alcance o de mover un ítem entre MVPs.


## Formato del equipo y anexos
Al derivar una propuesta TECRO-BLP, leer ../estimar-proyecto/references/formato-equipo-tecro.md, relativo a esta carpeta.
Tomar la estructura y voz de Sepadig/Mailing y el patrón por componentes/anexo técnico de PPEE. Las secciones de bocetos y glosario son opcionales; no inventar material para completarlas.
No trasladar roles, porcentajes, horas, Dockerfiles, microservicios ni exclusiones de despliegue de otra propuesta. Mantener el alcance autorizado; si una regla aún es abierta, exponerla como condición o variante.
