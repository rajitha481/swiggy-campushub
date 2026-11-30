import os
from reportlab.lib.pagesizes import landscape
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def build_pdf():
    pdf_path = r"C:\Users\muppi\.gemini\antigravity\scratch\swiggy-campus-hub\Swiggy_Food_For_Thought_CampusHub.pdf"
    
    # 16:9 Widescreen dimensions: 13.333 x 7.5 inches
    width, height = 13.333 * inch, 7.5 * inch
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=(width, height),
        leftMargin=0.6 * inch,
        rightMargin=0.6 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch
    )

    styles = getSampleStyleSheet()

    # Custom Swiggy Brand Colors
    C_ORANGE = colors.HexColor("#FC8019")
    C_DARK_BG = colors.HexColor("#181A20")
    C_CARD_BG = colors.HexColor("#22252E")
    C_SUB_CARD = colors.HexColor("#1A1D26")
    C_BORDER = colors.HexColor("#333846")
    C_WHITE = colors.HexColor("#FFFFFF")
    C_TEXT = colors.HexColor("#D1D5DB")
    C_MUTED = colors.HexColor("#9CA3AF")
    C_GREEN = colors.HexColor("#10B981")
    C_YELLOW = colors.HexColor("#F59E0B")
    C_ROSE = colors.HexColor("#F43F5E")
    C_PURPLE = colors.HexColor("#A855F7")

    # Paragraph Styles
    style_tag = ParagraphStyle('Tag', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8, textColor=C_ORANGE, leading=10, spaceAfter=4)
    style_title = ParagraphStyle('SlideTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=18, textColor=C_WHITE, leading=22)
    style_sub = ParagraphStyle('SlideSub', parent=styles['Normal'], fontName='Helvetica', fontSize=10, textColor=C_MUTED, leading=14, spaceAfter=12)
    
    style_card_head = ParagraphStyle('CardHead', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=C_ORANGE, leading=14, spaceAfter=8)
    style_card_head_white = ParagraphStyle('CardHeadWhite', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=C_WHITE, leading=15, spaceAfter=6)
    style_card_head_green = ParagraphStyle('CardHeadGreen', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=C_GREEN, leading=14, spaceAfter=6)
    style_card_head_yellow = ParagraphStyle('CardHeadYellow', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=C_YELLOW, leading=14, spaceAfter=6)
    style_card_head_rose = ParagraphStyle('CardHeadRose', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=C_ROSE, leading=14, spaceAfter=6)
    
    style_body = ParagraphStyle('CardBody', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, textColor=C_TEXT, leading=12, spaceAfter=6)
    style_body_bold = ParagraphStyle('CardBodyBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=C_WHITE, leading=12)
    
    style_stat_num = ParagraphStyle('StatNum', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=22, textColor=C_YELLOW, leading=24)
    style_stat_num_grn = ParagraphStyle('StatNumGrn', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=22, textColor=C_GREEN, leading=24)
    style_stat_lbl = ParagraphStyle('StatLbl', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=C_WHITE, leading=11, spaceAfter=2)
    style_stat_desc = ParagraphStyle('StatDesc', parent=styles['Normal'], fontName='Helvetica', fontSize=7.5, textColor=C_MUTED, leading=10)

    style_table_head = ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=C_ORANGE, leading=11)
    style_table_cell = ParagraphStyle('TD', parent=styles['Normal'], fontName='Helvetica', fontSize=8, textColor=C_TEXT, leading=10)
    style_table_cell_bold = ParagraphStyle('TDBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8, textColor=C_WHITE, leading=10)
    style_table_cell_grn = ParagraphStyle('TDGrn', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=C_GREEN, leading=11)

    story = []

    def slide_header(num, title, sub):
        return [
            Paragraph(f"SWIGGY CAMPUSHUB  |  SLIDE 0{num}/05", style_tag),
            Paragraph(title, style_title),
            Paragraph(sub, style_sub)
        ]

    # ==========================================
    # SLIDE 1: CAMPUS INSIGHT & PRIMARY RESEARCH
    # ==========================================
    story.extend(slide_header(1, "Campus Insight & Primary Research Validation", "Sky-High Craving Frequency Hampered by Prohibitive Delivery Fees & Gate Friction"))
    
    col1_content = [
        Paragraph("THE 3 CRITICAL CAMPUS REALITIES", style_card_head),
        Paragraph("<b>1. The 'Delivery Fee Tax' on Low AOV:</b> Typical student meal is ₹140–₹180. A ₹45–₹60 delivery & platform charge adds 30–40% markup, driving an alarming 78.4% cart abandonment rate.", style_body),
        Paragraph("<b>2. Hostel Gate Friction & Rider Idle Time:</b> 92% of campuses bar delivery riders past security gates. 40–70 riders idle at campus gates between 10 PM and 2 AM. Average gate waiting time is 18.4 minutes per drop.", style_body),
        Paragraph("<b>3. The 'Tu De De, Main GPay Karunga' Friction:</b> 88% of off-campus dining is group-based (3–7 peers). Manual bill-splitting causes awkward debt chasing; 91% report one person constantly absorbing unpaid shares.", style_body)
    ]
    col1_table = Table([[col1_content]], colWidths=[5.9 * inch])
    col1_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_CARD_BG),
        ('BOX', (0,0), (-1,-1), 1, C_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
    ]))

    # Right side 4 stat cards in a 2x2 grid
    s_c1 = [Paragraph("78.4%", style_stat_num), Paragraph("CART ABANDONMENT", style_stat_lbl), Paragraph("Students cancel orders because fees exceed 30% of cart value.", style_stat_desc)]
    s_c2 = [Paragraph("18.4 min", style_stat_num), Paragraph("GATE IDLE TIME", style_stat_lbl), Paragraph("Average time delivery partners spend waiting at hostel security gates.", style_stat_desc)]
    s_c3 = [Paragraph("84.1%", style_stat_num_grn), Paragraph("BATCH ACCEPTANCE", style_stat_lbl), Paragraph("Students enthusiastically prefer 30-min drops if delivery is ₹0–₹9.", style_stat_desc)]
    s_c4 = [Paragraph("9.2%", style_stat_num), Paragraph("DINEOUT AWARENESS", style_stat_lbl), Paragraph("Only 9% of college diners have used Dineout (massive untapped headroom).", style_stat_desc)]

    stats_grid = Table([
        [s_c1, s_c2],
        [s_c3, s_c4]
    ], colWidths=[2.75 * inch, 2.75 * inch], rowHeights=[1.6 * inch, 1.6 * inch])
    stats_grid.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_SUB_CARD),
        ('BOX', (0,0), (0,0), 1, C_BORDER),
        ('BOX', (1,0), (1,0), 1, C_BORDER),
        ('BOX', (0,1), (0,1), 1, C_BORDER),
        ('BOX', (1,1), (1,1), 1, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 10),
    ]))

    col2_content = [
        Paragraph("PRIMARY RESEARCH PROOF (N=240 STUDENTS + 18 RIDERS)", style_card_head),
        stats_grid,
        Spacer(1, 6),
        Paragraph("<font color='#FC8019'><b>Key Validation Takeaway:</b></font> Students have immense craving frequency but lack an ordering model engineered for low AOV and campus gate geography.", style_body)
    ]
    col2_table = Table([[col2_content]], colWidths=[5.9 * inch])
    col2_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_CARD_BG),
        ('BOX', (0,0), (-1,-1), 1, C_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
    ]))

    s1_main = Table([[col1_table, col2_table]], colWidths=[6.0 * inch, 6.0 * inch])
    s1_main.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(s1_main)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 2: PROPOSED SOLUTION
    # ==========================================
    story.extend(slide_header(2, "Proposed Solution: Swiggy CampusHub", "Unified Student-Verified Micro-Experience Combining Batch Delivery & Social Dining"))

    p1_content = [
        Paragraph("ONLINE DELIVERY", style_tag),
        Paragraph("Swiggy Campus Drop", style_card_head_white),
        Paragraph("<b>• Geofenced Campus Pods:</b> Designated pickup hubs (e.g. Gate 1 Security Pod, Hostel 4 Canopy).", style_body),
        Paragraph("<b>• 30-Min Drop Windows:</b> Scheduled waves (Lunch: 1:15 PM; Midnight: 11:30 PM, 12:30 AM, 1:30 AM).", style_body),
        Paragraph("<b>• Live Squad Pools:</b> When 3+ students order from the same restaurant cluster, delivery drops to ₹0 / ₹9.", style_body),
        Paragraph("<b>• Zero Rider Waiting:</b> Tamper-sealed hot-bags dropped in under 3 mins with 4-digit student pickup OTPs.", style_body),
        Spacer(1, 10),
        Paragraph("<font color='#10B981'><b>Outcome: 1 Rider Delivers 6 to 10 Batched Orders</b></font>", style_body_bold)
    ]
    p1_table = Table([[p1_content]], colWidths=[3.85 * inch])
    p1_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_CARD_BG),
        ('BOX', (0,0), (-1,-1), 1, C_ORANGE),
        ('PADDING', (0,0), (-1,-1), 12),
    ]))

    p2_content = [
        Paragraph("OFFLINE DINING", style_tag),
        Paragraph("Dineout Tablemates", style_card_head_white),
        Paragraph("<b>• Unified Table QR:</b> Scan 1 QR at campus addas to initiate a live multi-user shared table session.", style_body),
        Paragraph("<b>• Synchronized Cart:</b> Everyone browses and adds dishes from their own phones simultaneously.", style_body),
        Paragraph("<b>• 1-Tap UPI Split:</b> Swiggy auto-calculates item-wise or equal shares and requests UPI payments directly.", style_body),
        Paragraph("<b>• Express Lunch:</b> Order 15 mins prior to lecture end; food ready on arrival (skip 25-min queues).", style_body),
        Spacer(1, 10),
        Paragraph("<font color='#F43F5E'><b>Outcome: Zero Manual Math & Zero Unpaid Debts</b></font>", style_body_bold)
    ]
    p2_table = Table([[p2_content]], colWidths=[3.85 * inch])
    p2_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_CARD_BG),
        ('BOX', (0,0), (-1,-1), 1, C_ROSE),
        ('PADDING', (0,0), (-1,-1), 12),
    ]))

    p3_content = [
        Paragraph("TECH & AI STACK", style_tag),
        Paragraph("Swiggy MCP AI Hub", style_card_head_white),
        Paragraph("<b>• Model Context Protocol:</b> Direct AI tool integration connecting LLMs to core Swiggy backend services.", style_body),
        Paragraph("<b>• Core Tools:</b> <code>get_campus_pools</code>, <code>join_squad_order</code>, <code>calculate_table_split</code>.", style_body),
        Paragraph("<b>• Natural Language:</b> 'Find 3 wingmates ordering midnight rolls' or 'Meals under ₹150'.", style_body),
        Paragraph("<b>• Dynamic Routing:</b> Algorithm clusters orders by kitchen cluster and campus drop pod.", style_body),
        Spacer(1, 10),
        Paragraph("<font color='#A855F7'><b>Outcome: Conversational Group Commerce</b></font>", style_body_bold)
    ]
    p3_table = Table([[p3_content]], colWidths=[3.85 * inch])
    p3_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_CARD_BG),
        ('BOX', (0,0), (-1,-1), 1, C_PURPLE),
        ('PADDING', (0,0), (-1,-1), 12),
    ]))

    s2_main = Table([[p1_table, p2_table, p3_table]], colWidths=[4.0 * inch, 4.0 * inch, 4.0 * inch])
    s2_main.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(s2_main)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 3: USER JOURNEY & ECOSYSTEM
    # ==========================================
    story.extend(slide_header(3, "User Journey & Multi-Stakeholder Ecosystem Value", "Transforming Friction into Value for Students, Delivery Partners, and Restaurants"))

    # Top Flow Step Bar
    flow_cells = [
        [Paragraph("<b>1. DISCOVER</b>", style_card_head), Paragraph("Campus Mode & active pools", style_body)],
        [Paragraph("<b>2. SQUAD POOL</b>", style_card_head), Paragraph("Join wing batch / Table QR", style_body)],
        [Paragraph("<b>3. KITCHEN PREP</b>", style_card_head), Paragraph("Concurrent batch cooking", style_body)],
        [Paragraph("<b>4. RAPID DROP</b>", style_card_head), Paragraph("3-min Pod drop via OTP", style_body)]
    ]
    flow_table = Table([[c[0] for c in flow_cells], [c[1] for c in flow_cells]], colWidths=[2.95 * inch]*4)
    flow_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_SUB_CARD),
        ('BOX', (0,0), (-1,-1), 1, C_BORDER),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(flow_table)
    story.append(Spacer(1, 14))

    # 3 Stakeholder Cards
    st1 = [
        Paragraph("STUDENT VALUE", style_card_head_green),
        Paragraph("<b>• No Delivery Fee Tax:</b> Small ₹140 orders are no longer penalized with ₹50 fees.", style_body),
        Paragraph("<b>• Zero Gate Hassle:</b> Predictable 30-min pickup windows at designated Gate Pods.", style_body),
        Paragraph("<b>• Dineout Social Split:</b> Zero debt tracking or awkward GPay calculations after dining.", style_body)
    ]
    st1_tbl = Table([[st1]], colWidths=[3.85 * inch])
    st1_tbl.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), C_CARD_BG), ('BOX', (0,0), (-1,-1), 1, C_BORDER), ('PADDING', (0,0), (-1,-1), 12)]))

    st2 = [
        Paragraph("DELIVERY PARTNER VALUE", style_card_head_yellow),
        Paragraph("<b>• Zero Gate Waiting:</b> Drops 6–10 orders in 3 minutes instead of waiting 18+ mins.", style_body),
        Paragraph("<b>• Higher Payout per Trip:</b> Earns ₹120–₹160 per batched drop vs ₹35 for a single order.", style_body),
        Paragraph("<b>• Shift Productivity:</b> Completes 3x more deliveries during peak 10 PM – 2 AM shifts.", style_body)
    ]
    st2_tbl = Table([[st2]], colWidths=[3.85 * inch])
    st2_tbl.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), C_CARD_BG), ('BOX', (0,0), (-1,-1), 1, C_BORDER), ('PADDING', (0,0), (-1,-1), 12)]))

    st3 = [
        Paragraph("RESTAURANT PARTNER VALUE", style_card_head),
        Paragraph("<b>• Predictable Batching:</b> Prepares 10 rolls / 15 biryanis simultaneously during rush.", style_body),
        Paragraph("<b>• High Student Footfall:</b> Captures off-campus lunchtime dine-in with pre-order queue skips.", style_body),
        Paragraph("<b>• Reduced Spoilage:</b> Pre-scheduled drop windows smooth kitchen demand spikes.", style_body)
    ]
    st3_tbl = Table([[st3]], colWidths=[3.85 * inch])
    st3_tbl.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), C_CARD_BG), ('BOX', (0,0), (-1,-1), 1, C_BORDER), ('PADDING', (0,0), (-1,-1), 12)]))

    s3_stakeholders = Table([[st1_tbl, st2_tbl, st3_tbl]], colWidths=[4.0 * inch, 4.0 * inch, 4.0 * inch])
    s3_stakeholders.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('PADDING', (0,0), (-1,-1), 0)]))
    story.append(s3_stakeholders)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 4: BUSINESS IMPACT & UNIT ECONOMICS
    # ==========================================
    story.extend(slide_header(4, "Business Impact & Unit Economics Model", "Turning Loss-Making Student Orders into High-Frequency, Profitable Density Flywheels"))

    tbl_rows = [
        [Paragraph("<b>METRIC (PER ORDER)</b>", style_table_head), Paragraph("<b>STANDALONE ORDER</b>", style_table_head), Paragraph("<b>SWIGGY BATCH (X6)</b>", style_table_head), Paragraph("<b>ECOSYSTEM IMPACT</b>", style_table_head)],
        [Paragraph("Average Order Value (AOV)", style_table_cell_bold), Paragraph("₹160.00", style_table_cell), Paragraph("₹160.00 (₹960 Batch)", style_table_cell_bold), Paragraph("<b>+500% Batch AOV</b>", style_table_cell_grn)],
        [Paragraph("Swiggy Delivery Cost", style_table_cell_bold), Paragraph("₹52.00", style_table_cell), Paragraph("₹14.16 (₹85/batch)", style_table_cell_grn), Paragraph("<b>-73% Delivery Cost</b>", style_table_cell_grn)],
        [Paragraph("Delivery Fee to Student", style_table_cell_bold), Paragraph("₹45.00", style_table_cell), Paragraph("₹0.00 – ₹9.00", style_table_cell_bold), Paragraph("<b>Friction Eliminated</b>", style_table_cell_grn)],
        [Paragraph("Platform & Handling Fee", style_table_cell_bold), Paragraph("₹4.00", style_table_cell), Paragraph("₹4.00", style_table_cell), Paragraph("Maintained", style_table_cell)],
        [Paragraph("Rider Gate Waiting Time", style_table_cell_bold), Paragraph("18.4 mins", style_table_cell), Paragraph("2.5 mins", style_table_cell_grn), Paragraph("<b>-86% Gate Idle Time</b>", style_table_cell_grn)],
        [Paragraph("<b>Net Contribution Margin</b>", style_table_cell_bold), Paragraph("<font color='#F43F5E'><b>-₹8.20 (Loss)</b></font>", style_table_cell), Paragraph("<b>+₹18.60 (Profit)</b>", style_table_cell_grn), Paragraph("<b>+₹26.80 Turnaround</b>", style_table_cell_grn)]
    ]
    u_table = Table(tbl_rows, colWidths=[2.2 * inch, 1.7 * inch, 1.9 * inch, 1.8 * inch], rowHeights=[0.42 * inch]*7)
    u_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), C_SUB_CARD),
        ('BACKGROUND', (0,1), (-1,-2), C_CARD_BG),
        ('BACKGROUND', (0,-1), (-1,-1), colors.HexColor("#1A2E24")),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))

    growth_content = [
        Paragraph("ANNUALIZED GROWTH LEVERS", style_card_head),
        Paragraph("<b>• 4.5x Order Frequency:</b> Verified students increase orders from 1.8x to 4.5x/month due to the elimination of delivery fee barriers.", style_body),
        Paragraph("<b>• ₹480 Cr+ Annual GMV:</b> Capturing 25% of India's 40M college students with an incremental 3 orders/month unlocks massive scale.", style_body),
        Paragraph("<b>• Dineout Youth Stickiness:</b> Triples offline dining transactions, converting students into lifelong corporate Dineout users.", style_body),
        Paragraph("<b>• Swiggy One Lite Campus:</b> ₹49/quarter student subscription drives sticky retention and Instamart crossover purchases.", style_body)
    ]
    growth_tbl = Table([[growth_content]], colWidths=[4.1 * inch])
    growth_tbl.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), C_CARD_BG), ('BOX', (0,0), (-1,-1), 1, C_BORDER), ('PADDING', (0,0), (-1,-1), 12)]))

    s4_main = Table([[u_table, growth_tbl]], colWidths=[7.8 * inch, 4.2 * inch])
    s4_main.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('PADDING', (0,0), (-1,-1), 0)]))
    story.append(s4_main)
    story.append(PageBreak())

    # ==========================================
    # SLIDE 5: EXECUTION PLAN & ROADMAP
    # ==========================================
    story.extend(slide_header(5, "Execution Plan, Pilot Roadmap & Risk Mitigation", "Agile 90-Day University Cluster Pilot to Scalable Pan-India Campus Rollout"))

    road_content = [
        Paragraph("90-DAY PILOT TO PAN-INDIA SCALE", style_card_head),
        Paragraph("<b>Phase 1 (Months 1–3): 5-University Pilot</b><br/>Deploy at Manipal, BITS Pilani, IIT Delhi, DU North, and VIT Vellore. Establish 2 Gate Pods per campus and onboard top 20 student food partners. Validate batch density.", style_body),
        Paragraph("<b>Phase 2 (Months 4–6): 40 University Hubs</b><br/>Scale across top education towns. Deploy automated OTP pickup lockers. Expand Dineout Tablemates to 250+ campus-adjacent eateries.", style_body),
        Paragraph("<b>Phase 3 (Months 7–12): Pan-India Scale (300+ Campuses)</b><br/>Roll out nationally to Tier-1/2 education clusters. Launch Swiggy Campus Ambassador network and AI meal budgeting subscriptions.", style_body)
    ]
    road_tbl = Table([[road_content]], colWidths=[5.9 * inch])
    road_tbl.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), C_CARD_BG), ('BOX', (0,0), (-1,-1), 1, C_BORDER), ('PADDING', (0,0), (-1,-1), 12)]))

    risk_content = [
        Paragraph("RISK MITIGATION & NORTH STAR METRICS", style_card_head),
        Paragraph("<b>• Risk: Order Mix-ups at Busy Gate Pods</b><br/>Mitigation: Tamper-sealed bags with large student name labels & 4-digit color-coded OTP pickup verification.", style_body),
        Paragraph("<b>• Risk: Food Cooling in Multi-Drop Bags</b><br/>Mitigation: Multi-compartment insulated thermal hot-bags issued to campus drop riders with strict 15-min drop radiuses.", style_body),
        Spacer(1, 4),
        Paragraph("<font color='#10B981'><b>NORTH STAR KPIS:</b></font>", style_card_head_green),
        Paragraph("<b>1. Drop Batch Density:</b> Target ≥ 5.2 orders per campus drop run.<br/><b>2. Delivery Cost / Order:</b> Target ≤ ₹16.00 across all verified campus geofenced orders.<br/><b>3. Tablemates Penetration:</b> Target 35%+ of student offline group dining settled via Swiggy Tablemates.", style_body)
    ]
    risk_tbl = Table([[risk_content]], colWidths=[5.9 * inch])
    risk_tbl.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), C_CARD_BG), ('BOX', (0,0), (-1,-1), 1, C_BORDER), ('PADDING', (0,0), (-1,-1), 12)]))

    s5_main = Table([[road_tbl, risk_tbl]], colWidths=[6.0 * inch, 6.0 * inch])
    s5_main.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('PADDING', (0,0), (-1,-1), 0)]))
    story.append(s5_main)

    def draw_background(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(C_DARK_BG)
        canvas.rect(0, 0, width, height, stroke=0, fill=1)
        canvas.restoreState()

    doc.build(story, onFirstPage=draw_background, onLaterPages=draw_background)
    print(f"SUCCESS: Generated PDF at {pdf_path}")

if __name__ == "__main__":
    build_pdf()
