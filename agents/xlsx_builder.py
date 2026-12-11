"""Genera los 3 sistemas Excel Pro de MargenChef con fórmulas reales, gráficos nativos, validación y semáforos."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HEADER_FILL = PatternFill(start_color="0F172A", end_color="0F172A", fill_type="solid")
SECTION_FILL = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid")
INPUT_FILL = PatternFill(start_color="EFF6FF", end_color="EFF6FF", fill_type="solid")
OUTPUT_FILL = PatternFill(start_color="ECFDF5", end_color="ECFDF5", fill_type="solid")
GREEN_ALERT_FILL = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
YELLOW_ALERT_FILL = PatternFill(start_color="FEF9C3", end_color="FEF9C3", fill_type="solid")
RED_ALERT_FILL = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")

THIN_SIDE = Side(border_style="thin", color="CBD5E1")
CELL_BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)

TITLE_FONT = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
BOLD_FONT = Font(name="Calibri", size=11, bold=True, color="0F172A")
BODY_FONT = Font(name="Calibri", size=11, color="1E293B")
INPUT_FONT = Font(name="Calibri", size=11, bold=True, color="1D4ED8")
OUTPUT_FONT = Font(name="Calibri", size=11, bold=True, color="047857")

FMT_CURRENCY = "$#,##0.00"
FMT_PERCENT = "0.0%"
FMT_NUMBER = "#,##0.00"
FMT_INT = "#,##0"


def _style_banner(ws: Any, title: str, col_span: int) -> None:
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=col_span)
    cell = ws.cell(row=1, column=1, value=title)
    cell.font = TITLE_FONT
    cell.fill = HEADER_FILL
    cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 30
    ws.views.sheetView[0].showGridLines = True


def _write_table_headers(ws: Any, row: int, headers: list[str], freeze_below: bool = True) -> None:
    ws.row_dimensions[row].height = 24
    for idx, text in enumerate(headers, start=1):
        c = ws.cell(row=row, column=idx, value=text)
        c.font = HEADER_FONT
        c.fill = SECTION_FILL
        c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        c.border = CELL_BORDER
    if freeze_below:
        ws.freeze_panes = f"A{row + 1}"


def _apply_col_widths(ws: Any, widths: dict[int, float]) -> None:
    for col_idx, width in widths.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = width


def _set_cell(
    ws: Any,
    row: int,
    col: int,
    value: Any,
    kind: str = "body",
    num_format: str | None = None,
    align: str = "left",
) -> None:
    c = ws.cell(row=row, column=col, value=value)
    c.border = CELL_BORDER
    c.alignment = Alignment(horizontal=align, vertical="center")
    if kind == "input":
        c.fill = INPUT_FILL
        c.font = INPUT_FONT
    elif kind == "output":
        c.fill = OUTPUT_FILL
        c.font = OUTPUT_FONT
    elif kind == "bold":
        c.font = BOLD_FONT
    else:
        c.font = BODY_FONT
    if num_format:
        c.number_format = num_format


def _apply_cost_traffic_light(ws: Any, cell_range: str, green_max: float = 0.30, yellow_max: float = 0.35) -> None:
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="lessThanOrEqual", formula=[str(green_max)], fill=GREEN_ALERT_FILL),
    )
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="between", formula=[str(green_max + 0.0001), str(yellow_max)], fill=YELLOW_ALERT_FILL),
    )
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="greaterThan", formula=[str(yellow_max)], fill=RED_ALERT_FILL),
    )


def build_sistema_costeo_recetas_pro(output_path: Path) -> Path:
    """Sistema_Costeo_Recetas_PRO.xlsx: 5 hojas conectadas + 2 gráficos nativos + formato condicional."""
    wb = Workbook()

    # 1. Dashboard_Rentabilidad
    ws_dash = wb.active
    ws_dash.title = "Dashboard_Rentabilidad"
    _style_banner(ws_dash, "MargenChef | Dashboard de Rentabilidad Gastronómica (Azul = Editar, Verde = Fórmulas)", 6)
    _write_table_headers(ws_dash, 3, ["Indicador Clave (KPI)", "Valor Actual", "Meta Saludable", "Notas de Control"], freeze_below=False)

    kpis = [
        ("Food Cost Promedio del Menú (%)", "=AVERAGE(Escandallo_Recetas!G4:G9)", "25% - 32%", FMT_PERCENT),
        ("Margen Bruto Promedio en Salón (%)", "=1-B4", ">= 68%", FMT_PERCENT),
        ("Utilidad Promedio por Plato ($)", "=AVERAGE(Escandallo_Recetas!I4:I9)", "Según categoría", FMT_CURRENCY),
        ("Platos en Alerta (Food Cost > 35%)", '=COUNTIF(Escandallo_Recetas!G4:G9,">0.35")', "0 platos", FMT_INT),
        ("Platos Estrella en Ingeniería de Menú", '=COUNTIF(Ingenieria_Menu!G4:G9,"ESTRELLA")', "Promover en salón", FMT_INT),
    ]
    for idx, (label, formula, meta, fmt) in enumerate(kpis, start=4):
        _set_cell(ws_dash, idx, 1, label, kind="bold")
        _set_cell(ws_dash, idx, 2, formula, kind="output", num_format=fmt, align="right")
        _set_cell(ws_dash, idx, 3, meta, kind="body", align="center")
        _set_cell(ws_dash, idx, 4, "Actualización automática desde tus recetas", kind="body")

    # Tabla resumen para gráficos en Dashboard
    _write_table_headers(ws_dash, 11, ["Plato", "Costo Total ($)", "Precio Salón ($)", "Utilidad Bruta ($)"], freeze_below=False)
    for idx in range(4, 10):
        r = idx + 8
        _set_cell(ws_dash, r, 1, f"=Escandallo_Recetas!A{idx}", kind="body")
        _set_cell(ws_dash, r, 2, f"=Escandallo_Recetas!E{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_dash, r, 3, f"=Escandallo_Recetas!F{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_dash, r, 4, f"=Escandallo_Recetas!I{idx}", kind="output", num_format=FMT_CURRENCY, align="right")

    bar = BarChart()
    bar.title = "Costo vs Precio Salón vs Utilidad por Plato ($)"
    bar.y_axis.title = "Monto ($)"
    bar.style = 10
    data_ref = Reference(ws_dash, min_col=2, min_row=11, max_col=4, max_row=17)
    cats_ref = Reference(ws_dash, min_col=1, min_row=12, max_row=17)
    bar.add_data(data_ref, titles_from_data=True)
    bar.set_categories(cats_ref)
    bar.width = 16
    bar.height = 9
    ws_dash.add_chart(bar, "E3")

    pie = PieChart()
    pie.title = "Participación en Utilidad Unitaria por Plato"
    pie_data = Reference(ws_dash, min_col=4, min_row=11, max_row=17)
    pie.add_data(pie_data, titles_from_data=True)
    pie.set_categories(cats_ref)
    pie.width = 13
    pie.height = 9
    ws_dash.add_chart(pie, "E19")
    _apply_col_widths(ws_dash, {1: 38, 2: 18, 3: 18, 4: 32, 5: 16, 6: 16})

    # 2. Base_Insumos (18 insumos con merma)
    ws_ins = wb.create_sheet("Base_Insumos")
    _style_banner(ws_ins, "MargenChef | Catálogo Maestro de Insumos con Merma y Costo Real", 7)
    _write_table_headers(
        ws_ins,
        3,
        ["Insumo", "Categoría", "Precio Compra ($)", "Cantidad Compra", "Unidad Base", "Merma (%)", "Costo Real / Unidad Útil ($)"],
    )
    insumos = [
        ("Pechuga de Pollo", "Proteínas", 4.80, 1000, "g", 0.12),
        ("Lomo de Res", "Proteínas", 11.50, 1000, "g", 0.15),
        ("Carne Molida Especial", "Proteínas", 6.20, 1000, "g", 0.08),
        ("Salmón Fresco", "Proteínas", 16.00, 1000, "g", 0.18),
        ("Queso Mozzarella", "Lácteos", 7.40, 1000, "g", 0.02),
        ("Crema de Leche", "Lácteos", 3.60, 1000, "ml", 0.03),
        ("Mantequilla sin Sal", "Lácteos", 8.20, 1000, "g", 0.02),
        ("Arroz Extra", "Secos", 1.50, 1000, "g", 0.00),
        ("Pasta Fettuccine", "Secos", 2.40, 1000, "g", 0.00),
        ("Pan Brioche Hamburguesa", "Panadería", 4.80, 12, "und", 0.00),
        ("Papa Amarilla / Tumbay", "Vegetales", 1.40, 1000, "g", 0.22),
        ("Tomate Italiano", "Vegetales", 1.30, 1000, "g", 0.12),
        ("Cebolla Roja", "Vegetales", 1.10, 1000, "g", 0.15),
        ("Palta / Aguacate", "Vegetales", 2.80, 1000, "g", 0.28),
        ("Aceite Vegetal", "Abarrotes", 2.60, 1000, "ml", 0.02),
        ("Café Espresso en Grano", "Bebidas", 18.00, 1000, "g", 0.02),
        ("Leche Entera", "Bebidas", 1.35, 1000, "ml", 0.02),
        ("Envase Kraft + Cubiertos", "Empaques", 18.00, 50, "und", 0.00),
    ]
    for idx, (nombre, cat, precio, cant, und, merma) in enumerate(insumos, start=4):
        _set_cell(ws_ins, idx, 1, nombre, kind="bold")
        _set_cell(ws_ins, idx, 2, cat, kind="body")
        _set_cell(ws_ins, idx, 3, precio, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_ins, idx, 4, cant, kind="input", num_format=FMT_NUMBER, align="right")
        _set_cell(ws_ins, idx, 5, und, kind="body", align="center")
        _set_cell(ws_ins, idx, 6, merma, kind="input", num_format=FMT_PERCENT, align="right")
        _set_cell(ws_ins, idx, 7, f"=IFERROR(C{idx}/(D{idx}*(1-F{idx})),0)", kind="output", num_format="$#,##0.0000", align="right")
    _apply_col_widths(ws_ins, {1: 28, 2: 16, 3: 18, 4: 18, 5: 14, 6: 14, 7: 28})

    # 3. Escandallo_Recetas (6 platos conectados con INDEX/MATCH)
    ws_esc = wb.create_sheet("Escandallo_Recetas")
    _style_banner(ws_esc, "MargenChef | Escandallo de Platos (Conectado con INDEX/MATCH a Base_Insumos)", 10)
    _write_table_headers(
        ws_esc,
        3,
        [
            "Plato",
            "Insumo Principal",
            "Gramos / Und",
            "Complementos + Empaque ($)",
            "Costo Total Plato ($)",
            "Precio Venta Salón ($)",
            "Food Cost (%)",
            "Margen Bruto (%)",
            "Utilidad Bruta ($)",
            "Estado Semáforo",
        ],
    )
    platos = [
        ("Burger Clásica Brioche", "Carne Molida Especial", 180, 1.35, 9.50),
        ("Lomo Saltado Tradicional", "Lomo de Res", 220, 1.45, 13.50),
        ("Pollo a la Plancha Fit", "Pechuga de Pollo", 230, 0.95, 8.90),
        ("Salmón con Puré y Vegetales", "Salmón Fresco", 210, 1.65, 14.50),
        ("Pasta Alfredo con Pollo", "Pasta Fettuccine", 180, 1.95, 9.80),
        ("Latte Helado 12oz", "Café Espresso en Grano", 18, 0.68, 3.80),
    ]
    for idx, (plato, insumo, cant, extra, pvp) in enumerate(platos, start=4):
        _set_cell(ws_esc, idx, 1, plato, kind="bold")
        _set_cell(ws_esc, idx, 2, insumo, kind="input")
        _set_cell(ws_esc, idx, 3, cant, kind="input", num_format=FMT_NUMBER, align="right")
        _set_cell(ws_esc, idx, 4, extra, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(
            ws_esc,
            idx,
            5,
            f"=IFERROR(INDEX(Base_Insumos!$G$4:$G$21,MATCH(B{idx},Base_Insumos!$A$4:$A$21,0))*C{idx}+D{idx},0)",
            kind="output",
            num_format=FMT_CURRENCY,
            align="right",
        )
        _set_cell(ws_esc, idx, 6, pvp, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_esc, idx, 7, f"=IFERROR(E{idx}/F{idx},0)", kind="output", num_format=FMT_PERCENT, align="right")
        _set_cell(ws_esc, idx, 8, f"=IFERROR((F{idx}-E{idx})/F{idx},0)", kind="output", num_format=FMT_PERCENT, align="right")
        _set_cell(ws_esc, idx, 9, f"=F{idx}-E{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(
            ws_esc,
            idx,
            10,
            f'=IF(G{idx}<=0.30,"RENTABLE",IF(G{idx}<=0.35,"REVISAR","ALERTA"))',
            kind="output",
            align="center",
        )
    _apply_cost_traffic_light(ws_esc, "G4:G9", green_max=0.30, yellow_max=0.35)
    dv_ins = DataValidation(type="list", formula1="=Base_Insumos!$A$4:$A$21", allow_blank=True)
    ws_esc.add_data_validation(dv_ins)
    dv_ins.add("B4:B9")
    _apply_col_widths(ws_esc, {1: 28, 2: 24, 3: 14, 4: 24, 5: 19, 6: 20, 7: 15, 8: 16, 9: 18, 10: 16})

    # 4. Precios_Delivery_Apps
    ws_del = wb.create_sheet("Precios_Delivery_Apps")
    _style_banner(ws_del, "MargenChef | Calculadora de Precios Rappi / PedidosYa / Uber Eats (Sin Perder Utilidad)", 8)
    _write_table_headers(ws_del, 3, ["App de Delivery", "Comisión App (%)", "Impuesto s/ Comisión (%)", "Empaque Extra ($)", "Notas", "", "", ""], freeze_below=False)
    _set_cell(ws_del, 4, 1, "Rappi", kind="bold")
    _set_cell(ws_del, 4, 2, 0.28, kind="input", num_format=FMT_PERCENT, align="right")
    _set_cell(ws_del, 4, 3, 0.18, kind="input", num_format=FMT_PERCENT, align="right")
    _set_cell(ws_del, 4, 4, 0.45, kind="input", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws_del, 4, 5, "Comisión estándar LATAM + IVA/IGV", kind="body")
    _set_cell(ws_del, 5, 1, "PedidosYa", kind="bold")
    _set_cell(ws_del, 5, 2, 0.27, kind="input", num_format=FMT_PERCENT, align="right")
    _set_cell(ws_del, 5, 3, 0.18, kind="input", num_format=FMT_PERCENT, align="right")
    _set_cell(ws_del, 5, 4, 0.45, kind="input", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws_del, 5, 5, "Editable según tu contrato", kind="body")
    _set_cell(ws_del, 6, 1, "Uber Eats", kind="bold")
    _set_cell(ws_del, 6, 2, 0.30, kind="input", num_format=FMT_PERCENT, align="right")
    _set_cell(ws_del, 6, 3, 0.18, kind="input", num_format=FMT_PERCENT, align="right")
    _set_cell(ws_del, 6, 4, 0.45, kind="input", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws_del, 6, 5, "Plan Marketplace estándar", kind="body")

    _write_table_headers(
        ws_del,
        8,
        [
            "Plato",
            "Precio Salón ($)",
            "Utilidad Objetivo ($)",
            "Precio Mínimo Rappi ($)",
            "Precio Mínimo PedidosYa ($)",
            "Precio Mínimo Uber Eats ($)",
            "Pérdida si Cobras Igual en Rappi ($)",
            "Diferencia (%)",
        ],
    )
    for i in range(4, 10):
        r = i + 5
        _set_cell(ws_del, r, 1, f"=Escandallo_Recetas!A{i}", kind="body")
        _set_cell(ws_del, r, 2, f"=Escandallo_Recetas!F{i}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_del, r, 3, f"=Escandallo_Recetas!I{i}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_del, r, 4, f"=IFERROR((Escandallo_Recetas!E{i}+C{r}+$D$4)/(1-($B$4*(1+$C$4))),0)", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_del, r, 5, f"=IFERROR((Escandallo_Recetas!E{i}+C{r}+$D$5)/(1-($B$5*(1+$C$5))),0)", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_del, r, 6, f"=IFERROR((Escandallo_Recetas!E{i}+C{r}+$D$6)/(1-($B$6*(1+$C$6))),0)", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_del, r, 7, f"=C{r}-(B{r}*(1-($B$4*(1+$C$4)))-Escandallo_Recetas!E{i}-$D$4)", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_del, r, 8, f"=IFERROR((D{r}-B{r})/B{r},0)", kind="output", num_format=FMT_PERCENT, align="right")
    _apply_col_widths(ws_del, {1: 28, 2: 16, 3: 20, 4: 22, 5: 24, 6: 24, 7: 30, 8: 15})

    # 5. Ingenieria_Menu
    ws_menu = wb.create_sheet("Ingenieria_Menu")
    _style_banner(ws_menu, "MargenChef | Matriz de Ingeniería de Menú (Estrella / Caballito / Rompecabezas / Perro)", 7)
    _write_table_headers(
        ws_menu,
        3,
        ["Plato", "Unidades Vendidas / Mes", "Margen Unitario ($)", "Margen Total ($)", "Rentabilidad vs Promedio", "Popularidad vs Promedio", "Clasificación Estratégica"],
    )
    unidades = [280, 195, 140, 65, 220, 340]
    for idx, uds in enumerate(unidades, start=4):
        _set_cell(ws_menu, idx, 1, f"=Escandallo_Recetas!A{idx}", kind="body")
        _set_cell(ws_menu, idx, 2, uds, kind="input", num_format=FMT_INT, align="right")
        _set_cell(ws_menu, idx, 3, f"=Escandallo_Recetas!I{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_menu, idx, 4, f"=B{idx}*C{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_menu, idx, 5, f'=IF(C{idx}>=AVERAGE($C$4:$C$9),"ALTA","BAJA")', kind="output", align="center")
        _set_cell(ws_menu, idx, 6, f'=IF(B{idx}>=AVERAGE($B$4:$B$9)*0.7,"ALTA","BAJA")', kind="output", align="center")
        _set_cell(
            ws_menu,
            idx,
            7,
            f'=IF(AND(E{idx}="ALTA",F{idx}="ALTA"),"ESTRELLA",IF(AND(E{idx}="BAJA",F{idx}="ALTA"),"CABALLITO",IF(AND(E{idx}="ALTA",F{idx}="BAJA"),"ROMPECABEZAS","PERRO")))',
            kind="output",
            align="center",
        )
    _apply_col_widths(ws_menu, {1: 28, 2: 22, 3: 20, 4: 18, 5: 24, 6: 24, 7: 24})

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path


def build_kit_rentabilidad_reposteria(output_path: Path) -> Path:
    """Rentabilidad_Reposteria_PRO.xlsx: 4 hojas conectadas + gráfico nativo + lista desplegable + semáforo."""
    wb = Workbook()

    # 1. Dashboard_Pedidos
    ws_dash = wb.active
    ws_dash.title = "Dashboard_Pedidos"
    _style_banner(ws_dash, "MargenChef Repostería | Dashboard de Pedidos y Rentabilidad", 5)
    _write_table_headers(ws_dash, 3, ["Métrica de Negocio", "Valor", "Referencia"], freeze_below=False)
    dash_rows = [
        ("Ventas Totales Registradas ($)", "=SUM(Agenda_Pedidos_Cobros!D4:D10)", "Pedidos en agenda", FMT_CURRENCY),
        ("Anticipos Cobrados ($)", "=SUM(Agenda_Pedidos_Cobros!E4:E10)", "Efectivo recibido", FMT_CURRENCY),
        ("Saldo Pendiente por Cobrar ($)", "=SUM(Agenda_Pedidos_Cobros!F4:F10)", "Cobrar al entregar", FMT_CURRENCY),
        ("Costo Directo Promedio por Postre ($)", "=AVERAGE(Cotizador_Tortas_Postres!F4:F9)", "Insumos + empaque + gas + MO", FMT_CURRENCY),
        ("Margen Promedio Catálogo (%)", "=AVERAGE(Cotizador_Tortas_Postres!I4:I9)", "Meta recomendada >= 45%", FMT_PERCENT),
    ]
    for idx, (lbl, form, ref, fmt) in enumerate(dash_rows, start=4):
        _set_cell(ws_dash, idx, 1, lbl, kind="bold")
        _set_cell(ws_dash, idx, 2, form, kind="output", num_format=fmt, align="right")
        _set_cell(ws_dash, idx, 3, ref, kind="body")

    bar = BarChart()
    bar.title = "Costo Total vs Precio Recomendado por Producto ($)"
    bar.style = 10
    _write_table_headers(ws_dash, 11, ["Producto de Repostería", "Costo Total ($)", "Precio Recomendado ($)"], freeze_below=False)
    for i in range(4, 10):
        r = i + 8
        _set_cell(ws_dash, r, 1, f"=Cotizador_Tortas_Postres!A{i}", kind="body")
        _set_cell(ws_dash, r, 2, f"=Cotizador_Tortas_Postres!F{i}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_dash, r, 3, f"=Cotizador_Tortas_Postres!H{i}", kind="output", num_format=FMT_CURRENCY, align="right")

    bar.add_data(Reference(ws_dash, min_col=2, min_row=11, max_col=3, max_row=17), titles_from_data=True)
    bar.set_categories(Reference(ws_dash, min_col=1, min_row=12, max_row=17))
    bar.width = 16
    bar.height = 9
    ws_dash.add_chart(bar, "D3")
    _apply_col_widths(ws_dash, {1: 36, 2: 20, 3: 24, 4: 18, 5: 18})

    # 2. Insumos_Reposteria
    ws_ins = wb.create_sheet("Insumos_Reposteria")
    _style_banner(ws_ins, "MargenChef Repostería | Base de Insumos y Empaques por Gramo/Unidad", 6)
    _write_table_headers(ws_ins, 3, ["Insumo / Empaque", "Precio Empaque ($)", "Contenido", "Unidad", "Merma (%)", "Costo por Gramo / Und ($)"])
    ins_rep = [
        ("Harina Pastelera", 1.80, 1000, "g", 0.02),
        ("Azúcar Blanca Fina", 1.40, 1000, "g", 0.01),
        ("Mantequilla sin Sal", 8.50, 1000, "g", 0.02),
        ("Huevos (Maple x30)", 5.40, 30, "und", 0.03),
        ("Chocolate Cobertura Bitter", 14.00, 1000, "g", 0.04),
        ("Crema para Batir", 4.50, 1000, "ml", 0.05),
        ("Queso Crema", 9.80, 1000, "g", 0.02),
        ("Manjar Blanco / Dulce Leche", 5.20, 1000, "g", 0.03),
        ("Cacao en Polvo", 11.00, 1000, "g", 0.02),
        ("Esencia de Vainilla", 4.20, 250, "ml", 0.01),
        ("Fresas Frescas", 3.50, 1000, "g", 0.15),
        ("Base Cartón Dorado #24", 9.50, 10, "und", 0.00),
        ("Caja Torta Alta con Visor", 16.00, 10, "und", 0.00),
        ("Capacillos + Caja Cupcakes x12", 12.00, 10, "und", 0.00),
        ("Cinta + Sticker Marca", 8.00, 50, "und", 0.00),
        ("Gas / Horno Eléctrico (Estimado/Hora)", 0.65, 1, "hora", 0.00),
    ]
    for idx, (nom, pre, cant, und, mer) in enumerate(ins_rep, start=4):
        _set_cell(ws_ins, idx, 1, nom, kind="bold")
        _set_cell(ws_ins, idx, 2, pre, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_ins, idx, 3, cant, kind="input", num_format=FMT_NUMBER, align="right")
        _set_cell(ws_ins, idx, 4, und, kind="body", align="center")
        _set_cell(ws_ins, idx, 5, mer, kind="input", num_format=FMT_PERCENT, align="right")
        _set_cell(ws_ins, idx, 6, f"=IFERROR(B{idx}/(C{idx}*(1-E{idx})),0)", kind="output", num_format="$#,##0.0000", align="right")
    _apply_col_widths(ws_ins, {1: 34, 2: 18, 3: 14, 4: 12, 5: 14, 6: 26})

    # 3. Cotizador_Tortas_Postres
    ws_cot = wb.create_sheet("Cotizador_Tortas_Postres")
    _style_banner(ws_cot, "MargenChef Repostería | Cotizador Exacto (Ingredientes + Horno + Mano de Obra + Margen)", 10)
    _write_table_headers(
        ws_cot,
        3,
        [
            "Producto",
            "Costo Ingredientes ($)",
            "Empaque + Base ($)",
            "Horno/Luz ($)",
            "Horas Trabajo × Tarifa ($)",
            "Costo Total Real ($)",
            "Margen Deseado (%)",
            "Precio Recomendado ($)",
            "Margen Final (%)",
            "Precio Mayorista (-12%)",
        ],
    )
    _set_cell(ws_cot, 11, 1, "Tu Tarifa por Hora de Mano de Obra ($/h):", kind="bold")
    _set_cell(ws_cot, 11, 2, 7.50, kind="input", num_format=FMT_CURRENCY, align="right")

    productos_rep = [
        ("Torta de Chocolate (15 porciones)", 8.80, 2.75, 0.95, 2.5, 0.45),
        ("Torta Red Velvet (20 porciones)", 11.40, 2.95, 1.10, 3.0, 0.48),
        ("Caja x12 Cupcakes Decorados", 5.20, 1.50, 0.65, 1.8, 0.50),
        ("Caja x12 Alfajores Artesanales", 4.10, 1.35, 0.55, 1.5, 0.45),
        ("Cheesecake Frutos Rojos (12 porc.)", 9.90, 2.60, 0.80, 2.0, 0.48),
        ("Caja x9 Brownies Fudge", 4.80, 1.25, 0.60, 1.2, 0.45),
    ]
    for idx, (prod, ing, emp, gas, hrs, marg) in enumerate(productos_rep, start=4):
        _set_cell(ws_cot, idx, 1, prod, kind="bold")
        _set_cell(ws_cot, idx, 2, ing, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_cot, idx, 3, emp, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_cot, idx, 4, gas, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_cot, idx, 5, f"={hrs}*$B$11", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_cot, idx, 6, f"=SUM(B{idx}:E{idx})", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_cot, idx, 7, marg, kind="input", num_format=FMT_PERCENT, align="right")
        _set_cell(ws_cot, idx, 8, f"=IFERROR(F{idx}/(1-G{idx}),0)", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_cot, idx, 9, f"=IFERROR((H{idx}-F{idx})/H{idx},0)", kind="output", num_format=FMT_PERCENT, align="right")
        _set_cell(ws_cot, idx, 10, f"=H{idx}*0.88", kind="output", num_format=FMT_CURRENCY, align="right")
    _apply_col_widths(ws_cot, {1: 34, 2: 20, 3: 18, 4: 15, 5: 22, 6: 19, 7: 18, 8: 22, 9: 16, 10: 21})

    # 4. Agenda_Pedidos_Cobros
    ws_ag = wb.create_sheet("Agenda_Pedidos_Cobros")
    _style_banner(ws_ag, "MargenChef Repostería | Agenda de Pedidos, Anticipos y Saldos", 7)
    _write_table_headers(ws_ag, 3, ["Fecha Entrega", "Cliente", "Producto", "Precio Total ($)", "Anticipo Recibido ($)", "Saldo Pendiente ($)", "Estado"])
    pedidos = [
        ("2026-12-12", "María López", "Torta de Chocolate (15 porciones)", "=Cotizador_Tortas_Postres!H4", 25.00, "PENDIENTE"),
        ("2026-12-13", "Carlos Ruiz", "Caja x12 Cupcakes Decorados", "=Cotizador_Tortas_Postres!H6", 40.40, "PAGADO"),
        ("2026-12-15", "Ana Torres", "Cheesecake Frutos Rojos (12 porc.)", "=Cotizador_Tortas_Postres!H8", 25.00, "PENDIENTE"),
        ("2026-12-18", "Lucía Méndez", "Torta Red Velvet (20 porciones)", "=Cotizador_Tortas_Postres!H5", 72.98, "PAGADO"),
    ]
    for idx, (fch, cli, prd, tot, ant, est) in enumerate(pedidos, start=4):
        _set_cell(ws_ag, idx, 1, fch, kind="input", align="center")
        _set_cell(ws_ag, idx, 2, cli, kind="input")
        _set_cell(ws_ag, idx, 3, prd, kind="input")
        _set_cell(ws_ag, idx, 4, tot, kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_ag, idx, 5, ant, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_ag, idx, 6, f"=MAX(0,D{idx}-E{idx})", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_ag, idx, 7, est, kind="input", align="center")

    dv_est = DataValidation(type="list", formula1='"PAGADO,PENDIENTE"', allow_blank=True)
    ws_ag.add_data_validation(dv_est)
    dv_est.add("G4:G20")
    ws_ag.conditional_formatting.add("G4:G20", CellIsRule(operator="equal", formula=['"PAGADO"'], fill=GREEN_ALERT_FILL))
    ws_ag.conditional_formatting.add("G4:G20", CellIsRule(operator="equal", formula=['"PENDIENTE"'], fill=YELLOW_ALERT_FILL))
    _apply_col_widths(ws_ag, {1: 15, 2: 20, 3: 32, 4: 17, 5: 20, 6: 19, 7: 15})

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path


def build_control_financiero_restaurante(output_path: Path) -> Path:
    """Control_Financiero_Gastro_PRO.xlsx: 4 hojas + 2 gráficos nativos + Prime Cost + Flujo 12M."""
    wb = Workbook()

    # 1. Dashboard_Financiero
    ws_dash = wb.active
    ws_dash.title = "Dashboard_Financiero"
    _style_banner(ws_dash, "MargenChef Finanzas | Dashboard Gerencial (Prime Cost, Punto de Equilibrio y Flujo 12M)", 6)
    _write_table_headers(ws_dash, 3, ["Indicador Financiero Anual", "Resultado", "Meta Recomendada", "Diagnóstico Automático"], freeze_below=False)

    fin_kpis = [
        ("Ventas Totales 12 Meses ($)", "=SUM(Flujo_Caja_12M!D4:D15)", "Crecimiento sostenido", "Ingreso bruto anual", FMT_CURRENCY),
        ("Compras e Insumos Totales ($)", "=SUM(Flujo_Caja_12M!E4:E15)", "<= 32% de ventas", "Control de recetas", FMT_CURRENCY),
        ("Food Cost Real Anual (%)", "=IFERROR(B5/B4,0)", "28% - 32%", '=IF(B6<=0.32,"SALUDABLE","REVISAR MERMA/PRECIOS")', FMT_PERCENT),
        ("Prime Cost (Alimentos + Nómina) (%)", "=IFERROR((B5+SUM(Flujo_Caja_12M!G4:G15))/B4,0)", "<= 60%", '=IF(B7<=0.60,"CONTROLADO","ALERTA PRIME COST >60%")', FMT_PERCENT),
        ("Utilidad Neta Acumulada 12M ($)", "=SUM(Flujo_Caja_12M!I4:I15)", "Meta >= 15% neto", '=IF(IFERROR(B8/B4,0)>=0.15,"EXCELENTE","MEJORAR MARGEN")', FMT_CURRENCY),
    ]
    for idx, (lbl, form, meta, diag, fmt) in enumerate(fin_kpis, start=4):
        _set_cell(ws_dash, idx, 1, lbl, kind="bold")
        _set_cell(ws_dash, idx, 2, form, kind="output", num_format=fmt, align="right")
        _set_cell(ws_dash, idx, 3, meta, kind="body", align="center")
        _set_cell(ws_dash, idx, 4, diag, kind="output" if str(diag).startswith("=") else "body", align="center")
    _apply_cost_traffic_light(ws_dash, "B6:B6", green_max=0.30, yellow_max=0.34)
    _apply_cost_traffic_light(ws_dash, "B7:B7", green_max=0.58, yellow_max=0.62)

    bar = BarChart()
    bar.title = "Evolución Mensual: Ventas Totales vs Utilidad Neta ($)"
    bar.style = 10
    bar.add_data(Reference(wb.create_sheet("Flujo_Caja_12M"), min_col=4, min_row=3, max_col=4, max_row=15), titles_from_data=True)
    ws_flujo = wb["Flujo_Caja_12M"]
    bar.add_data(Reference(ws_flujo, min_col=9, min_row=3, max_col=9, max_row=15), titles_from_data=True)
    bar.set_categories(Reference(ws_flujo, min_col=1, min_row=4, max_row=15))
    bar.width = 18
    bar.height = 10
    ws_dash.add_chart(bar, "E3")

    bar2 = BarChart()
    bar2.title = "Comparativa Mensual: Ventas Salón vs Delivery ($)"
    bar2.style = 10
    bar2.add_data(Reference(ws_flujo, min_col=2, min_row=3, max_col=3, max_row=15), titles_from_data=True)
    bar2.set_categories(Reference(ws_flujo, min_col=1, min_row=4, max_row=15))
    bar2.width = 18
    bar2.height = 9
    ws_dash.add_chart(bar2, "E21")

    _apply_col_widths(ws_dash, {1: 38, 2: 20, 3: 20, 4: 26, 5: 16, 6: 16})

    # 2. Punto_Equilibrio
    ws_pe = wb.create_sheet("Punto_Equilibrio")
    _style_banner(ws_pe, "MargenChef Finanzas | Punto de Equilibrio Mensual y Diario", 3)
    _write_table_headers(ws_pe, 3, ["Concepto", "Monto / Valor", "Notas"])
    pe_rows = [
        ("Alquiler del Local ($/mes)", 1800, "input", FMT_CURRENCY, "Renta mensual"),
        ("Servicios Básicos (Luz, Agua, Gas, Internet)", 480, "input", FMT_CURRENCY, "Gastos operativos fijos"),
        ("Nómina Fija Base + Cargas ($/mes)", 3600, "input", FMT_CURRENCY, "Personal fijo mensual"),
        ("Software, Contabilidad y Otros Fijos ($/mes)", 320, "input", FMT_CURRENCY, "Suscripciones y varios"),
        ("Total Costos Fijos Mensuales ($)", "=SUM(B4:B7)", "output", FMT_CURRENCY, "Debes cubrir esto antes de ganar"),
        ("Food Cost + Empaque Promedio (%)", 0.32, "input", FMT_PERCENT, "Costo variable directo"),
        ("Margen de Contribución (%)", "=1-B9", "output", FMT_PERCENT, "% que queda para pagar fijos"),
        ("Venta Mínima Mensual (Punto de Equilibrio)", "=IFERROR(B8/B10,0)", "output", FMT_CURRENCY, "Meta mínima mensual sin pérdidas"),
        ("Días Operativos al Mes", 26, "input", FMT_INT, "Días abiertos por mes"),
        ("Venta Mínima Diaria ($)", "=IFERROR(B11/B12,0)", "output", FMT_CURRENCY, "Meta mínima cada día"),
        ("Ticket Promedio por Cliente ($)", 14.50, "input", FMT_CURRENCY, "Consumo promedio"),
        ("Clientes / Pedidos Mínimos por Día", "=IFERROR(B13/B14,0)", "output", FMT_NUMBER, "Tickets diarios para empatar"),
    ]
    for idx, (lbl, val, kind, fmt, note) in enumerate(pe_rows, start=4):
        _set_cell(ws_pe, idx, 1, lbl, kind="bold" if kind == "output" else "body")
        _set_cell(ws_pe, idx, 2, val, kind=kind, num_format=fmt, align="right")
        _set_cell(ws_pe, idx, 3, note, kind="body")
    _apply_col_widths(ws_pe, {1: 42, 2: 20, 3: 40})

    # 3. Flujo_Caja_12M (ya creada para el gráfico)
    _style_banner(ws_flujo, "MargenChef Finanzas | Flujo de Caja 12 Meses (Salón vs Delivery)", 10)
    _write_table_headers(
        ws_flujo,
        3,
        [
            "Mes",
            "Ventas Salón ($)",
            "Ventas Delivery ($)",
            "Ventas Totales ($)",
            "Compras Insumos (SUMIF) ($)",
            "Comisiones Apps 28% ($)",
            "Nómina Total ($)",
            "Fijos Local ($)",
            "Utilidad Neta ($)",
            "Utilidad Acumulada ($)",
        ],
    )
    meses = [
        ("Enero", 11200, 3800, 3600),
        ("Febrero", 11800, 4100, 3600),
        ("Marzo", 12500, 4400, 3700),
        ("Abril", 12900, 4600, 3700),
        ("Mayo", 13600, 4900, 3800),
        ("Junio", 13200, 5100, 3800),
        ("Julio", 14500, 5400, 3900),
        ("Agosto", 14100, 5200, 3900),
        ("Septiembre", 13800, 5000, 3800),
        ("Octubre", 14800, 5600, 4000),
        ("Noviembre", 15400, 5900, 4000),
        ("Diciembre", 17200, 6800, 4300),
    ]
    for idx, (m_nom, vsal, vdel, nomina) in enumerate(meses, start=4):
        _set_cell(ws_flujo, idx, 1, m_nom, kind="bold")
        _set_cell(ws_flujo, idx, 2, vsal, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 3, vdel, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 4, f"=B{idx}+C{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 5, f"=SUMIF(Registro_Compras!$A$4:$A$27,A{idx},Registro_Compras!$D$4:$D$27)", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 6, f"=C{idx}*0.28", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 7, nomina, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 8, "=Punto_Equilibrio!$B$4+Punto_Equilibrio!$B$5+Punto_Equilibrio!$B$7", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 9, f"=D{idx}-E{idx}-F{idx}-G{idx}-H{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_flujo, idx, 10, f"=I{idx}" if idx == 4 else f"=J{idx-1}+I{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
    _apply_col_widths(ws_flujo, {1: 14, 2: 17, 3: 18, 4: 18, 5: 25, 6: 20, 7: 16, 8: 16, 9: 17, 10: 21})

    # 4. Registro_Compras (24 registros conectados vía SUMIF)
    ws_comp = wb.create_sheet("Registro_Compras")
    _style_banner(ws_comp, "MargenChef Finanzas | Registro de Compras (Conectado vía SUMIF al Flujo de Caja)", 5)
    _write_table_headers(ws_comp, 3, ["Mes", "Proveedor / Concepto", "Categoría", "Monto ($)", "Notas"])
    row_ptr = 4
    for m_nom, vsal, vdel, _ in meses:
        tot = vsal + vdel
        _set_cell(ws_comp, row_ptr, 1, m_nom, kind="input")
        _set_cell(ws_comp, row_ptr, 2, "Mercado Central / Proteínas y Frescos", kind="input")
        _set_cell(ws_comp, row_ptr, 3, "Alimentos", kind="input")
        _set_cell(ws_comp, row_ptr, 4, round(tot * 0.24, 2), kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_comp, row_ptr, 5, "Compra semanal consolidada", kind="body")
        row_ptr += 1
        _set_cell(ws_comp, row_ptr, 1, m_nom, kind="input")
        _set_cell(ws_comp, row_ptr, 2, "Distribuidora Secos, Bebidas y Empaques", kind="input")
        _set_cell(ws_comp, row_ptr, 3, "Abarrotes/Empaques", kind="input")
        _set_cell(ws_comp, row_ptr, 4, round(tot * 0.07, 2), kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws_comp, row_ptr, 5, "Reposición mensual", kind="body")
        row_ptr += 1
    _apply_col_widths(ws_comp, {1: 14, 2: 38, 3: 22, 4: 16, 5: 28})

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path
