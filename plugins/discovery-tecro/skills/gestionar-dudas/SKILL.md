---
name: gestionar-dudas
description: >
  Mantiene el registro de dudas, decisiones y supuestos del discovery y arma los cuestionarios para los
  usuarios del cliente. Usar cuando el usuario dice "agregá esta duda", "cerrá la D-012", "qué dudas
  tenemos abiertas", "revisión semanal de dudas", "qué hay que preguntarle a las usuarias", "armá el
  cuestionario", "revisá las preguntas antes de mandarlas", "pasalo a Excel para enviar", "convertí esto
  en supuesto", o "preparame la reunión de cierre de dudas". Aplica la pasada mantener / eliminar /
  convertir en validación, redacta en sí/no con ejemplos ficticios y origen del dato, y exporta un Excel
  limpio para enviar más un registro interno.
metadata:
  version: "0.1.0"
---

# Gestionar dudas, decisiones y supuestos

Los registros viven en `01-discovery/DUDAS.md` y `01-discovery/DECISIONES.md`, con el formato de
`references/plantilla-registro.md`. Los cuestionarios, en `01-discovery/cuestionarios/`.

## Operaciones

### Alta de duda
1. Buscar duplicados o dudas relacionadas (por tema y por palabras clave). Si existe, ampliar esa.
2. Completar: categoría, tema, pregunta concreta, **por qué importa**, **responsable persona** (nunca "el
   cliente"), **qué bloquea** (MVP, documento, ticket), prioridad, fecha de alta, fuente.
3. ID correlativo siguiente; nunca reusar.

### Cierre
Requiere respuesta **y fuente** (reunión con minuto, mail, artefacto, cuestionario). Si la respuesta es
una decisión, darla de alta en `DECISIONES.md` y enlazarla. Si la respuesta cambia documentos o
borradores, listar los impactos (no reescribir en silencio). Estados posibles en
`references/plantilla-registro.md`.

### Convertir en supuesto
Cuando una duda bloquea y no hay respuesta a tiempo, **proponer** al usuario un supuesto provisorio:
qué se asume, por qué, con qué pregunta se confirma, qué ticket/sección se toca si cambia y, si aplica,
"pasa a firme si no hay respuesta antes de <fecha>". Diseñarlo para que un cambio quede acotado a un
ticket y no toque el modelo de datos ni el FE. Sólo registrarlo con la aprobación del usuario.

### Revisión semanal
Generar un reporte corto (en el chat o en `01-discovery/revision-dudas-AAAA-MM-DD.md` si lo pide):
- Abiertas por responsable y por lo que bloquean, ordenadas por prioridad y antigüedad.
- **≥ 2 semanas sin respuesta** → proponer escalar al PM del cliente / verificar que el responsable siga
  activo. **≥ 3 semanas** → proponer convertir en riesgo o en supuesto.
- Supuestos provisorios con fecha de "pasa a firme" vencida.
- Dudas que ya parecen respondidas en fuentes ingeridas (proponer cierre con cita).
- Agenda para la reunión de cierre de dudas (30 min), agrupada por persona.

### Armar un cuestionario para usuarios
Seguir `references/cuestionario.md`. Resumen del flujo:
1. Seleccionar candidatas: dudas abiertas cuyo responsable es ese grupo de usuarios + supuestos
   provisorios que ellos deben confirmar.
2. **Pasada de triage**, una por una, con justificación y fuente: **Mantener** · **Eliminar** (obvia, ya
   resuelta, decisión interna del equipo, tarea nuestra o de pre-producción, fuera de alcance) ·
   **Convertir en validación** (hay una decisión o supuesto: se le cuenta cómo funciona y se pregunta si
   es correcto).
3. Presentar la tabla de triage al usuario y **esperar su aprobación** antes de redactar. Aplicar sus
   correcciones.
4. Redactar con las reglas de estilo (sí/no, ejemplos ficticios, origen del dato, sin tecnicismos).
5. Generar dos salidas: `.md` interno (con tabla de mapeo P → D/SUP/ticket y tabla de "preguntas que se
   quitaron" con su fuente) y `.xlsx` **para enviar**, sin hojas internas (`references/exportar-excel.md`).
6. Si había una versión anterior, archivarla con sufijo `_v<N>-AAAA-MM-DD`. Mantener la numeración `P-##`
   estable entre versiones (no renumerar: otros documentos la citan).
7. Marcar las dudas incluidas como "En cuestionario <archivo>".

Cuando lleguen las respuestas, ingerirlas con **ingerir-fuente** (modo respuestas).

## Reglas

- Cada pregunta al cliente cuesta su atención: menos y mejores. Lo que se puede responder con los
  artefactos no se pregunta.
- Separar lo que decide el negocio (va al cuestionario) de lo que decide el equipo (va a `DECISIONES.md`
  como decisión interna, sin preguntar).
- No inventar datos reales en ejemplos: usar clientes y montos ficticios.
- Fechas en `DD/MM/AAAA`.
