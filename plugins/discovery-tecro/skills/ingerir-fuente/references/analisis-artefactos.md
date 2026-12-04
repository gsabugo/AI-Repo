# Análisis de artefactos del cliente

El objetivo es validar lo que el cliente dijo contra lo que sus artefactos hacen de verdad. Las fórmulas,
queries y contratos ganan; cada diferencia es una duda.

## Planillas (Excel / Sheets)

1. **Inventario de hojas**: para cada hoja, qué es, de dónde vienen sus datos (pegado de una query,
   fórmula, carga manual) y si alimenta el resultado final. Hojas conceptuales o muertas se marcan.
2. **Fórmulas, no valores**: leer las fórmulas de las columnas que deciden algo (filtros, flags,
   importes). Normalizar las referencias de fila para comparar columnas enteras.
3. **Trazabilidad columna → campo**: tabla por columna relevante: hoja!columna «rótulo» · origen
   (query + campo crudo, o fórmula sobre otras columnas) · equivalencia derivada → cruda. Identificar los
   **pocos números crudos** de los que deriva todo lo demás.
4. **Columnas muertas**: columnas que no alimentan ningún resultado. No generan tareas.
5. **Grano**: qué representa una fila (cliente, cliente × producto, operación). Verificar unicidad con los
   datos (H13).
6. **Nombres**: rótulos visibles vs. nombres técnicos (H3).
7. **Comparación de versiones**: si hay dos versiones, comparar fórmula por fórmula. Reportar cuántas son
   idénticas y cuáles difieren. Lo que difiere y no está en la línea base va a anexo (H9).

Salida: `01-discovery/analisis/<COD>_Analisis_<artefacto>.md` + `<COD>_Trazabilidad_Columnas.md`.

## Consultas SQL

1. Catálogo: un renglón por consulta, qué devuelve, qué tablas lee, qué filtros aplica.
2. **Literales que envejecen**: fechas o períodos fijos (`= 202602`, `> '2024-10-01'`). Cada uno es una
   duda: ¿fijo o "el último disponible"? (H12)
3. **Unidades**: importes en pesos, en miles, porcentajes 0-1 o 0-100. Verificar con datos (H12).
4. **Filtros implícitos** (`ESTADO = 0`, rangos de producto) que excluyen casos que el negocio quizás
   espera ver.
5. Tablas del cliente: propósito funcional de cada una, según el referente técnico.

Para validar con datos, proponer consultas de **sólo lectura** que el usuario corre (DB2: `WITH UR`). No
sacar conclusiones con datos de QA sin verificar su vigencia contra producción (H16).

## Contratos de integración

Por interfaz: sentido, formato (OpenAPI, layout de archivo), campos obligatorios, ejemplos reales,
frecuencia, volumen, autenticación, errores y códigos, reintentos, idempotencia (¿qué pasa si llega dos
veces?), conciliación, dueño de cada lado, ambiente de prueba. Lo que no esté definido es una duda con
el dueño del sistema como responsable.

## Repos (evolutivos)

Estado de partida: rama, último commit y fecha; módulos que toca el cambio; contratos públicos que no se
pueden romper; documentación del repo (`docs/DECISIONS.md`, `CLAUDE.md`). Citar siempre la rama.

## Formato de un hallazgo

| # | Qué dijo el cliente / documento | Qué muestra el artefacto | Evidencia | Acción |
|---|---|---|---|---|
| 1 | "filtramos situación > 1" | Regla con 5 parámetros (doble acuerdo) | `input.xlsx` 'BN'!N7 | D-### / DEC-### |
