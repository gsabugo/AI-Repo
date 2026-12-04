# Exportar el cuestionario a Excel para enviar

Generar `01-discovery/cuestionarios/<COD>_Preguntas_<grupo>_<tema>_para_enviar.xlsx` **sólo con lo que
ve el cliente**. El mapeo interno queda en el `.md`; no hay hoja "Equipo (no enviar)" que alguien tenga
que acordarse de borrar.

## Hoja `Preguntas`

| Columna | Ancho | Contenido |
|---|---|---|
| N° | 6 | `P4` |
| Tema | 22 | Sección del cuestionario |
| Pregunta | 70 | Afirmación + pregunta (wrap) |
| Ejemplo | 45 | Ejemplo ficticio (wrap) |
| Origen del dato | 40 | 📗 / 🗄️ (wrap) — omitir la columna si no se usa |
| Respuesta | 12 | Lista desplegable `Sí,No` |
| Comentario | 45 | Vacío, para que completen |

Formato: encabezado con fondo, negrita y filtro; primera fila congelada; bordes finos; texto con ajuste
de línea y alineación superior; alto de fila según largo del texto
(`líneas ≈ max(len(celda) / ancho)` → `alto = max(25.5, 12.75 × líneas + 4)`). Arriba, en una hoja
`Instrucciones`, el párrafo de introducción y "Cómo responder".

## Esqueleto (openpyxl)

```python
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

wb = Workbook()
ins = wb.active; ins.title = "Instrucciones"
ins["A1"] = intro; ins["A1"].alignment = Alignment(wrap_text=True, vertical="top")
ins.column_dimensions["A"].width = 110

ws = wb.create_sheet("Preguntas")
cols = [("N°",6),("Tema",22),("Pregunta",70),("Ejemplo",45),("Origen del dato",40),("Respuesta",12),("Comentario",45)]
thin = Side(style="thin", color="BFBFBF")
for i,(h,w) in enumerate(cols, start=1):
    c = ws.cell(row=1, column=i, value=h)
    c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="DDEBF7")
    ws.column_dimensions[c.column_letter].width = w
for r, p in enumerate(preguntas, start=2):
    vals = [p["n"], p["tema"], p["pregunta"], p.get("ejemplo",""), p.get("origen",""), "", ""]
    lines = 1
    for i, v in enumerate(vals, start=1):
        c = ws.cell(row=r, column=i, value=v)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
        lines = max(lines, -(-len(str(v)) // max(1, cols[i-1][1])))
    ws.row_dimensions[r].height = max(25.5, 12.75 * lines + 4)
dv = DataValidation(type="list", formula1='"Sí,No"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f"F2:F{len(preguntas)+1}")
ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
wb.save(destino)
```

Si se edita un `.xlsx` existente para conservar su formato, copiar estilos de una fila modelo con
`copy.copy(cell._style)` en lugar de crear celdas desde cero.

Verificar al terminar: abrir el archivo, contar preguntas contra el `.md` y confirmar que no hay texto
interno (IDs `D-###`, `SUP-##`, nombres de tickets).
