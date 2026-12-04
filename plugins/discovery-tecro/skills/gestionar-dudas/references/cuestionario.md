# Cuestionario para usuarios del cliente

## 1 · Triage (antes de redactar)

Tabla que se presenta al usuario para aprobar:

| P / D | Pregunta original | Veredicto | Justificación | Fuente |
|---|---|---|---|---|
| D-014 | ¿Se informan los clientes sin monto? | Convertir en validación | Ya decidimos no informarlos (SUP-03) | DECISIONES SUP-03 |
| D-020 | ¿Quiénes reciben el mail? | Eliminar | Sale de la tabla de contactos activos | DEC-018 |
| D-022 | ¿Cargar históricos previos? | Eliminar | Tarea del equipo antes de producción | — |
| D-031 | ¿Cómo se trata X en el caso Y? | Mantener | Sin definición ni artefacto que lo resuelva | — |

Motivos válidos de **eliminación**: obvia · ya resuelta (citar) · decisión interna del equipo · tarea
nuestra o de pre-producción · fuera de alcance o fuera de la línea base · se responde con los
artefactos. Las preguntas que se eliminan quedan en la tabla interna "Preguntas que se quitaron", con
su fuente.

## 2 · Reglas de redacción

- **Para quién**: usuarios de negocio. Sin nombres de tablas, clases ni jerga técnica en la pregunta.
- **Formato**: una afirmación de cómo funciona + "¿Correcto?" o "¿Está bien que…?". Respuesta **Sí / No**
  y, si es No, comentario.
- **Una cosa por pregunta.** Si hay dos, partir o fusionar con cuidado.
- **Ejemplo numérico ficticio** cuando hay montos o condiciones: *"Ejemplo: calificado $1.000.000,
  cargado $600.000 → se informa la diferencia de $400.000."*
- **Por qué preguntamos**, en una línea, cuando no es obvio (*"En la planilla actual no pasa con ningún
  cliente; lo preguntamos porque la base sí lo permite."*).
- **Origen del dato** (opcional, para cotejar, no para responder):
  `📗 Planilla: Hoja!Col «rótulo»` · `🗄️ Base: TABLA.CAMPO`.
- Agrupar por tema del proceso (qué entra, cómo se calcula, qué se excluye, qué se envía, qué pasa si
  falla), no por origen técnico.
- Numeración `P-##` estable entre versiones.

## 3 · Plantilla del `.md`

Archivo: `01-discovery/cuestionarios/<COD>_Preguntas_<grupo>_<tema>.md`

````markdown
# <Tema> · Preguntas para validar

> Para: **<personas>** · <Mes AAAA>
>
> <2-3 líneas: qué estamos haciendo y por qué necesitamos su confirmación.>
>
> **Cómo responder**: casi todas se contestan con **Sí** o **No**. Si es **No**, agreguen en
> "Comentario" cómo debería ser. Los ejemplos usan clientes y montos inventados.

---

## 1 · <Tema>

**P4.** <Afirmación de cómo funciona>. ¿Correcto?
*Ejemplo: <…>*

> *Origen del dato*
> 📗 **Planilla:** `<Hoja>!<Col> «<rótulo>»`
> 🗄️ **Base:** `<TABLA>.<CAMPO>`

Respuesta: ☐ Sí · ☐ No — Comentario:

---

<!-- INTERNO: no se envía. Se elimina al exportar. -->
## Equipo (no enviar)

### Mapeo
| P | Duda / supuesto | Ticket / sección afectada | Si responden "No" |
|---|---|---|---|

### Preguntas que se quitaron
| Original | Motivo | Fuente |
|---|---|---|
````

El bloque marcado como INTERNO **nunca** va al archivo para enviar.
