# Plantilla · documento funcional por MVP (`02-alcance/<COD>_Funcional_MVP<n>.md`)

````markdown
# <PROYECTO> · Alcance funcional · MVP<n> — <nombre>

> Versión <N> · <DD/MM/AAAA> · Estado: Borrador / Cerrado. Épica: <COD>-<n> (cuando exista).
> Fuentes principales: <alcance vX, wiki, inputs>.

## 0 · Qué cambió respecto de la versión anterior

## 1 · Decisiones de alcance
### 1.1 · <Ronda> (<persona> · DD/MM/AAAA)
| ID | Decisión | Motivo | Fuente |
|---|---|---|---|

### 1.x · Supuestos provisorios (se avanza sin la definición)
Criterio: a falta de definición se avanza según lo que creemos; cada supuesto está diseñado para que, si
la respuesta es otra, el cambio quede acotado a un ticket.

| SUP | Supuesto | Se confirma con | Si cambia, se toca |
|---|---|---|---|

## 2 · Contexto y objetivo
<Qué problema resuelve este MVP, para quién, qué pasa si no existe.>
> *"<cita del usuario>"* — <reunión DD/MM/AAAA>

**Qué es y qué no es**
- <…>

## 3 · Estado de partida
<Sistemas, repos (rama · commit · fecha), tablas y componentes existentes que se reusan o modifican.>

## 4 · El proceso hoy
<!-- Elegir según el tipo de proyecto -->
**Proceso manual**: pasos actuales, quién, frecuencia; de dónde sale cada dato (planilla!columna ←
query.campo); fórmulas que deciden; excepciones.
**Sistema nuevo**: casos de uso (actor, disparador, flujo principal, alternativos, resultado).
**Evolutivo**: comportamiento actual, qué cambia, qué no se puede romper.
**Integración**: secuencia entre sistemas, contrato de cada interfaz (ver `06-especificacion/contratos/`).

## 5 · Alcance funcional · Backend
### 5.1 · Reglas de negocio
| Regla | Descripción | Parámetros / umbrales | Fuente |
|---|---|---|---|
### 5.2 · Modelo de datos
<Tablas nuevas o modificadas: propósito, grano, columnas no obvias, claves. Naming del proyecto.>
### 5.3 · Fuentes de datos
| Fuente | Qué aporta | Unidad | Período / vigencia | Cobertura esperada | Si viene vacía |
|---|---|---|---|---|---|
### 5.4 · Flujo de la ejecución
| Paso | Qué hace | Qué graba |
|---|---|---|
### 5.5 · Estados
```
EN_CURSO ─► … ─► <terminal>
```
<Transiciones, quién las dispara, reintentos, qué pasa ante cada falla.>
### 5.6 · Endpoints / interfaces
| Método y ruta / interfaz | Para qué | Respuestas relevantes (200, 409…) |
|---|---|---|
### 5.7 · Salidas
<Archivos (layout), mails (destinatarios, cuándo, asunto/texto), notificaciones.>

## 6 · Alcance funcional · Frontend
| Pantalla | Qué muestra | Qué permite | Vacío / error | Permisos |
|---|---|---|---|---|

## 7 · Tickets candidatos
| C | Título | BE/FE | Depende de | Supuesto | Notas |
|---|---|---|---|---|---|
| C-00 | Registrar las decisiones de diseño del MVP<n> en la documentación del repo | BE | — | — | Primer ticket |

## 8 · Definiciones abiertas
| D | Qué falta | Responsable | Bloquea |
|---|---|---|---|

## 9 · Formato de los tickets
Ver la skill generar-tickets (contexto breve · Alcance · Reglas de Negocio · Criterios de Aceptación ·
Validaciones · Consideraciones Especiales). Gate: nada se carga en Jira sin el "aprobado" del PM/TL.

## 10 · Fuera de alcance del MVP
- <ítem> — <motivo>

## 11 · Trazabilidad
| Tema | Fuente |
|---|---|
````
