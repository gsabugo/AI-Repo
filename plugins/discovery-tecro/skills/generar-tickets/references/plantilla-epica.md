# Plantilla · épica

````markdown
## Épica <COD>-<n> · descripción propuesta

- **Summary**: `<NOMBRE DEL MVP> - MVP<n>`
- **Acción**: crear / renombrar y reemplazar la descripción

### Descripción

**Objetivo**

<Qué se automatiza o construye y para qué, en 2-4 líneas de negocio.>

> *"<cita del usuario que explica el problema>"* — <reunión DD/MM/AAAA>

**Qué es y qué no es**

* <rasgo que lo distingue de procesos parecidos>
* Lo lanza <quién> con <endpoint / evento>, <frecuencia>.
* <lista cerrada de tipos/controles/casos si aplica>

**Cómo funciona**

| Paso | Qué hace | Qué graba |
|---|---|---|

**Estados**

```
<diagrama de estados en texto>
```
<qué significa cada estado terminal y cómo se sale de una falla>

**Vocabulario**

| Término | Significa |
|---|---|

**Decisiones de diseño**

Viven en `docs/DECISIONS.md` §N del repo (las escribe el primer ticket de la épica). Resumen: <una
línea por decisión>.

**Supuestos provisorios** (se avanza sin la definición; cada uno se cambia dentro de un solo ticket)

| Supuesto | Pregunta | Si cambia, se toca |
|---|---|---|

**Fuera de alcance**: <lista corta>.

**Dependencias externas**: <accesos, SMTP, datos que carga el cliente, definiciones de usuarios>.

**Tickets**: *(índice con claves y dependencias; se completa al crearlos)*
````

La épica no lleva IDs internos (`D-`, `DEC-`, `SUP-`): los supuestos se nombran por su pregunta (la
numeración `P-##` del cuestionario es aceptable porque el cliente la conoce).
