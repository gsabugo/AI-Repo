# Plantilla · propuesta para el cliente (`02-alcance/<COD>_Propuesta.md`)

Formato "Documento de estimación / propuesta técnica" de TECRO. Español claro, orientado a negocio.

````markdown
# DOCUMENTO DE ESTIMACIÓN / PROPUESTA TÉCNICA

<PROYECTO>

Estimación de esfuerzo, alcance y planificación.

| Cliente | <cliente> |
| :---- | :---- |
| **Proyecto** | <PROYECTO> |
| **Preparado por** | Tecro |
| **Fecha de emisión** | <DD/MM/AAAA> |
| **Versión** | v<N>.0 |

## 01_   Contexto
<Qué hace hoy el cliente, con qué herramientas, quién, con qué frecuencia y volumen; por qué el esquema
actual deja de ser viable. Nombrar los conceptos del dominio en negrita/itálica la primera vez.>

## 02_   Objetivos
<Qué se construye y para qué. Un párrafo por MVP: ***MVP1 — <nombre>***. <qué entrega>.>
<Atributos de la solución: configurable, escalable, auditable… sólo si son compromisos reales.>

## 03_   Alcance
### Procesos a automatizar / funcionalidades (<N>)
| Proceso | Disparo | Frecuencia | Observaciones |
| :---- | :---- | :---- | :---- |

### Reglas / controles incluidos
* <…>

### Pantallas a entregar
* **<Pantalla>**: <qué permite hacer>.

### Capacidades incluidas
* **<Capacidad>**: <descripción>.

## 04_   Fuera de alcance
Quedan explícitamente fuera del alcance de este proyecto:
* <ítem> <(motivo si ayuda: lo desarrolla el equipo del banco, se gestiona por script…)>

## 05_   Roadmap
<Diagrama o tabla de MVPs/sprints.> Las fechas que figuran en el roadmap son ilustrativas; dependerán del
inicio del proyecto y de los recursos asignados.

## 06_   Limitaciones y supuestos
* <Responsabilidad de despliegue/monitoreo según el alcance real; no excluir releases si ya se estimaron.>
* <Límites operativos y tratamiento de fallas acordados para este proyecto.>
* Se asume disponibilidad de los accesos y ambientes necesarios por parte del cliente.
* <supuestos del proyecto que el cliente debe conocer>
* <limitaciones de diseño conocidas, explicadas en negocio>

## 07_   Entregables
* Documentación de la solución: estructura de tablas, relaciones, restricciones y esquemas de BD.
* Código fuente de la solución.
* Diagrama DER (entidad–relación).
* <Dockerfile / artefactos de despliegue, si aplica>.
* Manuales de usuario en PDF (1 por MVP).
* <documentación operativa específica>

## 08_   Planificación – tiempos y dedicaciones
Se estima un tiempo total de **<N>hs**. La asignación de equipo propuesta es la siguiente:

| <Rol> <dedicación> <% de implementación>. | <Rol> … | <Rol> … |
| :---- | :---- | :---- |

| # | TAREA | HORAS |
| :---- | :---- | ----: |
|  | **Discovery / análisis inicial** Aproximado de horas ya consumidas. | **<h>** |
| **1** | **Gestión y análisis** | **<h>** |
| 1.1 | Gestión de proyecto. | <h> |
| 1.2 | Análisis y diseño. | <h> |
| **2** | **Desarrollo (<N> sprints)** | **<h> (<FE> FE, <BE> BE)** |
| 2.1 | Sprint 1 (2 semanas) <qué se hace>. | <BE> (BE) + <FE> (FE) |
| **3** | **Testing, deployment y documentación** | **<h>** |
| 3.1 | Testing y releases a test / prod. | <h> |
| 3.2 | Documentación. | <h> |
|  | **Total horas estimadas** | **<h>** |

**OBS**: El cálculo de tiempo representado en el roadmap es estimado y dependerá de las dedicaciones que
se ejecuten, ya que pueden surgir nuevos proyectos, prioridades y/o desarrollos en el medio que acoten
las dedicaciones.

## 09_   Maquetado UI - bocetos (opcional)
Los bocetos pueden modificarse durante el desarrollo; no necesariamente serán idénticos.
**Figura 1.** <caption>

## 10_   Glosario (opcional)
### Conceptos fundamentales
| Término | Significado |
| :---- | :---- |
### Distinciones críticas
<si hay homonimias que el cliente deba conocer>
````

## Checklist antes de entregar

- [ ] Sin IDs internos (`D-`, `DEC-`, `SUP-`, `RSG-`, `C-`) ni nombres de clases/tablas que el cliente no
      use.
- [ ] Todo lo de 04 tiene correlato en el alcance interno §5.
- [ ] Los supuestos de 06 coinciden con los vigentes en `DECISIONES.md`.
- [ ] La tabla de 08 suma bien (verificar con cálculo, no a ojo) y coincide con la estimación.
- [ ] Ninguna cifra de volumen sin fuente en el alcance interno.
- [ ] Glosario con todos los términos de dominio usados en el documento.
- [ ] Versión y fecha actualizadas; versión anterior archivada.

## Fidelidad y cifras
Leer ../../estimar-proyecto/references/formato-equipo-tecro.md relativo a este archivo. Distinguir pendiente, reserva y consumido. Si no hay registro histórico, no calcular un total histórico ficticio. Anexo técnico opcional con componentes y contratos, sin copiar datos de otros proyectos.
