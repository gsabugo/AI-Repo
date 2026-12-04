# Checklist de consistencia

Marcas: **[P]** antes de enviar la propuesta · **[T]** antes de generar tickets · **[C]** antes de enviar un
cuestionario. Sin marca: revisión general.

## Inputs y alcance
- [ ] La línea base está declarada en `INVENTARIO.md` y respaldada por una DEC. **[P]**
- [ ] Todo archivo de `input-cliente/` está en el inventario.
- [ ] Nada de lo que está fuera de la línea base aparece como alcance sin una decisión explícita. **[P][T]**
- [ ] El alcance interno y la propuesta coinciden en procesos, MVPs, fuera de alcance y supuestos. **[P]**
- [ ] La propuesta no tiene IDs internos ni nombres técnicos que el cliente no usa. **[P]**
- [ ] La tabla de horas suma bien y coincide con la estimación vigente. **[P]**

## Dudas, decisiones y supuestos
- [ ] Toda duda abierta tiene responsable persona y "bloquea".
- [ ] Dudas abiertas ≥ 2 semanas sin movimiento → proponer escalar; ≥ 3 → riesgo o supuesto.
- [ ] Responsables que ya no están en el proyecto (personas en la wiki).
- [ ] Toda duda cerrada tiene fuente.
- [ ] Toda decisión tiene fecha, quién y fuente; las reemplazadas apuntan a su reemplazo.
- [ ] Todo supuesto tiene pregunta asociada y "si cambia, se toca"; supuestos con fecha de "firme"
      vencida. **[T]**
- [ ] Dudas que parecen respondidas en resúmenes de reunión pero siguen abiertas.
- [ ] Preguntas del cuestionario que ya están respondidas o son decisiones internas. **[C]**

## Wiki
- [ ] Toda decisión vigente se refleja en las páginas que afecta.
- [ ] Páginas con 🟡 cuyo supuesto ya se confirmó o descartó.
- [ ] Afirmaciones no obvias sin fuente.
- [ ] Términos derogados usados como vigentes en documentos vivos (buscar cada alias del glosario).
- [ ] Links `[[…]]` rotos, nombres de archivo repetidos, páginas que no están en `index.md`.
- [ ] Personas con alias sin unificar.

## Funcional y borradores **[T]**
- [ ] Toda regla del funcional tiene fuente del cliente (no un comentario de nuestro código).
- [ ] Todo ticket candidato del funcional está en los borradores y viceversa.
- [ ] Ningún ticket con `C-##` en el texto, ni referencia a documentos del workspace.
- [ ] Criterios de aceptación verificables sin leer código.
- [ ] Dependencias del índice sin ciclos; tickets que tocan MVPs anteriores al principio.
- [ ] Anclajes al repo citados con rama; si la copia local es vieja, avisar.
- [ ] Después de la carga: columna "Jira" completa; diferencias entre borradores y Jira (verificación vía
      prompt a Claude Code).

## Formato del archivo de lint

````markdown
---
tipo: lint
actualizado: AAAA-MM-DD
alcance: general | antes de propuesta | antes de tickets MVP<n> | antes de cuestionario
---
# Lint · DD/MM/AAAA

## Resumen
🔴 <n> · 🟡 <n> · ⚪ <n> · corregidos automáticamente: <n>

## Hallazgos
| # | Sev | Qué | Dónde | Evidencia | Acción propuesta |
|---|---|---|---|---|---|

## Corregido en esta pasada
- <qué> (mecánico)

## No verificado
- <qué y por qué (sin acceso, copia vieja del repo, Jira)>
````
