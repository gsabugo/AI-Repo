# Preguntas de arranque, pedido de inputs y agenda del kickoff

## A · Preguntas al PM/TL (antes de crear nada)

**Identidad**
- Nombre del proyecto, código corto (`<COD>`), cliente y área usuaria.
- ¿Hay un nombre "de negocio" distinto del técnico? (registrar ambos en el glosario).

**Tipo** (puede ser más de uno): automatizar proceso manual · sistema nuevo · evolutivo · integración.

**Personas** (para cada una: nombre, alias conocidos, rol, lado, qué decide o qué sabe)
- Usuario/s operativo/s (quien sufre el problema hoy).
- Sponsor (quien aprueba alcance y fechas).
- Referente técnico del cliente (datos, ambientes, accesos).
- PM o coordinador del cliente.
- Equipo propio (PM/TL, devs BE/FE) y otros equipos involucrados (del banco o terceros).

**Inputs y línea base**
- ¿Qué tenemos ya? (archivos, minutas, mails, transcripciones, repos).
- ¿Cuál de esos define el alcance? Si hay dos versiones de un mismo artefacto, ¿cuál es la base y cuál
  sólo referencia?

**Herramientas y contexto técnico** (confirmar contra `contexto-tecro-blp.md`)
- Proyecto de Jira y prefijo · espacio de Confluence · repos BE/FE (ruta local y rama principal).
- Stack y portal: ¿aplica el habitual? ¿hay base propia? ¿procesos batch? ¿mails? ¿archivos de salida?
- Autorización: ¿allowlist de roles del banco? ¿quién confirma los roles?

**Restricciones**
- Fechas comprometidas o hitos externos · equipo y dedicación disponibles · datos sensibles.

## B · Pedido de inputs al cliente, por tipo de proyecto

Pedir **antes** de la primera reunión. Explicar para qué sirve cada cosa.

### Automatizar un proceso manual
- La planilla operativa **real** con fórmulas (no valores pegados) y una corrida reciente.
- Las consultas/transferencias SQL que alimentan la planilla.
- Manual o instructivo del proceso, si existe (se valida contra lo anterior).
- Qué sale del proceso: archivos para importadores, mails, listados, y un ejemplo de cada uno.
- Frecuencia, quién lo ejecuta, cuánto tarda, volumen típico.

### Sistema nuevo
- Documento de necesidad o requerimientos (aunque sea informal) y quién lo escribió.
- Usuarios y perfiles que lo van a usar.
- Sistemas o pantallas de referencia ("algo parecido a…").
- Reglas de negocio conocidas, normativa aplicable.
- Restricciones no funcionales: volumen, horarios, disponibilidad, auditoría.

### Evolutivo sobre sistema existente
- Acceso a los repos (y rama vigente) y a la documentación existente.
- Qué está en producción hoy y desde cuándo.
- Qué cambia y **qué no se puede romper** (procesos o integraciones que dependen).
- Incidentes o deuda conocida relacionada.

### Integración entre sistemas
- Contrato de cada interfaz: OpenAPI, layout de archivo, ejemplos reales de mensajes/archivos.
- Dueño de cada sistema y contacto técnico.
- Volumen, frecuencia, ventana horaria.
- Autenticación, ambientes de prueba disponibles y cómo se accede.
- Qué pasa hoy ante errores: reintentos, duplicados, conciliación, monitoreo.

## C · Agenda de la primera reunión

**Si hay proceso actual (manual o sistema existente)**: *demo del proceso real*, 1 h, grabada.
1. Contexto en 5 min: para qué existe el proceso y qué pasa si no se hace.
2. El usuario operativo lo ejecuta en vivo con datos reales, paso a paso.
3. Preguntas durante la demo: ¿de dónde sale este dato? ¿esto es siempre así? ¿cuál es el caso raro?
   ¿qué hacés después con esto? ¿quién más interviene?
4. Cierre: quién responde qué, próximos inputs, próxima reunión.

**Si es un sistema nuevo**: *presentación de necesidades*, 1 h, grabada.
1. Objetivo y métrica de éxito (¿cómo sabremos que funcionó?).
2. Usuarios, perfiles y un día típico de cada uno.
3. Casos principales y excepciones.
4. Integraciones y datos que se necesitan.
5. Cierre igual que arriba.

**Siempre**
- Pedir permiso para grabar.
- No prometer soluciones en la reunión: "lo verifico y te confirmo por escrito".
- Anotar dudas en vivo con responsable.
- Al terminar, ingerir la transcripción con **ingerir-fuente** el mismo día.

## D · Preguntas transversales que suelen faltar

- ¿Cómo se mide el éxito? (horas ahorradas, errores evitados, tiempo de reacción).
- ¿Quién dispara el proceso y con qué frecuencia? ¿Hay calendario del banco?
- ¿Qué pasa si el proceso falla o no hay datos? ¿A quién se avisa?
- ¿Hay revisión humana antes de que algo impacte? ¿Quién la hace?
- ¿Qué se audita y por cuánto tiempo?
- ¿Qué ambientes hay y con qué datos (¿QA está actualizado respecto de producción?)?
- ¿Hay históricos previos que haya que migrar o el sistema arranca limpio?
