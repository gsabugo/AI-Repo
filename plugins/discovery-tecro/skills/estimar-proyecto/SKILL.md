---
name: estimar-proyecto
description: >
  Estima el esfuerzo de un proyecto del equipo TECRO-BLP a partir del alcance y, si existen, los
  documentos funcionales: tareas por MVP y sprint con story points, separación BE/FE/gestión, capacidad,
  camino crítico, escenarios de capacidad, bloqueadores por sprint y horas para la propuesta
  al cliente. Usar cuando el usuario dice "estimemos", "cuántos sprints son", "armá el plan de sprints",
  "pasame la estimación en horas", "re-estimá el MVP2", "cuánto suma", o cuando un cambio de alcance
  obliga a re-estimar.
metadata:
  version: "0.1.1"
---

# Estimar el proyecto

Salida: `02-alcance/<COD>_Estimacion.md` (interna, plantilla en `references/plantilla-estimacion.md`) y
la tabla de horas que consume la sección 08 de la propuesta (redactar-alcance).

## Requisitos previos

Usar el equipo, el sprint, la dedicación y la autorización ya establecidos en la conversación y los registros. Preguntar sólo lo que siga faltando y afecte materialmente la estimación.
Con reglas abiertas, avanzar con componentes conocidos y escenarios identificados. No atribuir una decisión a negocio para cerrar una cifra.
Leer references/formato-equipo-tecro.md cuando la salida siga el formato TECRO-BLP. Ese documento reúne el estilo de Sepadig, Mailing y PPEE y los criterios para no heredar horas ni alcance de sus ejemplos.
Registrar capacidad y factor SP-horas sólo si existen. Sin medición, estimar horas por tarea, proponer Fibonacci aparte y explicar las hipótesis de calendario.
El discovery consumido se informa por separado; sin registro, queda por relevar.

## Método

1. **Descomponer por MVP** en tareas BE, FE y gestión, a partir de procesos, pantallas, interfaces y
   salidas del alcance (y del funcional si existe). Usar `references/plantilla-estimacion.md` §Checklist
   de tareas que se olvidan.
2. **Estimar cada tarea** en SP (escala Fibonacci 1-2-3-5-8-13; lo que pase de 13 se parte). Marcar con
   ⚠️ las que dependen de una duda o supuesto y nombrarlo.
3. **Armar sprints**: objetivo en una línea, tareas BE/FE con SP, entregable verificable, dependencias.
   Respetar la capacidad; si un sprint la excede, moverlo o partir.
4. **Camino crítico y paralelización**: qué sprints dependen de cuáles; qué puede ir en paralelo con un
   segundo dev. Si el equipo ya está definido, no exigir otro staffing: comparar capacidades o decisiones de alcance que cambien el calendario.
5. **Bloqueadores por sprint**: dudas abiertas que bloquean cada sprint, con responsable y fecha límite
   ("tiene que estar respondida antes del inicio de S<n>").
6. **Riesgos** con mitigación (de alcance y propios de la estimación).
7. **Horas para la propuesta**: convertir sólo si hay un factor acordado; en caso contrario, usar horas estimadas por tarea. Separar reserva y consumido, sin doble conteo de los bloques no-desarrollo
   (discovery consumido, gestión de proyecto, análisis y diseño, testing y releases, documentación).
8. **Verificar la aritmética con código** (sumas por sprint, por rol, totales y porcentajes), no a ojo.

## Re-estimación

Ante un cambio de alcance: archivar la versión anterior, poner arriba "Qué cambió" (decisión que lo
dispara, delta de SP y de calendario), y avisar si la propuesta al cliente queda desactualizada.

## Reglas

- La estimación interna puede tener detalle técnico; la tabla para el cliente, no.
- No ocultar incertidumbre: rango o ⚠️ con el supuesto, en vez de un número falsamente preciso.
- Las horas de discovery ya consumidas se informan aparte.


## Presentación
La estimación interna conserva Fibonacci y trazabilidad. La propuesta TECRO usa las ocho secciones comunes y la tabla # / TAREA / HORAS según references/formato-equipo-tecro.md. Para varias R, producir una propuesta independiente por alcance y declarar dependencias y escenarios.
Cuando sólo se adapta el formato, conservar los totales y documentar cualquier reclasificación. El renderizador opcional scripts/render_propuesta.py usa Markdown y una ficha JSON (title, proyecto, fecha, version, cliente opcional).
