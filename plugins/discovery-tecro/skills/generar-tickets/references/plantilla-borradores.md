# Plantilla · archivo de borradores (`04-backlog/BORRADORES_Tickets_MVP<n>.md`)

````markdown
# Borradores · Backlog MVP<n> (épica <COD>-<n> · <nombre>)

> **Estado: BORRADOR — nada escrito en Jira.** Versión <N> · <DD/MM/AAAA>. Versiones anteriores en
> `archive/`. Base técnica: <repo BE rama · commit> · <repo FE rama · commit>. Último id real en Jira:
> **<COD>-###** (a confirmar en el re-baseline).
>
> **Fuente**: `02-alcance/<COD>_Funcional_MVP<n>.md` v<N>.
>
> **Formato**: el contexto general vive en la **épica**; los "por qué" técnicos en `docs/DECISIONS.md` §N
> (lo escribe C-00). Cada ticket: contexto breve · Alcance · Reglas de Negocio · Criterios de Aceptación
> (Dado / Cuando / Entonces) · Validaciones · Consideraciones Especiales.
>
> **Cómo revisar**: `Summary` / `Tipo` / `Parent` / `Links` son metadata; el bloque **Descripción** se
> carga literal. El `C-##` es trazabilidad de este archivo: no aparece en ningún texto de ticket. Entre
> tickets no creados la referencia es por nombre; al crearlos se reemplaza por la clave real.

---

## Índice

| Id | Summary | Tipo | Depende de | Jira |
|---|---|---|---|---|
| — | Descripción de la épica | Epic | — | |
| C-00 | Registrar las decisiones de diseño del MVP<n> en la documentación del repo | Task | — | |
| C-01 | <…> | Task | C-00 | |

**Orden sugerido**: <C-00 → en paralelo C-01, C-02 → …>. Los tickets que tocan MVPs anteriores van
primero y chicos.

**Supuestos que atraviesan tickets**: <SUP → tickets>.

**Bloqueados por definiciones**: <C-## ⏳ D-### / P-##>.

---

<épica>

---

<tickets>
````
