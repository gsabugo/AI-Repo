# Formato de estimaciones TECRO-BLP

Aplicar al redactar estimaciones y propuestas del equipo TECRO-BLP. Las referencias definen presentación y voz; no autorizan a copiar alcance, porcentajes, horas, responsables ni exclusiones de otro proyecto.

## Referencias observadas el 03/12/2026
- [Sepadig](https://docs.google.com/document/d/1VfnHegVrpYGAm2J19gba_zEeNP-iVQu1W-m_zmir1Gg/edit): estructura principal, ficha del proyecto, roadmap, dedicaciones y tabla de horas.
- [Mailing](https://docs.google.com/document/d/1jc34s5ZERiII-OaQzzQHAKMj8s8mhBu-1JHTw_-JCEA/edit): misma identidad visual y exposición de supuestos/variantes.
- [PPEE](https://docs.google.com/document/d/1-FyTXdjz0eVeHaNjldThkNN_vJ5P35rI/edit): alcance por componentes, cuatro lentes funcionales y anexo técnico.
Las copias verificadas y sus huellas pertenecen al proyecto que las consulta. No incluir los documentos completos ni datos de otros proyectos en el plugin.

## Estructura y voz
Encabezado «DOCUMENTO DE ESTIMACIÓN / PROPUESTA TÉCNICA», título específico, subtítulo «Estimación de esfuerzo, alcance y planificación.» y ficha Cliente / Proyecto / Preparado por / Fecha de emisión / Versión.
Conservar las ocho secciones comunes:
01_ Contexto; 02_ Objetivos; 03_ Alcance; 04_ Fuera de alcance; 05_ Roadmap; 06_ Limitaciones y supuestos; 07_ Entregables; 08_ Planificación – tiempos y dedicaciones.
Usar 09_ Bocetos y 10_ Glosario sólo si aportan contenido real. PPEE demuestra que pueden seguir anexos sin forzar esas dos secciones. No fabricar bocetos para llenar una plantilla.

El contexto explica funcionamiento actual, problema y cambio propuesto. Los objetivos expresan resultados; el alcance describe comportamientos verificables. Usar la terminología del banco y prosa directa: «Dentro de este alcance se contempla», «Se propone», «Pendiente de definición» y «OBS», cuando correspondan. No convertir el documento en una narración del trabajo del agente.

Para un componente con suficiente complejidad, seguir el patrón PPEE:
- Descripción y propósito.
- Entradas y salidas.
- Interfaz de usuario y parametrización.
- Orquestación, ejecución y reprocesamiento.
Puede abreviarse para una evolución pequeña; no repetir cuatro bloques vacíos. Mantener tablas, endpoints, fuentes, estados y contratos detallados en el anexo técnico o en un documento enlazado. En una propuesta al cliente, evitar IDs de tickets y referencias internas que no ayuden a decidir.

## Sistema visual observado
- Página A4 vertical. Márgenes: superior 20 mm, inferior 25 mm, laterales 22,5 mm. En las tres referencias: 11906 x 16838 twips; márgenes 1134 / 1418 / 1276 / 1276 twips.
- Familia Space Grotesk. Título 22 pt, encabezado de sección 19 pt oscuro, número de sección 11 pt naranja. Cuerpo observado en Mailing: Space Grotesk 10,5 pt, con interlineado aproximado de 1,3; notas/captions 9 pt y pie 8 pt. Algunas tablas conservan Inter 8,5–10,5 pt por herencia de estilos; el renderizador usa Space Grotesk 9,5 pt en tablas para lectura consistente. Respetar énfasis selectivos.
- Colores principales: texto #2A2A2A, numeración #F08305, secundario #6E6E6E.
- Marca de primera página derivada de las referencias, sin copiar capturas ni diagramas de otro proyecto.
- Secciones con línea inferior fina y viñetas pequeñas naranjas. Pie con regla horizontal, texto secundario y página discreta.
- En planificación: tarjetas de roles, cabecera oscura en # / TAREA / HORAS, subtotales gris claro y cierre resaltado; conservar los roles reales del proyecto.
- Tablas sobrias, rejilla ligera y columnas ajustadas al contenido. Horas alineadas a la derecha. Repetir encabezado cuando una tabla continúa.
- Pie «tecro.dev · Documento confidencial». Numeración de página discreta como ayuda de navegación.
El recurso de marca está en ../assets/tecro-banner.png; la fuente oficial variable y su licencia OFL están en ../assets/. El renderizador PDF ../scripts/render_propuesta.py permite reproducir estas convenciones desde Markdown y una ficha JSON. Requiere reportlab y fonttools; no hace llamadas de red ni publica documentos. Para Word/Google Docs, aplicar el mismo sistema con estilos nativos y verificar el resultado renderizado; no dar por validado un DOCX a partir de un PDF generado por otro motor.

## Horas, equipo y calendario
La sección 08 conserva la tabla «# / TAREA / HORAS» y agrupa gestión/análisis, desarrollo por sprints y testing/releases/documentación. Usar subtotales y detalle sin sumarlos dos veces.

Informar por separado: tareas pendientes por rol, reserva, trabajo consumido y calendario. Si no hay registro de discovery consumido, indicar «Por relevar», nunca cero ni una cifra copiada de las referencias. No calcular un total histórico cerrado sin ese dato.

No agregar un manager o dos desarrolladores por imitar las tarjetas de una referencia. Un desarrollador que cubre BE y FE sigue siendo una persona. Los porcentajes o capacidades no confirmados son hipótesis explícitas.
Los SP Fibonacci describen tamaño relativo. Convertir a horas sólo con un factor acordado y documentado; si no existe, estimar horas por tareas y mostrar los puntos por separado. No inventar velocidad.
La asistencia de IA puede estar incluida en las tareas, con comprensión, prueba y revisión humana. No aplicar un descuento universal por IA.
La reserva cubre variaciones dentro del escenario elegido; reglas o integraciones nuevas requieren revisar las tareas. Un escenario parcial o condicionado no se presenta como alcance completo aprobado. No copiar exclusiones de despliegue si la estimación del proyecto ya incluye acompañamiento a releases.

## Control de entrega
Comprobar con código las sumas por rol y por categoría, evitar doble conteo de pruebas y gestión, y conciliar con la base anterior. Si sólo cambia el formato, preservar las horas y explicar la reclasificación.
Mostrar las condiciones del roadmap; evitar una fecha ficticia de inicio. Si el equipo está definido, ofrecer escenarios de capacidad o de decisiones materiales; no exigir cambiar el staffing para completar el documento.
Renderizar e inspeccionar todas las páginas finales. Conservar fuentes y ediciones anteriores. La autorización para redactar no equivale a publicar en Drive, cambiar permisos o cargar tickets.

