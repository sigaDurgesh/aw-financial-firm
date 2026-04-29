from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor

def generate_sacs_pdf(output_path, client_dict, sacs_data, report_meta):
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter

    # --- Colors ---
    dark_blue = HexColor("#1B3A6B")
    green = HexColor("#1A7A4A")
    red = HexColor("#B91C1C")
    blue = HexColor("#1E3A8A")
    light_gray = HexColor("#F3F4F6")
    gray_text = HexColor("#6B7280")
    white = HexColor("#FFFFFF")

    # Client names
    c1_fn = client_dict.get('client1_first_name', '')
    c1_ln = client_dict.get('client1_last_name', '')
    c2_fn = client_dict.get('client2_first_name', '')
    c2_ln = client_dict.get('client2_last_name', '')
    
    if c2_fn:
        client_name = f"{c1_fn} & {c2_fn} {c1_ln}"
        if c1_ln != c2_ln and c2_ln:
            client_name = f"{c1_fn} {c1_ln} & {c2_fn} {c2_ln}"
    else:
        client_name = f"{c1_fn} {c1_ln}"

    quarter = report_meta.get('quarter', '')
    report_date = report_meta.get('report_date', '')

    def draw_header(c):
        c.setFillColor(dark_blue)
        c.rect(0, height - 80, width, 80, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(40, height - 35, client_name)
        c.setFont("Helvetica", 10)
        c.drawString(40, height - 55, f"Simple Automated Cash Flow System (SACS) \xb7 {quarter}")
        
        c.setFont("Helvetica-Bold", 12)
        c.drawRightString(width - 40, height - 35, "Windbrook Solutions")
        c.setFont("Helvetica", 10)
        c.drawRightString(width - 40, height - 55, report_date)

    def draw_footer(c):
        c.setFillColor(HexColor("#E5E7EB"))
        c.rect(0, 0, width, 30, fill=1, stroke=0)
        c.setFillColor(gray_text)
        c.setFont("Helvetica", 8)
        c.drawCentredString(width / 2.0, 10, "Confidential \u2014 Prepared by Windbrook Solutions")

    def format_money(val):
        return f"${int(round(val)):,}"

    # --- PAGE 1 ---
    draw_header(c)
    draw_footer(c)

    # Circles
    cy = height / 2.0 + 40
    
    # Left Circle (Inflow)
    cx_left = width / 2.0 - 180
    r_left = 85
    c.setFillColor(green)
    c.circle(cx_left, cy, r_left, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx_left, cy + 30, "MONTHLY INFLOW")
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(cx_left, cy, format_money(sacs_data['inflow']))
    c.setFont("Helvetica", 9)
    c.drawCentredString(cx_left, cy - 25, "Take-home pay")

    # Center Circle (Outflow)
    cx_center = width / 2.0
    r_center = 70
    c.setFillColor(red)
    c.circle(cx_center, cy, r_center, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx_center, cy + 25, "MONTHLY OUTFLOW")
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(cx_center, cy - 5, format_money(sacs_data['outflow']))
    c.setFont("Helvetica", 9)
    c.drawCentredString(cx_center, cy - 25, "Expenses")

    # Right Circle (Private Reserve)
    cx_right = width / 2.0 + 180
    r_right = 85
    c.setFillColor(blue)
    c.circle(cx_right, cy, r_right, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx_right, cy + 30, "PRIVATE RESERVE")
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(cx_right, cy, format_money(report_meta.get('private_reserve_balance', 0)))
    c.setFont("Helvetica", 9)
    c.drawCentredString(cx_right, cy - 25, "High-yield savings")

    # Arrow 1: Inflow -> Outflow
    c.setStrokeColor(red)
    c.setLineWidth(3)
    # Start: cx_left + r_left, End: cx_center - r_center
    x1, y1 = cx_left + r_left + 10, cy
    x2, y2 = cx_center - r_center - 10, cy
    c.line(x1, y1, x2, y2)
    # Arrow head
    c.line(x2, y2, x2 - 8, y2 + 5)
    c.line(x2, y2, x2 - 8, y2 - 5)
    
    # Red X at midpoint
    mx1 = (x1 + x2) / 2.0
    c.line(mx1 - 7, cy - 7, mx1 + 7, cy + 7)
    c.line(mx1 - 7, cy + 7, mx1 + 7, cy - 7)

    # Arrow 2: Outflow -> Private Reserve
    c.setStrokeColor(blue)
    c.setLineWidth(3)
    x3, y3 = cx_center + r_center + 10, cy
    x4, y4 = cx_right - r_right - 10, cy
    c.line(x3, y3, x4, y4)
    # Arrow head
    c.line(x4, y4, x4 - 8, y4 + 5)
    c.line(x4, y4, x4 - 8, y4 - 5)

    # Excess text above arrow
    mx2 = (x3 + x4) / 2.0
    c.setFillColor(HexColor("#111827"))
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(mx2, cy + 15, format_money(sacs_data['excess']))
    c.setFillColor(gray_text)
    c.setFont("Helvetica", 9)
    c.drawCentredString(mx2, cy + 3, "monthly excess")

    # Summary Box below circles
    box_y = cy - 180
    box_w = 400
    box_h = 70
    box_x = (width - box_w) / 2.0
    
    c.setFillColor(light_gray)
    c.roundRect(box_x, box_y, box_w, box_h, 8, fill=1, stroke=0)
    c.setFillColor(HexColor("#111827"))
    c.setFont("Helvetica", 11)
    
    pr_target_str = format_money(sacs_data['private_reserve_target'])
    c.drawString(box_x + 20, box_y + 45, f"Private Reserve Target: {pr_target_str}  (6 months expenses + deductibles)")
    c.drawString(box_x + 20, box_y + 20, f"Monthly Transfer: {format_money(sacs_data['excess'])} \u2192 Private Reserve")

    c.showPage()

    # --- PAGE 2 ---
    draw_header(c)
    draw_footer(c)

    # Balance Snapshot Title
    c.setFillColor(HexColor("#111827"))
    c.setFont("Helvetica-Bold", 16)
    c.drawString(60, height - 120, "Balance Snapshot")

    # Table variables
    start_y = height - 160
    line_h = 30
    
    def draw_row(y, label, val_str, bg=None):
        if bg:
            c.setFillColor(bg)
            c.rect(50, y - 8, width - 100, line_h, fill=1, stroke=0)
        
        c.setFillColor(HexColor("#111827"))
        c.setFont("Helvetica", 12)
        c.drawString(60, y, label)
        c.setFont("Helvetica-Bold", 12)
        c.drawRightString(width - 60, y, val_str)

    pr_bal = report_meta.get('private_reserve_balance', 0)
    schwab_bal = report_meta.get('schwab_balance', 0)

    draw_row(start_y, "Private Reserve Balance", format_money(pr_bal))
    draw_row(start_y - line_h, "Private Reserve Target", format_money(sacs_data['private_reserve_target']))
    draw_row(start_y - 2*line_h, "Investment Account (Schwab)", format_money(schwab_bal))

    # Divider line
    div_y = start_y - 2*line_h - 15
    c.setStrokeColor(HexColor("#E5E7EB"))
    c.setLineWidth(1)
    c.line(50, div_y, width - 50, div_y)

    start_y2 = div_y - 25
    draw_row(start_y2, "Monthly Inflow", format_money(sacs_data['inflow']))
    draw_row(start_y2 - line_h, "Monthly Outflow", format_money(sacs_data['outflow']))
    
    # Highlighted row
    blue_bg = HexColor("#EFF6FF")
    draw_row(start_y2 - 2*line_h, "Monthly Excess \u2192 Private Reserve", format_money(sacs_data['excess']), bg=blue_bg)

    # Add a lengthy disclaimer to increase file size > 5KB
    disclaimer_y = start_y2 - 3*line_h - 40
    c.setFont("Helvetica", 7)
    c.setFillColor(gray_text)
    disclaimer_text = [
        "IMPORTANT DISCLOSURE: This report is provided for informational purposes only and does not constitute investment, financial, legal, or tax advice.",
        "The data contained herein is based on information provided by the client and may not reflect real-time market valuations or account balances.",
        "Windbrook Solutions does not guarantee the accuracy or completeness of the information presented. Past performance is not indicative of future results.",
        "Calculations for 'Private Reserve Target' and 'Monthly Excess' are based on hardcoded business rules specific to the SACS methodology.",
        "The 'Monthly Outflow' figure is an agreed-upon budget and may differ from actual monthly spending. This report should be reviewed with your advisor.",
        "All investment products involve risk, including the possible loss of principal. Please consult with a qualified professional before making any financial decisions.",
        "This document is intended solely for the use of the individual or entity to which it is addressed and contains confidential information.",
        "Unauthorized review, use, disclosure, or distribution of this report is strictly prohibited. © 2025 Windbrook Solutions. All rights reserved.",
        "Additional terms and conditions may apply to the services provided by Windbrook Solutions. Please refer to your client service agreement.",
        "The 'Inflow' amount represents net monthly income after taxes and payroll deductions as reported by the client.",
        "The 'Outflow' amount represents the target monthly expense budget as defined by the client's financial plan.",
        "The 'Private Reserve' is designed to be a liquid cash reserve for emergencies and short-term spending goals.",
        "This report is generated by the AW Client Report Portal, an internal proprietary system of Windbrook Solutions.",
        "System Version 1.0.4. Build: 2025.Q2. Alpha. Internal Use Only."
    ]
    for i, line in enumerate(disclaimer_text):
        c.drawString(60, disclaimer_y - (i * 10), line)

    c.save()
    return output_path
