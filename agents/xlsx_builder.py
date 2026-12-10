"""Builds professional, formula-driven .xlsx workbooks for SoloMargin Pro kits."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill(start_color="0F172A", end_color="0F172A", fill_type="solid")
SECTION_FILL = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid")
INPUT_FILL = PatternFill(start_color="EFF6FF", end_color="EFF6FF", fill_type="solid")
OUTPUT_FILL = PatternFill(start_color="ECFDF5", end_color="ECFDF5", fill_type="solid")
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
FMT_NUMBER = "#,##0.0"


def _style_banner(ws: Any, title: str, col_span: int) -> None:
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=col_span)
    cell = ws.cell(row=1, column=1, value=title)
    cell.font = TITLE_FONT
    cell.fill = HEADER_FILL
    cell.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 30


def _write_table_headers(ws: Any, row: int, headers: list[str]) -> None:
    ws.row_dimensions[row].height = 24
    for idx, text in enumerate(headers, start=1):
        c = ws.cell(row=row, column=idx, value=text)
        c.font = HEADER_FONT
        c.fill = SECTION_FILL
        c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        c.border = CELL_BORDER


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


def build_freelance_pricing_os(output_path: Path) -> Path:
    """Create Freelance_Pricing_OS.xlsx (3 sheets with live Excel formulas)."""
    wb = Workbook()

    # Sheet 1: Rate Calculator
    ws1 = wb.active
    ws1.title = "Rate Calculator"
    _style_banner(ws1, "SoloMargin | Freelance Hourly & Day Rate Calculator", 3)
    _write_table_headers(ws1, 3, ["Parameter / Metric", "Value", "Notes (Blue = Edit Inputs, Green = Formulas)"])

    rows_s1 = [
        ("Target Annual Net Income ($)", 85000, "input", FMT_CURRENCY, "After-tax take-home target"),
        ("Monthly Business Expenses ($)", 650, "input", FMT_CURRENCY, "Software, hardware, subscriptions"),
        ("Effective Tax Rate (%)", 0.25, "input", FMT_PERCENT, "Income + self-employment tax reserve"),
        ("Working Weeks per Year", 48, "input", "0", "52 weeks minus vacation/sick days"),
        ("Billable Hours per Week", 25, "input", "0", "Realistic client-billed hours (excl. admin)"),
        ("Desired Profit Margin Buffer (%)", 0.15, "input", FMT_PERCENT, "Growth & risk reserve"),
        ("Annual Gross Revenue Needed ($)", "=IFERROR((B4+(B5*12))/(1-B6),0)", "output", FMT_CURRENCY, "Pre-tax revenue needed"),
        ("Total Annual Billable Hours", "=B7*B8", "output", FMT_NUMBER, "Working weeks x billable hours"),
        ("Minimum Break-Even Hourly Rate ($)", "=IFERROR(B10/B11,0)", "output", FMT_CURRENCY, "Never quote below this floor"),
        ("Recommended Hourly Rate ($)", "=B12*(1+B9)", "output", FMT_CURRENCY, "Includes margin buffer"),
        ("Recommended Day Rate (8h) ($)", "=B13*8", "output", FMT_CURRENCY, "Standard full-day client rate"),
        ("Weekly Retainer Benchmark ($)", "=B13*B8", "output", FMT_CURRENCY, "Full-week capacity rate"),
    ]
    for idx, (label, val, kind, fmt, note) in enumerate(rows_s1, start=4):
        _set_cell(ws1, idx, 1, label, kind="bold" if kind == "output" else "body")
        _set_cell(ws1, idx, 2, val, kind=kind, num_format=fmt, align="right")
        _set_cell(ws1, idx, 3, note, kind="body")
    _apply_col_widths(ws1, {1: 38, 2: 20, 3: 48})

    # Sheet 2: 3-Tier Quote Builder
    ws2 = wb.create_sheet("3-Tier Quote Builder")
    _style_banner(ws2, "SoloMargin | 3-Tier Value Quote Builder", 5)
    _write_table_headers(ws2, 3, ["Deliverable Item", "Est. Hours", "Base Rate ($/h)", "Risk Buffer (%)", "Line Price ($)"])

    deliverables = [
        ("Discovery & Architecture Workshop", 6, "='Rate Calculator'!B13", 0.10),
        ("Core Implementation & Setup", 24, "='Rate Calculator'!B13", 0.15),
        ("QA Testing & Documentation", 8, "='Rate Calculator'!B13", 0.10),
        ("Client Handover & Training", 4, "='Rate Calculator'!B13", 0.05),
    ]
    for idx, (item, hrs, rate_f, buf) in enumerate(deliverables, start=4):
        _set_cell(ws2, idx, 1, item, kind="body")
        _set_cell(ws2, idx, 2, hrs, kind="input", num_format=FMT_NUMBER, align="right")
        _set_cell(ws2, idx, 3, rate_f, kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws2, idx, 4, buf, kind="input", num_format=FMT_PERCENT, align="right")
        _set_cell(ws2, idx, 5, f"=B{idx}*C{idx}*(1+D{idx})", kind="output", num_format=FMT_CURRENCY, align="right")

    _set_cell(ws2, 9, 1, "Tier 1 - Essentials (Core Scope)", kind="bold")
    _set_cell(ws2, 9, 5, "=SUM(E4:E6)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws2, 10, 1, "Tier 2 - Recommended (Full Scope)", kind="bold")
    _set_cell(ws2, 10, 5, "=SUM(E4:E7)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws2, 11, 1, "Tier 3 - VIP Priority (+30% Speed & 30d Support)", kind="bold")
    _set_cell(ws2, 11, 5, "=E10*1.3", kind="output", num_format=FMT_CURRENCY, align="right")
    _apply_col_widths(ws2, {1: 42, 2: 14, 3: 18, 4: 16, 5: 20})

    # Sheet 3: Annual Profit Planner
    ws3 = wb.create_sheet("Annual Profit Planner")
    _style_banner(ws3, "SoloMargin | Quarterly & Annual Profit Projection", 5)
    _write_table_headers(ws3, 3, ["Quarter", "Billable Hours Target", "Effective Rate ($/h)", "Projected Gross ($)", "Est. Net Profit ($)"])
    for q_idx, q_name in enumerate(["Q1", "Q2", "Q3", "Q4"], start=4):
        _set_cell(ws3, q_idx, 1, q_name, kind="bold")
        _set_cell(ws3, q_idx, 2, "='Rate Calculator'!B11/4", kind="output", num_format=FMT_NUMBER, align="right")
        _set_cell(ws3, q_idx, 3, "='Rate Calculator'!B13", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws3, q_idx, 4, f"=B{q_idx}*C{q_idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(
            ws3,
            q_idx,
            5,
            f"=D{q_idx}*(1-'Rate Calculator'!$B$6)-('Rate Calculator'!$B$5*3)",
            kind="output",
            num_format=FMT_CURRENCY,
            align="right",
        )
    _set_cell(ws3, 8, 1, "Annual Total", kind="bold")
    _set_cell(ws3, 8, 2, "=SUM(B4:B7)", kind="output", num_format=FMT_NUMBER, align="right")
    _set_cell(ws3, 8, 3, "=AVERAGE(C4:C7)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws3, 8, 4, "=SUM(D4:D7)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws3, 8, 5, "=SUM(E4:E7)", kind="output", num_format=FMT_CURRENCY, align="right")
    _apply_col_widths(ws3, {1: 20, 2: 24, 3: 22, 4: 22, 5: 22})

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path


def build_retainer_profit_kit(output_path: Path) -> Path:
    """Create Retainer_Profit_Workbook.xlsx (3 sheets with live Excel formulas)."""
    wb = Workbook()

    # Sheet 1: Retainer Tier Designer
    ws1 = wb.active
    ws1.title = "Retainer Tier Designer"
    _style_banner(ws1, "SoloMargin | Monthly Retainer Tier Designer", 5)
    _write_table_headers(ws1, 3, ["Input Parameter", "Value", "Notes", "", ""])
    _set_cell(ws1, 4, 1, "Standard Hourly Rate ($)", kind="body")
    _set_cell(ws1, 4, 2, 95, kind="input", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws1, 4, 3, "Your baseline consulting rate", kind="body")
    _set_cell(ws1, 5, 1, "Delivery Cost Rate ($/h)", kind="body")
    _set_cell(ws1, 5, 2, 30, kind="input", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws1, 5, 3, "Your time/contractor cost baseline", kind="body")

    _write_table_headers(ws1, 7, ["Tier Name", "Monthly Hours", "Commitment Discount (%)", "Monthly Retainer ($)", "Gross Margin (%)"])
    tiers = [
        ("Maintenance Tier", 10, 0.05),
        ("Growth Tier (Recommended)", 20, 0.10),
        ("Embedded Partner Tier", 35, 0.15),
    ]
    for idx, (name, hrs, disc) in enumerate(tiers, start=8):
        _set_cell(ws1, idx, 1, name, kind="bold")
        _set_cell(ws1, idx, 2, hrs, kind="input", num_format=FMT_NUMBER, align="right")
        _set_cell(ws1, idx, 3, disc, kind="input", num_format=FMT_PERCENT, align="right")
        _set_cell(ws1, idx, 4, f"=B{idx}*$B$4*(1-C{idx})", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws1, idx, 5, f"=IFERROR((D{idx}-(B{idx}*$B$5))/D{idx},0)", kind="output", num_format=FMT_PERCENT, align="right")
    _apply_col_widths(ws1, {1: 30, 2: 18, 3: 24, 4: 22, 5: 18})

    # Sheet 2: Scope Creep Calculator
    ws2 = wb.create_sheet("Scope-Creep Impact")
    _style_banner(ws2, "SoloMargin | Scope-Creep Margin Erosion Tracker", 5)
    _write_table_headers(ws2, 3, ["Retainer Client", "Monthly Fee ($)", "Contracted Hours", "Actual Hours Spent", "Effective Hourly Rate ($)"])
    clients = [
        ("Acme SaaS", 1710, 20, 22),
        ("Northstar Legal", 2826, 35, 44),
        ("BrightCart", 902.5, 10, 10),
    ]
    for idx, (cname, fee, chrs, ahrs) in enumerate(clients, start=4):
        _set_cell(ws2, idx, 1, cname, kind="body")
        _set_cell(ws2, idx, 2, fee, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws2, idx, 3, chrs, kind="input", num_format=FMT_NUMBER, align="right")
        _set_cell(ws2, idx, 4, ahrs, kind="input", num_format=FMT_NUMBER, align="right")
        _set_cell(ws2, idx, 5, f"=IFERROR(B{idx}/D{idx},0)", kind="output", num_format=FMT_CURRENCY, align="right")

    _set_cell(ws2, 8, 1, "Portfolio Totals / Average", kind="bold")
    _set_cell(ws2, 8, 2, "=SUM(B4:B6)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws2, 8, 3, "=SUM(C4:C6)", kind="output", num_format=FMT_NUMBER, align="right")
    _set_cell(ws2, 8, 4, "=SUM(D4:D6)", kind="output", num_format=FMT_NUMBER, align="right")
    _set_cell(ws2, 8, 5, "=IFERROR(B8/D8,0)", kind="output", num_format=FMT_CURRENCY, align="right")
    _apply_col_widths(ws2, {1: 26, 2: 18, 3: 18, 4: 20, 5: 25})

    # Sheet 3: Client Profitability Tracker
    ws3 = wb.create_sheet("Client Profitability")
    _style_banner(ws3, "SoloMargin | Annual Retainer Revenue & Overage Value", 4)
    _write_table_headers(ws3, 3, ["Client", "Monthly Retainer ($)", "Overage Hours/Mo", "Annualized Client Value ($)"])
    for idx in range(4, 7):
        _set_cell(ws3, idx, 1, f"='Scope-Creep Impact'!A{idx}", kind="body")
        _set_cell(ws3, idx, 2, f"='Scope-Creep Impact'!B{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws3, idx, 3, f"=MAX(0,'Scope-Creep Impact'!D{idx}-'Scope-Creep Impact'!C{idx})", kind="output", num_format=FMT_NUMBER, align="right")
        _set_cell(ws3, idx, 4, f"=(B{idx}+(C{idx}*'Retainer Tier Designer'!$B$4))*12", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws3, 7, 1, "Total Portfolio Annual Value", kind="bold")
    _set_cell(ws3, 7, 4, "=SUM(D4:D6)", kind="output", num_format=FMT_CURRENCY, align="right")
    _apply_col_widths(ws3, {1: 28, 2: 22, 3: 20, 4: 28})

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path


def build_tax_runway_tracker(output_path: Path) -> Path:
    """Create Tax_Runway_Tracker.xlsx (3 sheets with live Excel formulas)."""
    wb = Workbook()

    # Sheet 1: Monthly Ledger
    ws1 = wb.active
    ws1.title = "Monthly Ledger"
    _style_banner(ws1, "SoloMargin | Monthly Freelance Income & Expense Ledger", 5)
    _write_table_headers(ws1, 3, ["Month", "Gross Revenue ($)", "Deductible Expenses ($)", "Net Pre-Tax Profit ($)", "Tax Reserve 25% ($)"])
    months = [
        ("Month 1", 5200, 480),
        ("Month 2", 6100, 520),
        ("Month 3", 5800, 410),
        ("Month 4", 6800, 600),
        ("Month 5", 7200, 550),
        ("Month 6", 6900, 490),
    ]
    for idx, (m_name, rev, exp) in enumerate(months, start=4):
        _set_cell(ws1, idx, 1, m_name, kind="body")
        _set_cell(ws1, idx, 2, rev, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws1, idx, 3, exp, kind="input", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws1, idx, 4, f"=B{idx}-C{idx}", kind="output", num_format=FMT_CURRENCY, align="right")
        _set_cell(ws1, idx, 5, f"=MAX(0,D{idx}*'Quarterly Tax Estimator'!$B$4)", kind="output", num_format=FMT_CURRENCY, align="right")

    _set_cell(ws1, 10, 1, "6-Month Totals", kind="bold")
    _set_cell(ws1, 10, 2, "=SUM(B4:B9)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws1, 10, 3, "=SUM(C4:C9)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws1, 10, 4, "=SUM(D4:D9)", kind="output", num_format=FMT_CURRENCY, align="right")
    _set_cell(ws1, 10, 5, "=SUM(E4:E9)", kind="output", num_format=FMT_CURRENCY, align="right")
    _apply_col_widths(ws1, {1: 18, 2: 20, 3: 24, 4: 22, 5: 22})

    # Sheet 2: Quarterly Tax Estimator
    ws2 = wb.create_sheet("Quarterly Tax Estimator")
    _style_banner(ws2, "SoloMargin | Quarterly Tax Reserve Estimator", 3)
    _write_table_headers(ws2, 3, ["Tax Planning Parameter", "Value", "Notes"])
    s2_rows = [
        ("Estimated Effective Tax Rate (%)", 0.25, "input", FMT_PERCENT, "Federal + state + self-employment"),
        ("6-Month Net Profit ($)", "='Monthly Ledger'!D10", "output", FMT_CURRENCY, "Pulled automatically from Ledger"),
        ("Total Tax Reserve Needed (6M) ($)", "=B4*B5", "output", FMT_CURRENCY, "Transfer to separate Tax Savings account"),
        ("Quarterly Estimated Payment ($)", "=B6/2", "output", FMT_CURRENCY, "Suggested quarterly tax transfer"),
        ("True Spendable Net (6M) ($)", "=B5-B6", "output", FMT_CURRENCY, "Safe amount for personal pay + savings"),
    ]
    for idx, (label, val, kind, fmt, note) in enumerate(s2_rows, start=4):
        _set_cell(ws2, idx, 1, label, kind="bold" if kind == "output" else "body")
        _set_cell(ws2, idx, 2, val, kind=kind, num_format=fmt, align="right")
        _set_cell(ws2, idx, 3, note, kind="body")
    _apply_col_widths(ws2, {1: 36, 2: 20, 3: 44})

    # Sheet 3: 12-Month Runway
    ws3 = wb.create_sheet("12-Month Runway")
    _style_banner(ws3, "SoloMargin | Emergency Fund & Business Runway Calculator", 3)
    _write_table_headers(ws3, 3, ["Runway Metric", "Value", "Guidance"])
    s3_rows = [
        ("Current Liquid Cash Savings ($)", 18000, "input", FMT_CURRENCY, "Cash available excluding tax reserve"),
        ("Monthly Personal Living Burn ($)", 2800, "input", FMT_CURRENCY, "Rent, food, utilities, essentials"),
        ("Monthly Baseline Business Burn ($)", 450, "input", FMT_CURRENCY, "Core tools & fixed overhead"),
        ("Total Monthly Minimum Burn ($)", "=B5+B6", "output", FMT_CURRENCY, "Minimum cash needed if revenue drops to $0"),
        ("Current Runway (Months)", "=IFERROR(B4/B7,0)", "output", FMT_NUMBER, "Target: 6.0+ months for calm pricing"),
        ("6-Month Emergency Fund Target ($)", "=B7*6", "output", FMT_CURRENCY, "Recommended safety buffer"),
        ("Surplus / (Gap) vs 6-Month Target ($)", "=B4-B9", "output", FMT_CURRENCY, "Positive = surplus above 6-month target"),
    ]
    for idx, (label, val, kind, fmt, note) in enumerate(s3_rows, start=4):
        _set_cell(ws3, idx, 1, label, kind="bold" if kind == "output" else "body")
        _set_cell(ws3, idx, 2, val, kind=kind, num_format=fmt, align="right")
        _set_cell(ws3, idx, 3, note, kind="body")
    _apply_col_widths(ws3, {1: 38, 2: 20, 3: 46})

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path
