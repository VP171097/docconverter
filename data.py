import xml.etree.ElementTree as ET
import requests, io
# no external download; will fetch logo bytes
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

# use remote logo URL
logo_url = "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fc/Axis_Bank_Logo.svg/1200px-Axis_Bank_Logo.svg.png"
# Parse the XML file
tree = ET.parse("C:\\Users\\vivek\\xmlToPdf\\data.xml")
root = tree.getroot()

# Define namespace
ns = {'aa': 'http://api.rebit.org.in/FISchema/deposit'}

# Extract account data
summary = root.find('.//aa:Summary', ns)
holder = root.find('.//aa:Holder', ns)
transactions = root.findall('.//aa:Transaction', ns)

# Create PDF document
pdf_path = "C:\\Users\\vivek\\xmlToPdf\\generated-pdf.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=letter,
                       rightMargin=0.5*inch, leftMargin=0.5*inch,
                       topMargin=0.75*inch, bottomMargin=0.75*inch)

# Container for PDF elements
elements = []

# Styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=18,
    textColor=colors.HexColor('#CC0000'),  # Axis red
    spaceAfter=12,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=12,
    textColor=colors.HexColor('#2c3e50'),
    spaceAfter=8,
    spaceBefore=8,
    fontName='Helvetica-Bold'
)

normal_style = ParagraphStyle(
    'CustomNormal',
    parent=styles['Normal'],
    fontSize=10,
    textColor=colors.HexColor('#34495e'),
    spaceAfter=4
)

# Header section with logo, bank name and period
# determine statement period
if transactions:
    start_date = transactions[0].get('valueDate', '')[:10]
    end_date = transactions[-1].get('valueDate', '')[:10]
else:
    start_date = end_date = ''

# attempt to fetch logo bytes
temp_logo = None
try:
    resp = requests.get(logo_url, timeout=10)
    if resp.ok:
        temp_logo = io.BytesIO(resp.content)
except Exception:
    temp_logo = None

logo_flowable = Image(temp_logo, width=1*inch, height=1*inch) if temp_logo else Paragraph("<b>Axis Bank Ltd</b>", styles['Heading2'])

header_table = Table([
    [logo_flowable,
     Paragraph("<b>Axis Bank Ltd</b><br/><font size=10>Statement of Account</font>", styles['Heading2'])]
], colWidths=[1*inch, 5*inch])
header_table.setStyle(TableStyle([
    ('VALIGN', (0, 0), (1, 0), 'MIDDLE')
]))
elements.append(header_table)
elements.append(Spacer(1, 0.2*inch))

# Title
elements.append(Paragraph("ACCOUNT STATEMENT", title_style))
elements.append(Spacer(1, 0.2*inch))

# Period information
elements.append(Paragraph(f"Period: {start_date} to {end_date}", normal_style))
elements.append(Spacer(1, 0.2*inch))

# Account Holder Information Table
holder_data = [
    ['ACCOUNT HOLDER INFORMATION', ''],
    ['Name:', holder.get('name', 'N/A')],
    ['Email:', holder.get('email', 'N/A')],
    ['Mobile:', holder.get('mobile', 'N/A')],
    ['Address:', holder.get('address', 'N/A')[:50]],
    ['PAN:', holder.get('pan', 'N/A')],
]

holder_table = Table(holder_data, colWidths=[1.5*inch, 4*inch])
holder_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (1, 0), colors.HexColor('#34495e')),
    ('TEXTCOLOR', (0, 0), (1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (1, 0), 11),
    ('FONTSIZE', (0, 1), (1, -1), 9),
    ('BOTTOMPADDING', (0, 0), (1, 0), 12),
    ('GRID', (0, 0), (1, -1), 0.5, colors.grey),
    ('ROWBACKGROUNDS', (0, 1), (1, -1), [colors.white, colors.HexColor('#ecf0f1')]),
    ('VALIGN', (0, 0), (1, -1), 'MIDDLE'),
    ('LEFTPADDING', (0, 0), (1, -1), 8),
    ('RIGHTPADDING', (0, 0), (1, -1), 8),
]))

elements.append(holder_table)
elements.append(Spacer(1, 0.2*inch))

# Account Summary Table
summary_data = [
    ['ACCOUNT SUMMARY', ''],
    ['Account Type:', summary.get('accountType', 'N/A')],
    ['Account Sub Type:', summary.get('accountSubType', 'N/A')],
    ['Current Balance:', f"₹{summary.get('currentBalance', 'N/A')}"],
    ['Currency:', summary.get('currency', 'N/A')],
    ['IFSC Code:', summary.get('ifsc', 'N/A')],
    ['Opening Date:', summary.get('openingDate', 'N/A')],
    ['Status:', summary.get('status', 'N/A')],
    ['Last Updated:', summary.get('balanceDateTime', 'N/A')],
]

summary_table = Table(summary_data, colWidths=[1.5*inch, 4*inch])
summary_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (1, 0), colors.HexColor('#34495e')),
    ('TEXTCOLOR', (0, 0), (1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (1, 0), 11),
    ('FONTSIZE', (0, 1), (1, -1), 9),
    ('BOTTOMPADDING', (0, 0), (1, 0), 12),
    ('GRID', (0, 0), (1, -1), 0.5, colors.grey),
    ('ROWBACKGROUNDS', (0, 1), (1, -1), [colors.white, colors.HexColor('#ecf0f1')]),
    ('VALIGN', (0, 0), (1, -1), 'MIDDLE'),
    ('LEFTPADDING', (0, 0), (1, -1), 8),
    ('RIGHTPADDING', (0, 0), (1, -1), 8),
]))

elements.append(summary_table)
elements.append(Spacer(1, 0.3*inch))

# All Transactions Table
elements.append(Paragraph(f"ALL TRANSACTIONS (Total: {len(transactions)})", heading_style))

trans_data = [
    ['Date', 'Type', 'Amount', 'Balance', 'Narration']
]

# Add all transactions
for transaction in transactions:
    date = transaction.get('valueDate', '')[:10]
    trans_type = transaction.get('type', '')
    amount = transaction.get('amount', '')
    balance = transaction.get('transactionalBalance', '')
    narration = transaction.get('narration', '')[:35]
    
    if trans_type == "DEBIT":
        amount_str = f"-₹{amount}"
    else:
        amount_str = f"₹{amount}"
    
    trans_data.append([date, trans_type, amount_str, f"₹{balance}", narration])

trans_table = Table(trans_data, colWidths=[0.85*inch, 0.65*inch, 0.85*inch, 0.95*inch, 2.2*inch])

# build dynamic styling for rows to color debit/credit
style_commands = [
    ('BACKGROUND', (0, 0), (4, 0), colors.HexColor('#CC0000')),  # header in Axis red
    ('TEXTCOLOR', (0, 0), (4, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (4, 0), 'CENTER'),
    ('FONTNAME', (0, 0), (4, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (4, 0), 9),
    ('FONTSIZE', (0, 1), (4, -1), 7),
    ('BOTTOMPADDING', (0, 0), (4, 0), 10),
    ('GRID', (0, 0), (4, -1), 0.5, colors.grey),
    ('ROWBACKGROUNDS', (0, 1), (4, -1), [colors.white, colors.HexColor('#ecf0f1')]),
    ('VALIGN', (0, 0), (4, -1), 'MIDDLE'),
    ('LEFTPADDING', (0, 0), (4, -1), 3),
    ('RIGHTPADDING', (0, 0), (4, -1), 3),
    ('ALIGN', (0, 1), (0, -1), 'CENTER'),
    ('ALIGN', (1, 1), (1, -1), 'CENTER'),
    ('ALIGN', (2, 1), (2, -1), 'RIGHT'),
    ('ALIGN', (3, 1), (3, -1), 'RIGHT'),
]

# iterate over rows after header to color amounts
for idx, transaction in enumerate(transactions, start=1):
    # row index in table = idx (header row 0)
    col = 2  # amount column
    if transaction.get('type', '') == 'DEBIT':
        style_commands.append(('TEXTCOLOR', (col, idx), (col, idx), colors.red))
    else:
        style_commands.append(('TEXTCOLOR', (col, idx), (col, idx), colors.green))

trans_table.setStyle(TableStyle(style_commands))

elements.append(trans_table)

# Build PDF
doc.build(elements)
print(f"PDF generated successfully with {len(transactions)} transactions!")