# Plantilla · ticket

````markdown
## C-##

- **Summary**: `<frase nominal clara, en español; qué queda hecho>`
- **Tipo**: Task · **Parent**: <COD>-<épica>
- **Links**: `is blocked by` <C-## …> · `blocks` <por nombre> (descriptivo; en Jira sólo van los del índice)

### Descripción

**Contexto**

<2-4 líneas: por qué existe este ticket y dónde encaja. Remitir a la épica para el contexto general y a
`docs/DECISIONS.md` §N.x para los "por qué" técnicos.>

**Alcance**

* <qué hay que construir o cambiar, concreto: componentes, tablas, endpoints, pantallas>
* <cómo, sólo al nivel necesario para no dejar decisiones abiertas>

**Reglas de Negocio**

* <reglas propias de este ticket; si es un supuesto, decir "**supuesto provisorio**" y la pregunta>

**Criterios de Aceptación**

1. **Dado** <estado inicial>, **cuando** <acción o evento>, **entonces** <resultado observable>.
2. **Dado** <borde o falla>, **cuando** <…>, **entonces** <…>.

**Validaciones**

* <tests del patrón del equipo que cubren los criterios (unitarios, slice, integración con dataset)>
* <OpenAPI regenerado si cambia un endpoint · DDL en el repo de schemas si cambia una tabla>

**Consideraciones Especiales**

* <si el supuesto X cambia, qué se toca y qué no>
* <alternativa si una dependencia técnica no está disponible>
* <riesgo de tocar código compartido con otros procesos>

---
````

## Ejemplo (SEPADIG · MVP3, adaptado)

````markdown
## C-04b

- **Summary**: `Universo del Control de Carga`
- **Tipo**: Task · **Parent**: SPD-3
- **Links**: `is blocked by` C-02a, C-04a · `blocks` la clasificación del Control de Carga

### Descripción

**Contexto**

El universo del MVP3 son las filas del snapshot de los tres productos del control, con botón verde
(`DECISIONS.md` §39.2). Se arma con la fábrica de readers, un recorte por producto. Contexto general en la
épica.

**Alcance**

* Reader del MVP3: un recorte por producto (`1-2-1`, `1-2-7`, `1-2-11`) encadenados con
  `CompositeItemReader`. Botón verde y estado del producto de `SepadigUniversoProperties`.

**Reglas de Negocio**

* Estado del producto = 2 en los tres productos (**supuesto provisorio**, AC-6).
* Un producto sin filas se avisa en el log nombrándolo.

**Criterios de Aceptación**

1. **Dado** un snapshot con filas de los cinco productos, **cuando** se lee el universo del MVP3,
   **entonces** sólo vienen las de 1-2-1, 1-2-7 y 1-2-11 con botón verde 1 y estado 2.
2. **Dado** un producto sin filas en el snapshot, **cuando** se lee el universo, **entonces** los otros
   dos se leen igual y el log avisa del vacío nombrando el producto.

**Validaciones**

* Test de integración (H2 `MODE=DB2`) con dataset propio que cubre los criterios.

**Consideraciones Especiales**

* Si AC-6 dice que Adelanto de Valores no filtra por estado, el ajuste es una variante del SQL usada sólo
  por este reader; no toca Bajas ni Altas.
````

## Checklist de autorrevisión

- [ ] El summary dice qué queda hecho, sin `C-##` ni jerga interna.
- [ ] Contexto ≤ 4 líneas; lo general está en la épica.
- [ ] Ninguna regla de negocio sin fuente en el funcional o en `DECISIONES.md`.
- [ ] Criterios verificables sin leer código; cubren borde y falla, no sólo el caso feliz.
- [ ] Cada supuesto provisorio nombrado, con su pregunta y su "si cambia".
- [ ] Referencias a tickets no creados, por nombre.
- [ ] Nada que dependa de un documento del workspace para entenderse.
- [ ] Términos del glosario; ningún derogado.
- [ ] Tamaño: entregable en un sprint por una persona; si no, partir.
