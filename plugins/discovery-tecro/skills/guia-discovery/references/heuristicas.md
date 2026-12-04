# Heurísticas: señales tempranas de problemas

Cada heurística tiene síntoma, un ejemplo real de SEPADIG y la acción. Usarlas para preparar reuniones,
revisar transcripciones y diagnosticar un discovery trabado.

## Terminología

### H1 · Homonimia
**Síntoma**: la misma palabra nombra dos cosas distintas.
**SEPADIG**: `BASES_NEGATIVAS` (una de las queries) vs. "base negativa" (el flag que agrega 9 controles).
Se implementó lo que no era hasta que se separaron en el glosario.
**Acción**: abrir la entrada en `wiki/glosario.md` con las dos acepciones, acordar una forma canónica
distinguible y reemplazar la forma confusa en los documentos vivos.

### H2 · El nombre de un proceso nombra sólo una parte
**SEPADIG**: "Control de Acuerdos" eran en realidad tres controles (acuerdos, cupos, límites). El nombre
correcto ("Control de Carga") apareció en el MVP3, después de que tablas y tickets ya usaban el viejo.
**Acción**: ante cada proceso, preguntar "¿esto incluye algo más que lo que dice el nombre?". Cuando
cambia un nombre, registrar el viejo como alias derogado en la wiki.

### H3 · Nombres de campos que no coinciden con lo que muestra el artefacto
**SEPADIG**: el campo `PCT_DISPONIBLE` de un documento era la columna «% DISPONIBLE» de una planilla.
**Acción**: buscar por partes del término y por su forma visible (símbolos, abreviaturas), no por el
nombre técnico exacto. Registrar la equivalencia en el análisis de trazabilidad.

## Personas y responsabilidades

### H4 · Alias de personas
**SEPADIG**: Yesica / Jessica / Jessy eran la misma persona. Las transcripciones automáticas deforman
nombres.
**Acción**: `wiki/personas/` con forma canónica + aliases + rol + lado (cliente/proveedor) + qué decide.
Ante un nombre nuevo, buscar primero si es alias de alguien conocido; si no hay certeza, preguntar.

### H5 · Ownership ambiguo
**Síntoma**: "lo hacemos acá", "eso lo vemos nosotros".
**SEPADIG**: se asumió durante semanas que la carga de Alta Zonal la desarrollaba TECRO; la desarrollaba
el banco. También se confundió "el portal" (desarrollado por TECRO) con "la web del banco".
**Acción**: cada vez que aparece quién hace algo, registrar equipo + persona en una decisión. Si el
sujeto es ambiguo, abrir duda con responsable.

### H6 · Responsables que se van
**SEPADIG**: una duda asignada a alguien que había dejado el proyecto quedó abierta semanas.
**Acción**: en la revisión semanal de dudas, si un responsable no responde en 2 semanas, preguntar al
PM del cliente si sigue activo.

## Decisiones y alcance

### H7 · Decisiones latentes
**Síntoma**: una respuesta de 30 segundos en una reunión que cambia una query, un filtro o un flujo.
**Acción**: al ingerir cada reunión, listar explícitamente "decisiones tomadas", aunque nadie las haya
llamado así. Si cambia algo del diseño, es una decisión y va a `DECISIONES.md`.

### H8 · Excepciones y procesos paralelos ocultos
**SEPADIG**: el flujo "todos los viernes" escondía un cuarto proceso (Alta Zonal) con reglas propias.
**Acción**: preguntar siempre "¿esto es siempre así?" y pedir el caso raro. Pedir ejemplos concretos con
datos reales.

### H9 · Material nuevo que no está en la línea base
**SEPADIG**: una corrida productiva más nueva del Excel traía una columna y una condición que el Excel
del discovery no tenía.
**Acción**: comparar fórmula por fórmula contra la línea base. Lo nuevo va a un anexo como antecedente,
fuera del alcance inicial, salvo decisión explícita.

### H10 · Documentación del cliente desactualizada
**Acción**: usar PPT/PDF/manuales como input parcial. Validar todo contra los artefactos vivos; lo no
validado queda como duda.

### H11 · Preguntas que no hay que hacerle al usuario
**SEPADIG**: de 34 preguntas para usuarias, 18 se eliminaron por obvias, ya resueltas, internas o tareas
del equipo (p. ej. carga de históricos previos, textos internos de mails).
**Acción**: antes de enviar un cuestionario, pasar cada pregunta por mantener / eliminar / convertir en
validación de una decisión ya tomada (ver gestionar-dudas).

## Datos

### H12 · Fallas silenciosas: "no hubo casos" se ve igual que "la fuente está rota"
**SEPADIG**: en QA, un control daba cero porque el período pedido no existía, otro porque el umbral
estaba 1000× alto (la fuente informaba en miles) y otra fuente tenía 6 % de cobertura. Las tres se veían
idénticas desde afuera: proceso completo, sin error, sin resultados.
**Acción**: en el análisis de artefactos y en el funcional, preguntar por cada fuente: unidad (¿miles?),
período o fecha (¿literal que envejece?), cobertura esperada, y qué hacer si viene vacía. Proponer una
guarda de cobertura transversal.

### H13 · Grano de los datos
**SEPADIG**: el universo se modeló "una fila por cliente" cuando la planilla trabajaba a nivel
cliente × producto; con ese grano el universo quedaba vacío sin error.
**Acción**: en el análisis de cada tabla/hoja, declarar el grano y verificar unicidad con datos reales.

### H14 · El comentario de nuestro código no es evidencia
**SEPADIG**: un diseño equivocado (contador en lugar de monto) se sostuvo porque un comentario del repo lo
justificaba; ese comentario había nacido de un ticket que escribimos nosotros.
**Acción**: para reglas de negocio, citar sólo fuentes del cliente. Si la única fuente es nuestra,
marcarlo como supuesto.

### H15 · Foto vieja del repo
**SEPADIG**: se reportó un desajuste de contrato FE/BE leyendo una copia local sin actualizar.
**Acción**: al citar código, decir rama y fecha del último commit leído. Si el resultado sorprende, pedir
al usuario un `git fetch` antes de concluir.

### H16 · Ambientes de prueba con datos viejos
**SEPADIG**: QA no tenía el período vigente y la comparación con producción cambiaba conclusiones.
**Acción**: antes de sacar conclusiones con datos de QA, verificar fechas máximas y volumen contra
producción con consultas de sólo lectura.

## Anti-patrones

| Anti-patrón | Por qué falla | Reemplazo |
|---|---|---|
| Estimar antes del modelo conceptual | La estimación se rehace 3-4 veces | Modelo estable → estimar |
| Glosario como afterthought | Cada documento usa términos distintos | Glosario y personas desde el día 1 |
| No declarar la línea base | Todo lo que aparece "entra", el alcance crece solo | Línea base en el inventario, anexo para lo nuevo |
| Reuniones sin grabación ni resumen | Las decisiones se pierden | Transcribir + ingerir cada reunión |
| "Lo aclaramos después" | Llega como bug en QA | Cada ambigüedad es una duda con responsable |
| Asignar dudas a "el cliente" | Nadie las responde | Persona concreta + qué bloquea |
| Bloquear el desarrollo por una duda | El equipo se para | Supuesto provisorio acotado a un ticket |
| Cuestionario técnico y largo | Las usuarias no responden o responden mal | Sí/no, ejemplos ficticios, origen del dato |
| Diseñar antes de leer las fórmulas | El artefacto tiene reglas que nadie dijo | Análisis de artefactos antes del diseño |
| Tipos/procesos abiertos | El universo se descontrola | Lista cerrada; extensibilidad por atributos o reglas |
| Tickets que dependen de documentos externos | El dev no los entiende sin contexto | Contexto general en la épica, decisiones en el repo, ticket autosuficiente |
| Cargar en Jira sin re-baseline | Los tickets citan código o secciones que cambiaron | Re-baseline de Claude Code contra la punta real antes de cargar |
| Corregir documentos históricos línea por línea | Se pierde el testimonio y se gasta tiempo | Tabla de términos derogados / aliases en la wiki |
