---
name: ingerir-fuente
description: >
  Procesa una fuente nueva o actualizada del discovery y la vuelca a los registros y a la wiki. Usar cuando
  el usuario dice "ingerí esta transcripción", "resumí la reunión de hoy", "llegó un Excel / unas queries
  / un contrato del cliente", "analizá este archivo del cliente", "llegaron las respuestas del
  cuestionario", "actualizá la wiki con esto", o comparte una minuta, mail o chat con definiciones. Extrae
  decisiones, dudas, supuestos, términos y personas con fecha y fuente, contrasta artefactos contra lo
  dicho, actualiza la wiki y el log, y reporta impactos en documentos y tickets.
metadata:
  version: "0.1.0"
---

# Ingerir una fuente

Toda información nueva entra al proyecto por acá. El objetivo es que nada quede sólo en una
transcripción o en la cabeza de alguien: cada decisión, duda y término termina registrado y citado.

## Paso 1 · Clasificar y guardar el crudo

| Tipo de fuente | Dónde se guarda (sin modificar) | Modo |
|---|---|---|
| Transcripción de reunión | `11-reuniones/transcripts/` | Reunión |
| Minuta / resumen ajeno, mail, chat | `11-reuniones/transcripts/` o `12-notas/` | Reunión |
| Artefacto del cliente (Excel, SQL, manual, contrato, layout) | `01-discovery/input-cliente/` + renglón en `INVENTARIO.md` | Artefacto |
| Respuestas a un cuestionario | `01-discovery/cuestionarios/respuestas/` | Respuestas |
| Código o docs de un repo | No se copia: se cita con rama y fecha del último commit | Repo |

Si un artefacto es una versión nueva de uno inventariado, registrarlo como input nuevo, marcar el viejo
como reemplazado y **comparar contra la línea base** (heurística H9 de guia-discovery): lo que no está en
la línea base va a un anexo, no al alcance.

## Paso 2 · Leer completo

Leer la fuente entera antes de escribir. Para archivos binarios (xlsx, docx, pdf) usar las herramientas
de lectura correspondientes; para xlsx con fórmulas, leer fórmulas, no sólo valores. Los CSV del cliente
DB2 suelen venir en Latin-1.

## Paso 3 · Extraer según el modo

### Modo reunión
Escribir `11-reuniones/resumenes/AAAA-MM-DD_<tema>.md` con `references/plantilla-resumen-reunion.md`.
Puntos que no se pueden saltear:
- **Decisiones tomadas**, aunque nadie las haya llamado así (H7). Cita textual corta + minuto.
- **Dudas nuevas** y **dudas respondidas** (con la cita que las responde).
- **Ownership**: quién hace qué; si el sujeto es ambiguo, es una duda (H5).
- **Términos y personas nuevos**; nombres mal transcriptos se marcan, no se corrigen por intuición (H4).
- **Acciones**: quién, qué, para cuándo.
- **Qué cambia**: documentos y borradores afectados.

### Modo artefacto
Seguir `references/analisis-artefactos.md`. Producir o actualizar el análisis en
`01-discovery/analisis/` (fórmulas, queries, trazabilidad, grano, unidades, cobertura). Cada divergencia
entre lo que se dijo y lo que muestra el artefacto es una **duda** (o se cierra con una decisión si ya
hay respuesta). Gana el artefacto.

### Modo respuestas
Mapear cada respuesta `P-##` a su `D-###` / `SUP-##` (tabla interna del cuestionario). Por cada una:
cerrar la duda con la respuesta como fuente; confirmar o descartar el supuesto; listar el ticket o
sección afectada ("si cambia, se toca"). Respuestas ambiguas → nueva duda, no interpretación.

### Modo repo
Citar con rama y fecha del último commit. Usarlo para "cómo está construido", nunca como evidencia de
una regla de negocio (H14). Si algo sorprende, pedir al usuario que actualice la copia local (H15).

## Paso 4 · Actualizar registros

- `01-discovery/DUDAS.md`: altas y cierres (formato en `../gestionar-dudas/references/plantilla-registro.md`).
  Antes de dar de alta, buscar duplicados.
- `01-discovery/DECISIONES.md`: decisiones con fecha, quién, fuente, motivo, qué duda cierra, qué impacta.
  Si reemplaza a otra, la vieja pasa a `Reemplazada por DEC-###`.
- Supuestos nuevos sólo si el usuario los acepta (proponerlos al final).

## Paso 5 · Actualizar la wiki

Seguir `references/wiki-contrato.md` (operación *Ingest*): listar páginas afectadas, crear las que
falten, actualizar lo vigente arriba y mover lo reemplazado a `## Historia`, citar la fuente en cada
afirmación nueva, actualizar `glosario.md`, `personas/`, `index.md`. Agregar la entrada en `log.md`.

## Paso 6 · Propagar y reportar

No reescribir en silencio documentos ya revisados por el usuario (alcance, funcional, borradores). Listar
los impactos y proponer el cambio. Reporte al usuario, corto:
1. Qué se registró (n decisiones, n dudas nuevas, n cerradas, páginas de wiki tocadas).
2. **Conflictos** que necesitan su decisión (fuente vs. fuente, cambio de alcance, algo fuera de la
   línea base).
3. Documentos o tickets afectados y la propuesta.

## Reglas

- Nunca editar el crudo. Nunca cerrar una duda sin cita.
- Una cosa dicha una vez es "se mencionó", no una regla general.
- Lo que no se entendió se registra como duda; no se rellena con suposiciones.
