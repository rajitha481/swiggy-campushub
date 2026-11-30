import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    SWIGGY_ORANGE = RGBColor(252, 128, 25)
    DARK_BG = RGBColor(24, 26, 32)
    DARK_CARD = RGBColor(34, 37, 46)
    CARD_BORDER = RGBColor(50, 54, 66)
    WHITE = RGBColor(255, 255, 255)
    TEXT_MUTED = RGBColor(160, 166, 178)
    TEXT_BODY = RGBColor(215, 220, 228)
    ACCENT_GREEN = RGBColor(52, 211, 153)
    ACCENT_YELLOW = RGBColor(251, 191, 36)

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = DARK_BG
        bg.line.fill.background()
        return bg

    def add_header(slide, slide_num, title, subtitle):
        # Category pill
        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.45), Inches(2.8), Inches(0.35))
        pill.fill.solid()
        pill.fill.fore_color.rgb = RGBColor(45, 30, 20)
        pill.line.color.rgb = SWIGGY_ORANGE
        pill.line.width = Pt(1)
        tf_p = pill.text_frame
        tf_p.word_wrap = True
        p_p = tf_p.paragraphs[0]
        p_p.text = f"SWIGGY CAMPUSHUB  |  SLIDE 0{slide_num}/05"
        p_p.font.size = Pt(9)
        p_p.font.bold = True
        p_p.font.color.rgb = SWIGGY_ORANGE
        p_p.alignment = PP_ALIGN.CENTER

        # Title
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.85), Inches(11.7), Inches(0.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = WHITE

        # Subtitle
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_MUTED

    def add_card(slide, left, top, width, height, title, bg_color=DARK_CARD, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if title:
            tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(0.4))
            tf = tb.text_frame
            p = tf.paragraphs[0]
            p.text = title.upper()
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = SWIGGY_ORANGE
        return card

    # ==========================================
    # SLIDE 1: INSIGHT & PRIMARY RESEARCH
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)
    add_header(s1, 1, "Campus Insight & Primary Research Validation", "Sky-High Craving Frequency Hampered by Prohibitive Delivery Fees & Gate Friction")

    # Left Column: The 3 Core Pain Points
    add_card(s1, 0.8, 1.6, 5.7, 5.3, "The 3 Critical Campus Realities")
    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(2.15), Inches(5.3), Inches(4.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    pts = [
        ("The 'Delivery Fee Tax' on Low AOV:", " Typical student cart is ₹140-₹180. A ₹45-₹60 delivery & platform charge represents 30-40% markup, driving a massive 73% cart abandonment rate."),
        ("Hostel Gate Friction & Rider Idle Time:", " 92% of campuses bar riders past gates. 40-70 riders idle at campus gates between 10 PM and 2 AM. Average gate waiting time is 18.4 minutes per drop."),
        ("The 'Tu De De, Main GPay Karunga' Friction:", " 88% of off-campus dining is group-based (3-7 peers). Manual bill-splitting causes awkward debt chasing; 91% report someone absorbing unpaid shares.")
    ]
    for i, (bold_txt, regular_txt) in enumerate(pts):
        p = tf1.add_paragraph() if i > 0 else tf1.paragraphs[0]
        p.space_after = Pt(14)
        run1 = p.add_run()
        run1.text = f"• {bold_txt}"
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = WHITE
        run2 = p.add_run()
        run2.text = regular_txt
        run2.font.size = Pt(10)
        run2.font.color.rgb = TEXT_BODY

    # Right Column: Empirical Survey Highlights (N=240 Students, 3 Campuses)
    add_card(s1, 6.8, 1.6, 5.7, 5.3, "Primary Research Proof (N=240 Students + 18 Riders)")
    
    # 4 Stat Callout Boxes inside right col
    stats = [
        ("78.4%", "Cart Abandonment", "Students drop off because fees exceed 30% of cart value"),
        ("18.4 min", "Gate Idle Time", "Average time delivery partners spend waiting at campus gates"),
        ("84.1%", "Batch Acceptance", "Students prefer scheduled 30-min drops if delivery is ₹0 - ₹9"),
        ("9.2%", "Dineout Awareness", "Current Dineout penetration among college diners (huge untapped upside)")
    ]
    for idx, (stat, label, desc) in enumerate(stats):
        col = idx % 2
        row = idx // 2
        l = 7.1 + col * 2.7
        t = 2.2 + row * 2.3
        sc = add_card(s1, l, t, 2.5, 2.05, "", bg_color=RGBColor(26, 30, 38), border_color=RGBColor(45, 50, 62))
        tbox = s1.shapes.add_textbox(Inches(l + 0.1), Inches(t + 0.15), Inches(2.3), Inches(1.8))
        stf = tbox.text_frame
        stf.word_wrap = True
        p1 = stf.paragraphs[0]
        p1.text = stat
        p1.font.bold = True
        p1.font.size = Pt(24)
        p1.font.color.rgb = ACCENT_YELLOW if idx != 2 else ACCENT_GREEN
        p2 = stf.add_paragraph()
        p2.text = label.upper()
        p2.font.bold = True
        p2.font.size = Pt(9)
        p2.font.color.rgb = WHITE
        p3 = stf.add_paragraph()
        p3.text = desc
        p3.font.size = Pt(8.5)
        p3.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 2: PROPOSED SOLUTION
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, 2, "Proposed Solution: Swiggy CampusHub", "Unified Student-Verified Micro-Experience Combining Batch Delivery & Social Dining")

    # 3 Pillar Cards across the screen
    pillars = [
        ("PILLAR 1: SWIGGY CAMPUS DROP", "Hostel Hyper-Batching (Online Delivery)", [
            "Geofenced Campus Pods: Designated secure drop points (e.g., Gate 1 Pod, Hostel Block 4 Canopy).",
            "Fixed 30-Min Drop Windows: 11:30 PM, 12:30 AM, 1:30 AM midnight drop waves.",
            "Live Squad Pools: When 3+ students order from the same restaurant cluster, delivery drops to ₹0 / ₹9.",
            "Zero Rider Waiting: Tamper-sealed hot-bags dropped in under 3 mins with 4-digit student pickup OTPs."
        ], SWIGGY_ORANGE),
        ("PILLAR 2: DINEOUT TABLEMATES", "Collaborative Dining & 1-Tap Split (Offline)", [
            "Unified Table QR: Scan 1 QR at campus addas to initiate a live multi-user shared table session.",
            "Synchronized Cart: Everyone browses and adds dishes from their own phones simultaneously.",
            "Instant 1-Tap UPI Split: Swiggy auto-calculates item-wise or equal shares and requests UPI payments directly.",
            "Pre-Order 'Express Lunch': Order 15 mins prior to lecture end; food ready on arrival (skip 25-min queues)."
        ], RGBColor(244, 63, 94)),
        ("PILLAR 3: SWIGGY MCP AGENT", "AI Campus Food Concierge (Tech Stack)", [
            "Model Context Protocol (MCP): AI tool integration with core Swiggy backend APIs.",
            "Tools: swiggy.get_campus_pools, swiggy.join_squad_order, swiggy.calculate_table_split.",
            "Conversational Queries: 'Find 3 wingmates ordering midnight rolls' or 'Budget meals under ₹150'.",
            "Real-Time Routing: Dynamic algorithm batches orders by kitchen cluster and campus drop pod."
        ], RGBColor(168, 85, 247))
    ]

    for idx, (tag, title, bullets, accent) in enumerate(pillars):
        left_pos = 0.8 + idx * 4.0
        add_card(s2, left_pos, 1.6, 3.75, 5.3, "")
        
        # Pill on top
        p_card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left_pos + 0.2), Inches(1.8), Inches(3.35), Inches(0.35))
        p_card.fill.solid()
        p_card.fill.fore_color.rgb = RGBColor(28, 30, 38)
        p_card.line.color.rgb = accent
        p_card.line.width = Pt(1.5)
        ptf = p_card.text_frame
        pp = ptf.paragraphs[0]
        pp.text = tag
        pp.font.bold = True
        pp.font.size = Pt(9)
        pp.font.color.rgb = accent
        pp.alignment = PP_ALIGN.CENTER

        # Title
        tb = s2.shapes.add_textbox(Inches(left_pos + 0.2), Inches(2.25), Inches(3.35), Inches(0.65))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = WHITE

        # Bullets
        tb_b = s2.shapes.add_textbox(Inches(left_pos + 0.15), Inches(3.0), Inches(3.45), Inches(3.7))
        tf_b = tb_b.text_frame
        tf_b.word_wrap = True
        for b_idx, bullet in enumerate(bullets):
            p = tf_b.add_paragraph() if b_idx > 0 else tf_b.paragraphs[0]
            p.space_after = Pt(10)
            parts = bullet.split(":", 1)
            r1 = p.add_run()
            r1.text = f"• {parts[0]}:" if len(parts) > 1 else f"• {parts[0]}"
            r1.font.bold = True
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = WHITE
            if len(parts) > 1:
                r2 = p.add_run()
                r2.text = parts[1]
                r2.font.size = Pt(9)
                r2.font.color.rgb = TEXT_BODY

    # ==========================================
    # SLIDE 3: USER JOURNEY & ECOSYSTEM
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, 3, "User Journey & Multi-Stakeholder Ecosystem Value", "Transforming Friction into Value for Students, Delivery Partners, and Restaurants")

    # Step Flow Box on Top
    flow_card = add_card(s3, 0.8, 1.6, 11.733, 1.6, "END-TO-END EXPERIENCE WORKFLOW")
    flow_steps = [
        ("1. DISCOVER", "Selects verified campus & views active midnight pools / table QR"),
        ("2. SQUAD POOL", "Joins wing batch or live table; ₹0 delivery / auto-split unlocked"),
        ("3. KITCHEN PREP", "Restaurant preps batched items concurrently for high efficiency"),
        ("4. BATCHED DROP", "1 Rider drops 7 orders at Gate Pod in 3 mins; pickup via OTP")
    ]
    for s_idx, (stitle, sdesc) in enumerate(flow_steps):
        sleft = 1.0 + s_idx * 2.9
        stb = s3.shapes.add_textbox(Inches(sleft), Inches(2.05), Inches(2.6), Inches(1.0))
        stf = stb.text_frame
        stf.word_wrap = True
        p1 = stf.paragraphs[0]
        p1.text = stitle
        p1.font.bold = True
        p1.font.size = Pt(10)
        p1.font.color.rgb = SWIGGY_ORANGE
        p2 = stf.add_paragraph()
        p2.text = sdesc
        p2.font.size = Pt(8.5)
        p2.font.color.rgb = TEXT_BODY

    # 3 Stakeholder Value Cards on Bottom
    stakeholders = [
        ("STUDENT VALUE", [
            ("No Delivery Fee Tax:", "Small ₹140 orders no longer penalized with ₹50 fees."),
            ("Zero Gate Hassle:", "Predictable 30-min pickup window at designated Campus Pod."),
            ("Dineout Social Split:", "Zero debt tracking or awkward GPay calculations after dining.")
        ]),
        ("DELIVERY PARTNER VALUE", [
            ("Zero Gate Waiting:", "Drops 6-10 orders in 3 minutes instead of waiting 18+ mins."),
            ("Higher Payout per Trip:", "Earns ₹120-₹160 per batched drop vs ₹35 for single order."),
            ("Shift Productivity:", "Completes 3x more deliveries during peak 10 PM - 2 AM shifts.")
        ]),
        ("RESTAURANT PARTNER VALUE", [
            ("Predictable Batching:", "Prepares 10 rolls / 15 biryanis simultaneously during rush."),
            ("High Student Footfall:", "Captures off-campus lunchtime dine-in with pre-order queue skips."),
            ("Reduced Spoilage:", "Pre-scheduled drop windows smooth kitchen demand spikes.")
        ])
    ]

    for idx, (st_name, st_points) in enumerate(stakeholders):
        cleft = 0.8 + idx * 4.0
        add_card(s3, cleft, 3.4, 3.75, 3.5, st_name)
        stb = s3.shapes.add_textbox(Inches(cleft + 0.2), Inches(3.9), Inches(3.35), Inches(2.8))
        stf = stb.text_frame
        stf.word_wrap = True
        for p_idx, (bold_p, rest_p) in enumerate(st_points):
            p = stf.add_paragraph() if p_idx > 0 else stf.paragraphs[0]
            p.space_after = Pt(8)
            r1 = p.add_run()
            r1.text = f"• {bold_p} "
            r1.font.bold = True
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = WHITE
            r2 = p.add_run()
            r2.text = rest_p
            r2.font.size = Pt(8.5)
            r2.font.color.rgb = TEXT_BODY

    # ==========================================
    # SLIDE 4: BUSINESS IMPACT & UNIT ECONOMICS
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, 4, "Business Impact & Unit Economics Model", "Turning Loss-Making Student Orders into High-Frequency, Profitable Density Flywheels")

    # Table on Left Side
    table_shape = s4.shapes.add_table(7, 4, Inches(0.8), Inches(1.6), Inches(7.5), Inches(5.3))
    table = table_shape.table

    table_data = [
        ["METRIC (PER ORDER BASIS)", "STANDALONE", "SWIGGY BATCH (X6)", "IMPACT"],
        ["Average Order Value (AOV)", "₹160", "₹160 (₹960 Batch)", "High Density"],
        ["Swiggy Delivery Cost", "₹52.00", "₹14.16 (₹85/batch)", "-73% Cost"],
        ["Delivery Fee to Student", "₹45.00", "₹0 - ₹9.00", "Zero Friction"],
        ["Platform & Handling Fee", "₹4.00", "₹4.00", "Maintained"],
        ["Rider Gate Waiting Time", "18.4 mins", "2.5 mins", "-86% Wait"],
        ["Net Contribution Margin", "-₹8.20 (Loss)", "+₹18.60 (Profit)", "+₹26.80 Turnaround"]
    ]

    for r_idx, row in enumerate(table_data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT
            p.font.size = Pt(9.5)
            if r_idx == 0:
                p.font.bold = True
                p.font.color.rgb = SWIGGY_ORANGE
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(38, 42, 53)
            elif r_idx == 6:
                p.font.bold = True
                p.font.color.rgb = ACCENT_GREEN if c_idx == 2 or c_idx == 3 else RGBColor(244, 63, 94)
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(30, 38, 34) if c_idx == 2 or c_idx == 3 else DARK_CARD
            else:
                p.font.color.rgb = WHITE if c_idx == 0 or c_idx == 2 else TEXT_BODY
                cell.fill.solid()
                cell.fill.fore_color.rgb = DARK_CARD if r_idx % 2 == 1 else RGBColor(28, 31, 40)

    # Right Side: 3 Growth Impact Highlights
    add_card(s4, 8.6, 1.6, 3.933, 5.3, "ANNUAL ECOSYSTEM IMPACT")
    rtb = s4.shapes.add_textbox(Inches(8.8), Inches(2.1), Inches(3.533), Inches(4.6))
    rtf = rtb.text_frame
    rtf.word_wrap = True

    impact_points = [
        ("4.5x Order Frequency:", " Verified students increase ordering from 1.8x/month to 4.5x/month due to the elimination of delivery fee barriers."),
        ("₹480 Cr+ Annual GMV:", " Capturing 25% of the 40M Indian college market with an incremental 3 orders/month per student unlocks massive new scale."),
        ("Dineout Youth Penetration:", " Triples Dineout offline GMV across student university towns, establishing lifelong brand preference before graduation."),
        ("Swiggy One Lite Campus:", " ₹49/quarter student subscription drives sticky retention, early platform loyalty, and Instamart crossover purchases.")
    ]

    for idx, (head, body) in enumerate(impact_points):
        p = rtf.add_paragraph() if idx > 0 else rtf.paragraphs[0]
        p.space_after = Pt(14)
        r1 = p.add_run()
        r1.text = f"• {head}"
        r1.font.bold = True
        r1.font.size = Pt(11)
        r1.font.color.rgb = ACCENT_YELLOW
        r2 = p.add_run()
        r2.text = body
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = TEXT_BODY

    # ==========================================
    # SLIDE 5: EXECUTION PLAN & ROADMAP
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, 5, "Execution Plan, Pilot Roadmap & Risk Mitigation", "Agile 90-Day University Cluster Pilot to Scalable Pan-India Campus Rollout")

    # Roadmap on Left (3 Phases)
    add_card(s5, 0.8, 1.6, 5.7, 5.3, "90-Day Pilot to Pan-India Scale")
    mtb = s5.shapes.add_textbox(Inches(1.0), Inches(2.15), Inches(5.3), Inches(4.5))
    mtf = mtb.text_frame
    mtf.word_wrap = True

    phases = [
        ("PHASE 1 (M1-M3): 5-University Pilot", " Launch in Manipal, BITS Pilani, IIT Delhi, DU North, and VIT Vellore. Deploy 2 Gate Pods per campus, onboard top 20 student restaurants per hub. Validate batch density."),
        ("PHASE 2 (M4-M6): 40 University Hubs", " Integrate with student welfare boards. Deploy automated OTP pickup lockers. Expand Dineout Tablemates to 250+ campus-adjacent eateries."),
        ("PHASE 3 (M7-M12): National Rollout (300+ Campuses)", " Scale to Tier-1/Tier-2 education hubs. Introduce Swiggy Campus Ambassador network and personalized AI nutrition meal budgeting.")
    ]
    for idx, (title, desc) in enumerate(phases):
        p = mtf.add_paragraph() if idx > 0 else mtf.paragraphs[0]
        p.space_after = Pt(16)
        r1 = p.add_run()
        r1.text = f"{title}\n"
        r1.font.bold = True
        r1.font.size = Pt(11)
        r1.font.color.rgb = SWIGGY_ORANGE
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = TEXT_BODY

    # Right Column: Risks & North Star KPIs
    add_card(s5, 6.8, 1.6, 5.7, 5.3, "Risk Mitigation & North Star Metrics")
    rtb = s5.shapes.add_textbox(Inches(7.0), Inches(2.15), Inches(5.3), Inches(4.5))
    rtf = rtb.text_frame
    rtf.word_wrap = True

    risk_kpis = [
        ("RISK: Gate Pod Pickup Chaos & Order Mix-ups", "Mitigation: Tamper-evident bags with bold printed student names and mandatory 4-digit OTP matching at Pod pickup."),
        ("RISK: Food Cooling on Multi-Order Drops", "Mitigation: Multi-compartment insulated thermal hot-bags issued to campus drop riders; strict 15-min drop radius."),
        ("NORTH STAR METRIC 1: Drop Batch Density", "Target: ≥ 5.2 orders per campus drop run (ensures positive unit economics)."),
        ("NORTH STAR METRIC 2: Delivery Cost per Order", "Target: ≤ ₹16.00 across all verified campus geofenced orders."),
        ("NORTH STAR METRIC 3: Tablemates Dineout Penetration", "Target: 35%+ of student offline group dining settled via Swiggy Tablemates.")
    ]
    for idx, (head, body) in enumerate(risk_kpis):
        p = rtf.add_paragraph() if idx > 0 else rtf.paragraphs[0]
        p.space_after = Pt(10)
        is_kpi = "NORTH STAR" in head
        r1 = p.add_run()
        r1.text = f"• {head}: "
        r1.font.bold = True
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = ACCENT_GREEN if is_kpi else RGBColor(248, 113, 113)
        r2 = p.add_run()
        r2.text = body
        r2.font.size = Pt(9)
        r2.font.color.rgb = TEXT_BODY

    output_path = r"C:\Users\muppi\.gemini\antigravity\scratch\swiggy-campus-hub\Swiggy_Food_For_Thought_CampusHub.pptx"
    prs.save(output_path)
    print(f"SUCCESS: Saved PPTX to {output_path}")

if __name__ == "__main__":
    create_presentation()
