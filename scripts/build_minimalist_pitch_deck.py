import os
import shutil
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# -----------------------------------------------------------------------------
# BRAND DESIGN SYSTEM & COLOR TOKENS (Juan's Brand DNA)
# -----------------------------------------------------------------------------
COLOR_CANVAS_WHITE = RGBColor(255, 255, 255)
COLOR_CARD_BG = RGBColor(255, 255, 255)
COLOR_CARD_MUTED = RGBColor(248, 247, 245)      # Clean paper warm gray
COLOR_CARD_CODE = RGBColor(244, 243, 240)       # Monospace block background
COLOR_CARD_BORDER = RGBColor(218, 214, 206)     # Subtle clean hairline border
COLOR_DARK_BAR = RGBColor(24, 20, 17)           # #181411 signature dark

COLOR_TEXT_PRIMARY = RGBColor(24, 20, 17)       # #181411 deep charcoal
COLOR_TEXT_MUTED = RGBColor(85, 82, 79)         # #55524f readable gray
COLOR_TEXT_DIM = RGBColor(130, 126, 120)

COLOR_BRAND_ORANGE = RGBColor(255, 153, 0)      # #ff9900 Signature warm orange
COLOR_BRAND_ORANGE_TINT = RGBColor(255, 248, 238)
COLOR_BRAND_ORANGE_BORDER = RGBColor(255, 179, 64)

COLOR_EMERALD = RGBColor(4, 120, 87)            # #047857 Green success
COLOR_EMERALD_TINT = RGBColor(240, 253, 244)
COLOR_EMERALD_BORDER = RGBColor(167, 243, 208)

COLOR_ROSE = RGBColor(220, 38, 38)              # #dc2626 Red warning / error
COLOR_ROSE_TINT = RGBColor(254, 242, 242)
COLOR_ROSE_BORDER = RGBColor(254, 202, 202)

COLOR_BLUE = RGBColor(37, 99, 235)              # #2563eb Blue for Gemini / GCP
COLOR_BLUE_TINT = RGBColor(239, 246, 255)
COLOR_BLUE_BORDER = RGBColor(191, 219, 254)

COLOR_PURPLE = RGBColor(124, 58, 237)           # #7c3aed
COLOR_PURPLE_TINT = RGBColor(245, 243, 255)
COLOR_PURPLE_BORDER = RGBColor(221, 214, 254)

FONT_HEADING = "Roboto"
FONT_BODY = "DM Sans"
FONT_MONO = "Consolas"

# Asset Paths
TOP_BANNER_PATH = "extracted_slide_assets/s2_img0_image.png"
BOTTOM_BAR_PATH = "extracted_slide_assets/s3_img0_image.png"
COVER_TOP_BANNER_PATH = "extracted_slide_assets/s1_img1_image.png"
COVER_BOTTOM_BAR_PATH = "extracted_slide_assets/s1_img2_image.png"
CLOSING_SLIDE_PATH = "extracted_slide_assets/s14_img1_image.png"
CAPTURE_A_PATH = "extracted_slide_assets/s10_capture_a.png"
CAPTURE_B_PATH = "extracted_slide_assets/s10_capture_b.png"

TARGET_OUTPUT_PATHS = [
    r"G:\My Drive\AI Builder Cup - 2026\NeuroProxy _ AI Builder Cup Pitch Deck.pptx",
    r"G:\My Drive\AI Builder Cup - 2026\Submission Template _ AI Builder Cup.pptx",
    r"C:\Users\juanb\Desktop\neuroproxy\NeuroProxy _ AI Builder Cup Pitch Deck.pptx",
]


# -----------------------------------------------------------------------------
# CORE PRIMITIVES & HELPERS
# -----------------------------------------------------------------------------
def set_shape_flat(shape, fill_color=COLOR_CARD_BG, line_color=COLOR_CARD_BORDER, line_width=1):
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_width)
    else:
        shape.line.fill.background()


def add_base_decorations(slide):
    if os.path.exists(TOP_BANNER_PATH):
        slide.shapes.add_picture(TOP_BANNER_PATH, Inches(0), Inches(0), width=Inches(10.0), height=Inches(0.55))
    if os.path.exists(BOTTOM_BAR_PATH):
        slide.shapes.add_picture(BOTTOM_BAR_PATH, Inches(0), Inches(5.565), width=Inches(10.0), height=Inches(0.06))


def add_run(paragraph, text="", bold=False, size=Pt(8.5), color=None, font_name=FONT_BODY, url=None):
    run = paragraph.add_run()
    run.text = text
    run.font.bold = bold
    run.font.size = size
    if color is not None:
        run.font.color.rgb = color
    run.font.name = font_name
    if url:
        run.hyperlink.address = url
    return run


def add_slide_header(slide, category_text, headline_text, badge_text=None):
    add_base_decorations(slide)

    tb = slide.shapes.add_textbox(Inches(0.45), Inches(0.64), Inches(9.10), Inches(0.48))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p = tf.paragraphs[0]
    p.space_after = Pt(2)

    add_run(p, category_text.upper() + "   |   ", bold=True, size=Pt(9.5), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)
    add_run(p, headline_text, bold=True, size=Pt(12.5), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

    if badge_text:
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.55), Inches(0.65), Inches(2.00), Inches(0.24))
        set_shape_flat(badge, fill_color=COLOR_CARD_MUTED, line_color=COLOR_CARD_BORDER, line_width=1)
        btf = badge.text_frame
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        btf.margin_left = btf.margin_top = btf.margin_right = btf.margin_bottom = 0
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        add_run(bp, badge_text, bold=True, size=Pt(7), color=COLOR_TEXT_MUTED, font_name=FONT_MONO)


def add_card(slide, left, top, width, height, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, border_width=1, top_accent=None, left_accent=None):
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    set_shape_flat(card, fill_color=bg_color, line_color=border_color, line_width=border_width)
    if top_accent:
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.045))
        set_shape_flat(bar, fill_color=top_accent, line_color=None)
    if left_accent:
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.055), Inches(height))
        set_shape_flat(bar, fill_color=left_accent, line_color=None)
    return card


def add_pill(slide, left, top, width, height, text, bg_color, text_color, font_size=7.5, font_bold=True, border_color=None):
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    set_shape_flat(pill, fill_color=bg_color, line_color=border_color, line_width=0.75 if border_color else 0)
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ptf.margin_left = ptf.margin_top = ptf.margin_right = ptf.margin_bottom = 0
    p = ptf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_run(p, text, bold=font_bold, size=Pt(font_size), color=text_color, font_name=FONT_MONO)
    return pill


def add_arrow_badge(slide, left, top, width, height, color=COLOR_TEXT_DIM, bidirectional=False):
    shape_type = MSO_SHAPE.LEFT_RIGHT_ARROW if bidirectional else MSO_SHAPE.RIGHT_ARROW
    arrow = slide.shapes.add_shape(shape_type, Inches(left + 0.03), Inches(top + 0.09), Inches(max(0.12, width - 0.06)), Inches(0.16))
    set_shape_flat(arrow, fill_color=color, line_color=None)
    return arrow


def format_cell(cell, text, bold=False, font_size=8.5, color=COLOR_TEXT_PRIMARY, font_name=FONT_BODY, bg_color=None, align=PP_ALIGN.LEFT):
    if bg_color:
        cell.fill.solid()
        cell.fill.fore_color.rgb = bg_color
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = cell.margin_right = Inches(0.08)
    cell.margin_top = cell.margin_bottom = Inches(0.05)
    p = cell.text_frame.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = font_name
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color


# -----------------------------------------------------------------------------
# SLIDE BUILDERS (1 - 14)
# -----------------------------------------------------------------------------

def build_slide_1(prs, layout):
    slide = prs.slides.add_slide(layout)
    if os.path.exists(COVER_TOP_BANNER_PATH):
        slide.shapes.add_picture(COVER_TOP_BANNER_PATH, Inches(0), Inches(0), width=Inches(10.0), height=Inches(2.48))
    if os.path.exists(COVER_BOTTOM_BAR_PATH):
        slide.shapes.add_picture(COVER_BOTTOM_BAR_PATH, Inches(0), Inches(5.565), width=Inches(10.0), height=Inches(0.06))

    add_pill(slide, 0.45, 2.60, 4.15, 0.24, "GOOGLE CLOUD AI BUILDER CUP 2026 • FUTURE OF WORK", COLOR_BRAND_ORANGE_TINT, COLOR_BRAND_ORANGE, 7.5, True, COLOR_BRAND_ORANGE_BORDER)
    add_pill(slide, 4.70, 2.60, 2.40, 0.24, "CHALLENGE TRACK: ENTERPRISE SRE", COLOR_BLUE_TINT, COLOR_BLUE, 7.5, True, COLOR_BLUE_BORDER)
    add_pill(slide, 7.20, 2.60, 2.35, 0.24, "● LIVE ON GOOGLE CLOUD RUN", COLOR_EMERALD_TINT, COLOR_EMERALD, 7.5, True, COLOR_EMERALD_BORDER)

    tb_title = slide.shapes.add_textbox(Inches(0.45), Inches(2.90), Inches(9.10), Inches(0.62))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
    p = tf_title.paragraphs[0]
    add_run(p, "NeuroProxy — Autonomous Self-Healing API Gateway", bold=True, size=Pt(18), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

    p_sub = tf_title.add_paragraph()
    p_sub.space_before = Pt(2)
    add_run(p_sub, "Sub-millisecond runtime payload adaptation powered by Google Gemini 3.8 Flash, deterministic value-conservation guardrails, and Google Cloud Run.", size=Pt(9.5), color=COLOR_TEXT_MUTED, font_name=FONT_BODY)

    # Left Card: Team Details
    add_card(slide, 0.45, 3.62, 4.40, 1.76, bg_color=COLOR_CARD_MUTED, border_color=COLOR_CARD_BORDER, top_accent=COLOR_BRAND_ORANGE)
    tb_left = slide.shapes.add_textbox(Inches(0.60), Inches(3.74), Inches(4.10), Inches(1.56))
    tf_l = tb_left.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_top = tf_l.margin_right = tf_l.margin_bottom = 0

    p = tf_l.paragraphs[0]
    add_run(p, "TEAM DETAILS & LIVE DEPLOYMENT\n", bold=True, size=Pt(9), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)

    p2 = tf_l.add_paragraph()
    p2.space_before = Pt(3)
    add_run(p2, "• Team Name: ", bold=True, size=Pt(8.5), color=COLOR_TEXT_PRIMARY)
    add_run(p2, "Zenith Systems\n", size=Pt(8.5), color=COLOR_TEXT_PRIMARY)

    add_run(p2, "• Team Leader: ", bold=True, size=Pt(8.5), color=COLOR_TEXT_PRIMARY)
    add_run(p2, "Juan Diego Bedoya (Lead Systems & AI Architect)\n", size=Pt(8.5), color=COLOR_TEXT_PRIMARY)

    add_run(p2, "• Team Members: ", bold=True, size=Pt(8.5), color=COLOR_TEXT_PRIMARY)
    add_run(p2, "Hitesh Dhawan, Nivedhitha A N\n", size=Pt(8.5), color=COLOR_TEXT_PRIMARY)

    add_run(p2, "• Cloud Run URL: ", bold=True, size=Pt(8), color=COLOR_BLUE)
    add_run(p2, "https://neuroproxy-juxh47uzdq-uc.a.run.app\n", size=Pt(8), color=COLOR_BLUE, font_name=FONT_MONO, url="https://neuroproxy-juxh47uzdq-uc.a.run.app")

    add_run(p2, "• GitHub Repo: ", bold=True, size=Pt(8), color=COLOR_TEXT_PRIMARY)
    add_run(p2, "https://github.com/Jotadebeese/neuroproxy", size=Pt(8), color=COLOR_TEXT_MUTED, font_name=FONT_MONO, url="https://github.com/Jotadebeese/neuroproxy")

    # Right Card: Problem Statement
    add_card(slide, 5.00, 3.62, 4.55, 1.76, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=COLOR_BLUE)
    tb_right = slide.shapes.add_textbox(Inches(5.15), Inches(3.74), Inches(4.25), Inches(1.56))
    tf_r = tb_right.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_top = tf_r.margin_right = tf_r.margin_bottom = 0

    p = tf_r.paragraphs[0]
    add_run(p, "PROBLEM STATEMENT & SOLUTION ARCHITECTURE\n", bold=True, size=Pt(9), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

    p2 = tf_r.add_paragraph()
    p2.space_before = Pt(3)
    add_run(p2, "• The Outage Problem: ", bold=True, size=Pt(8.5), color=COLOR_ROSE)
    add_run(p2, "External webhooks (Stripe, Shopify, SAP ERPs) silently rename keys or alter data types without notice. Downstream services crash with HTTP 400/422 errors, costing $5,600/min in downtime and paging SREs at 3:00 AM.\n", size=Pt(8), color=COLOR_TEXT_MUTED)

    add_run(p2, "• The Autonomous Solution: ", bold=True, size=Pt(8.5), color=COLOR_EMERALD)
    add_run(p2, "NeuroProxy intercepts rejections in-flight on Cloud Run, synthesizes AST patches via Gemini 3.8 Flash, proves 100% mathematical value conservation, and caches rules (<0.2ms) for $0 repeat LLM cost.", size=Pt(8), color=COLOR_TEXT_MUTED)


def build_slide_2(prs, layout):
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Brief About The Idea", "The Intelligent Travel Adapter for Enterprise APIs", "GO 1.23 • CLOUD RUN")

    # Top Hero Card with Left Accent Bar
    add_card(slide, 0.45, 1.20, 9.10, 1.05, bg_color=COLOR_CARD_MUTED, border_color=COLOR_CARD_BORDER, left_accent=COLOR_BRAND_ORANGE)
    tb_hero = slide.shapes.add_textbox(Inches(0.62), Inches(1.27), Inches(8.78), Inches(0.92))
    tf = tb_hero.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p = tf.paragraphs[0]
    add_run(p, "The Core Architectural Thesis — Why Enterprise APIs Need an 'Intelligent Travel Adapter'\n", bold=True, size=Pt(10), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)

    p2 = tf.add_paragraph()
    p2.space_before = Pt(2)
    add_run(p2, "When you travel internationally, your plug does not fit the wall socket. You do not rewire the hotel building — you insert a compact adapter. In modern microservices, third-party webhooks (Stripe, Adyen, SAP ERPs) unexpectedly mutate schemas, dropping critical revenue transactions. ", size=Pt(8.5), color=COLOR_TEXT_PRIMARY)
    add_run(p2, "NeuroProxy sits at the edge on Google Cloud Run: it catches the rejection in-flight, synthesizes a safe AST mapping via Gemini 3.8 Flash, verifies 100% scalar value conservation, and caches the rule for sub-millisecond execution.", bold=True, size=Pt(8.5), color=COLOR_TEXT_PRIMARY)

    # 4 Pillar Cards
    pillars = [
        ("1. Zero-Downtime 400 Interception", "+0.08ms Overhead",
         "Buffers request bodies in-flight at the reverse proxy edge. Healthy 2xx traffic passes untouched. Only when an upstream service rejects a payload with HTTP 400/409/422 does NeuroProxy hold the client socket and engage.",
         COLOR_BLUE, COLOR_BLUE_TINT),
        ("2. Bounded Multi-Turn Gemini Loop", "1–2 Agent Turns",
         "Synthesizes structural JSON remappings via Gemini 3.8 Flash in up to 2 cascading turns (resolving chained schema + AML compliance rules in a single HTTP request) using strict JSON Schema output enforcement.",
         COLOR_PURPLE, COLOR_PURPLE_TINT),
        ("3. 100% Value-Conservation Guardrail", "422 Safety Veto",
         "Deterministic Go verifier (verifyValueConservation) inspects every leaf value before replay. If an AI fix drops or fabricates a single number, boolean, or string, it triggers an immediate 422 SAFETY_VETO.",
         COLOR_EMERALD, COLOR_EMERALD_TINT),
        ("4. Self-Obsoleting Edge Cache (<0.2ms)", "$0 Repeat Cost",
         "Compiles validated structural fixes into a 2-tier cache (in-memory LRU + GCP Memorystore Redis) keyed by SHA-256 structural signature, and synthesizes ready-to-merge Go middleware & GitHub PR patches.",
         COLOR_BRAND_ORANGE, COLOR_BRAND_ORANGE_TINT)
    ]

    coords = [
        (0.45, 2.36, 4.45, 1.46),
        (5.10, 2.36, 4.45, 1.46),
        (0.45, 3.92, 4.45, 1.46),
        (5.10, 3.92, 4.45, 1.46),
    ]

    for (title, badge_txt, desc, accent_color, pill_bg), (l, t, w, h) in zip(pillars, coords):
        add_card(slide, l, t, w, h, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=accent_color)
        add_pill(slide, l + w - 1.35, t + 0.12, 1.22, 0.20, badge_txt, pill_bg, accent_color, 6.5, True)

        tb = slide.shapes.add_textbox(Inches(l + 0.14), Inches(t + 0.12), Inches(w - 1.55), Inches(0.28))
        tf_h = tb.text_frame
        tf_h.word_wrap = True
        tf_h.margin_left = tf_h.margin_top = 0
        add_run(tf_h.paragraphs[0], title, bold=True, size=Pt(9.5), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

        tb_b = slide.shapes.add_textbox(Inches(l + 0.14), Inches(t + 0.42), Inches(w - 0.28), Inches(h - 0.48))
        tf_c = tb_b.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
        add_run(tf_c.paragraphs[0], desc, size=Pt(8.2), color=COLOR_TEXT_MUTED)


def build_slide_3(prs, layout):
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Opportunities", "Differentiation, Problem Resolution & Unique Selling Propositions", "STRATEGIC MOAT")

    columns = [
        ("DIFFERENTIATION", "Why Traditional Gateways Fail",
         [("Passive Gateways (Kong, Envoy, Apigee):", "Route traffic and enforce static policies, but blindly return HTTP 400 back to callers when payloads mutate."),
          ("Static Schema Registries:", "Require both producer and consumer teams to coordinate deployments beforehand — impossible with external webhooks."),
          ("Unbounded LLM Wrappers:", "Risk hallucinating financial amounts or customer IDs. NeuroProxy restricts AI strictly to structural AST remapping.")],
         "Status Quo: Dropped Orders & 3 AM Pages",
         COLOR_ROSE, COLOR_ROSE_TINT),

        ("PROBLEM RESOLUTION", "How NeuroProxy Solves It In-Flight",
         [("Zero In-Flight Dropped Traffic:", "Intercepts HTTP 400/422 responses in-flight, repairs the JSON payload via Gemini 3.8 Flash, and delivers 200 OK within ~380ms."),
          ("Cascading Multi-Turn Repair:", "Resolves sequential microservice validators (Layer 1 Schema Check -> Layer 2 AML Compliance) via a bounded 2-turn agent loop."),
          ("Zero Engineering Emergency:", "Preserves revenue transactions inline without requiring webhook retries or waking up on-call SREs at 3:00 AM.")],
         "Outcome: 100% Autonomous Recovery",
         COLOR_BLUE, COLOR_BLUE_TINT),

        ("UNIQUE SELLING PROPOSITIONS", "Core Architectural USPs",
         [("Deterministic Safety Veto:", "Mathematical leaf-multiset verification guarantees 0% hallucinated or dropped business values (HTTP 422 Veto on violation)."),
          ("Pay-Once AI, Free Replay:", "Gemini 3.8 Flash runs once per novel schema drift; all subsequent identical drifts execute in <0.2ms from LRU/Redis at $0 cost."),
          ("Bridge to Permanent Code:", "1-click export of RFC 6902 JSON Patches and compilable Go HTTP middleware directly from the Mission Control UI.")],
         "Moat: Mathematical Safety + $0 Replay",
         COLOR_BRAND_ORANGE, COLOR_BRAND_ORANGE_TINT)
    ]

    col_w = 2.90
    col_gap = 0.20
    top_pos = 1.22
    card_h = 4.15

    for idx, (cat, title, items, footer_txt, accent, tint) in enumerate(columns):
        left_pos = 0.45 + idx * (col_w + col_gap)
        add_card(slide, left_pos, top_pos, col_w, card_h, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=accent)

        add_pill(slide, left_pos + 0.15, top_pos + 0.14, col_w - 0.30, 0.22, cat, tint, accent, 7.5, True)

        tb = slide.shapes.add_textbox(Inches(left_pos + 0.15), Inches(top_pos + 0.44), Inches(col_w - 0.30), Inches(card_h - 0.85))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p = tf.paragraphs[0]
        add_run(p, title, bold=True, size=Pt(10.5), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

        for h_text, b_text in items:
            p_item = tf.add_paragraph()
            p_item.space_before = Pt(7)
            add_run(p_item, "• " + h_text + "\n", bold=True, size=Pt(8.2), color=COLOR_TEXT_PRIMARY)
            add_run(p_item, b_text, size=Pt(7.8), color=COLOR_TEXT_MUTED)

        add_pill(slide, left_pos + 0.15, top_pos + card_h - 0.32, col_w - 0.30, 0.22, footer_txt, COLOR_CARD_MUTED, accent, 7, True, COLOR_CARD_BORDER)


def build_slide_4(prs, layout):
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "List of Features Offered", "8 Production-Grade Capabilities Built & Verified", "100% PRODUCTION VERIFIED")

    features = [
        ("01", "Transparent 400 Interception", "Zero-latency pass-through for healthy 2xx traffic (+0.08ms). Automatic request buffering & error extraction on HTTP 4xx rejections.", "net/http • Zero-Copy Pass", COLOR_BLUE),
        ("02", "2-Turn Cascading AI Synthesis", "Gemini 3.8 Flash repairs chained multi-stage validation errors in a single client request using strict JSON Schema output mode.", "Gemini 3.8 • Turn 1 -> Turn 2", COLOR_PURPLE),
        ("03", "100% Value-Conservation Guard", "Deterministic leaf-value multiset check blocks any AI repair that drops, alters, or invents a single scalar value (422 Safety Veto).", "verifyValueConservation()", COLOR_EMERALD),
        ("04", "2-Tier Rule Cache (LRU + Redis)", "SHA-256 structural fingerprinting caches validated key mappings in local RAM (<0.2ms) and GCP Memorystore Redis cluster.", "L1 LRU (5k) + L2 Redis RESP", COLOR_BRAND_ORANGE),
        ("05", "Dual-Mode BYOA Routing", "Route traffic to built-in chaos microservices OR any live external HTTPS endpoint via X-Target-URL with SSRF guardrails.", "X-Target-URL • Live Proxy", COLOR_BLUE),
        ("06", "Auto-Generated Go Code & PR", "Synthesizes downloadable Go net/http middleware and unified GitHub PR diffs for every healed incident in 1 click.", "GET /api/export/middleware.go", COLOR_EMERALD),
        ("07", "Token-Bucket Circuit Breaker", "Caps Gemini API invocations (30 rpm, 3-state breaker) to guarantee predictable cloud spend (<$2/mo) during drift storms.", "CLOSED / OPEN / HALF_OPEN", COLOR_ROSE),
        ("08", "React 19 Mission Control UI", "Real-time 5-stage pipeline visualizer, side-by-side payload diff inspector, contract editor modal, and GCP Cloud Trace links.", "Embedded SPA • Dark/Light", COLOR_BRAND_ORANGE)
    ]

    card_w = 2.16
    card_h = 1.96
    h_gap = 0.15
    v_gap = 0.18
    base_top = 1.24

    for idx, (num, title, desc, tech_tag, accent) in enumerate(features):
        row = idx // 4
        col = idx % 4
        l = 0.45 + col * (card_w + h_gap)
        t = base_top + row * (card_h + v_gap)

        add_card(slide, l, t, card_w, card_h, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=accent)
        add_pill(slide, l + 0.12, t + 0.12, 0.34, 0.20, num, COLOR_CARD_MUTED, accent, 7.5, True, COLOR_CARD_BORDER)

        tb = slide.shapes.add_textbox(Inches(l + 0.12), Inches(t + 0.36), Inches(card_w - 0.24), Inches(card_h - 0.68))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p = tf.paragraphs[0]
        add_run(p, title, bold=True, size=Pt(9.2), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

        p_desc = tf.add_paragraph()
        p_desc.space_before = Pt(3)
        add_run(p_desc, desc, size=Pt(7.6), color=COLOR_TEXT_MUTED)

        add_pill(slide, l + 0.12, t + card_h - 0.27, card_w - 0.24, 0.19, tech_tag, COLOR_CARD_CODE, COLOR_TEXT_PRIMARY, 6.5, True)


def build_slide_5(prs, layout):
    """Slide 5: REAL NATIVE VECTOR PROCESS FLOW DIAGRAM WITH EXPLICIT ARROWS"""
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Process Flow Diagram", "Autonomous In-Flight Healing vs. Traditional 400 Cascades", "NATIVE VECTOR LIFECYCLE")

    # LANE 1: TRADITIONAL GATEWAY (Outage Lane)
    add_card(slide, 0.45, 1.20, 9.10, 1.25, bg_color=COLOR_ROSE_TINT, border_color=COLOR_ROSE_BORDER, left_accent=COLOR_ROSE)
    add_pill(slide, 0.62, 1.28, 2.65, 0.20, "[X] WITHOUT NEUROPROXY (STANDARD GATEWAY)", COLOR_ROSE, COLOR_CANVAS_WHITE, 7, True)

    trad_steps = [
        ("1. Client Webhook", "Sends drifted JSON\n(e.g. numero_orden)", 0.62, 1.54, 1.85),
        ("2. Passive Gateway", "Blindly forwards payload\n(Zero AST awareness)", 2.72, 1.54, 1.85),
        ("3. Backend Service", "Schema check fails\nReturns HTTP 400/422", 4.82, 1.54, 1.85),
        ("4. Outage Cascade", "Checkout dropped ($5.6k/m)\n3:00 AM PagerDuty alert", 6.92, 1.54, 2.45)
    ]

    for idx, (title, desc, l, t, w) in enumerate(trad_steps):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(0.80))
        set_shape_flat(box, fill_color=COLOR_CARD_BG, line_color=COLOR_ROSE_BORDER)
        btf = box.text_frame
        btf.margin_left = btf.margin_right = Inches(0.08)
        btf.margin_top = Inches(0.06)
        p = btf.paragraphs[0]
        col = COLOR_ROSE if "Outage" in title else COLOR_TEXT_PRIMARY
        add_run(p, title, bold=True, size=Pt(8.2), color=col, font_name=FONT_HEADING)

        p2 = btf.add_paragraph()
        p2.space_before = Pt(2)
        add_run(p2, desc, size=Pt(7.2), color=COLOR_TEXT_MUTED)

        if idx < 3:
            add_arrow_badge(slide, l + w, t + 0.22, 0.25, 0.35, color=COLOR_ROSE)

    # LANE 2: NEUROPROXY AUTONOMOUS HEALING LIFECYCLE
    add_card(slide, 0.45, 2.55, 9.10, 2.83, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, left_accent=COLOR_EMERALD)
    add_pill(slide, 0.62, 2.65, 3.25, 0.20, "[OK] WITH NEUROPROXY ON GOOGLE CLOUD RUN (5-STAGE PIPELINE)", COLOR_EMERALD, COLOR_CANVAS_WHITE, 7, True)

    stages = [
        ("STAGE 01 • INGRESS", "Intercept & Hash",
         "Holds client HTTP socket open at Cloud Run edge.\nComputes structural SHA-256 hash of JSON keys & types.",
         "SHA-256: c9d00fa2\nOverhead: +0.08ms",
         0.62, 1.58, COLOR_BRAND_ORANGE),
        ("STAGE 02 • FAST PATH", "2-Tier Rule Cache",
         "Queries L1 In-Memory LRU (5k cap) & L2 Cloud Memorystore Redis. If known, applies adapter immediately.",
         "Cache Hit: <0.18ms\nLLM Cost: $0.00",
         2.38, 1.62, COLOR_BLUE),
        ("STAGE 03 • AI AGENT", "Gemini 3.8 Loop",
         "On cache miss & 422/409 error, executes up to 2 autonomous turns to resolve schema & AML rules.",
         "Turn 1: Schema (422)\nTurn 2: AML (409)",
         4.18, 1.62, COLOR_PURPLE),
        ("STAGE 04 • GUARDRAIL", "Value Conservation",
         "Deterministic Go verifier proves 100% of target scalars trace to source leaf nodes. Vetoes invented prices.",
         "Provenance: 100.0%\nTrap -> 422 VETO",
         5.98, 1.62, COLOR_EMERALD),
        ("STAGE 05 • RECOVERY", "Replay & Git PR",
         "Re-dispatches healed JSON to upstream (200 OK), caches rule in Redis, and compiles Go middleware PR.",
         "HTTP 200 OK Delivered\nExport: middleware.go",
         7.78, 1.60, COLOR_BRAND_ORANGE)
    ]

    for idx, (badge_txt, stitle, sdesc, code_txt, l, w, accent) in enumerate(stages):
        add_card(slide, l, 2.94, w, 2.32, bg_color=COLOR_CARD_MUTED, border_color=COLOR_CARD_BORDER, top_accent=accent)
        add_pill(slide, l + 0.08, 3.04, w - 0.16, 0.18, badge_txt, COLOR_CARD_BG, accent, 6.2, True, COLOR_CARD_BORDER)

        s_tb = slide.shapes.add_textbox(Inches(l + 0.08), Inches(3.26), Inches(w - 0.16), Inches(1.30))
        s_tf = s_tb.text_frame
        s_tf.word_wrap = True
        s_tf.margin_left = s_tf.margin_right = s_tf.margin_top = 0
        p = s_tf.paragraphs[0]
        add_run(p, stitle + "\n", bold=True, size=Pt(8.5), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)
        p2 = s_tf.add_paragraph()
        p2.space_before = Pt(2)
        add_run(p2, sdesc, size=Pt(7.1), color=COLOR_TEXT_MUTED)

        # Bottom telemetry sub-box
        c_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(l + 0.08), Inches(4.65), Inches(w - 0.16), Inches(0.52))
        set_shape_flat(c_box, fill_color=COLOR_DARK_BAR, line_color=None)
        ctf = c_box.text_frame
        ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ctf.margin_left = Inches(0.06)
        ctf.margin_top = Inches(0.02)
        cp = ctf.paragraphs[0]
        add_run(cp, code_txt, bold=True, size=Pt(6.5), color=RGBColor(235, 230, 220), font_name=FONT_MONO)

        if idx < 4:
            add_arrow_badge(slide, l + w, 3.85, 0.18, 0.35, color=COLOR_EMERALD)


def build_slide_6(prs, layout):
    """Slide 6: REAL ARCHITECTURAL UI WIREFRAME"""
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Wireframes & System Mockup", "Mission Control UI Architecture & Control Plane Wireframe", "BUILT-IN REACT 19 SPA")

    # Wireframe Outer Window Frame
    add_card(slide, 0.45, 1.22, 9.10, 4.15, bg_color=COLOR_CARD_MUTED, border_color=COLOR_CARD_BORDER)

    # App Titlebar
    tb_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45), Inches(1.22), Inches(9.10), Inches(0.35))
    set_shape_flat(tb_bar, fill_color=COLOR_DARK_BAR, line_color=None)
    tb_tf = tb_bar.text_frame
    tb_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tb_tf.margin_left = Inches(0.15)
    p = tb_tf.paragraphs[0]
    add_run(p, "[NP] NeuroProxy Mission Control Cockpit   •   Cloud Run Edge v2.0   •   Gemini 3.8 Flash   •   Route: /api/proxy/checkout", bold=True, size=Pt(7.8), color=RGBColor(235, 230, 220), font_name=FONT_MONO)

    # Sub-Ribbon: 5 Live Metrics
    metrics = [
        ("TOTAL INGESTED", "1,420 reqs", COLOR_TEXT_PRIMARY),
        ("AUTONOMOUS HEALED", "128 (200 OK)", COLOR_EMERALD),
        ("RULE CACHE HITS", "1,292 (<0.2ms)", COLOR_BLUE),
        ("VALUE CONSERVATION", "100.0% (3 Vetoes)", COLOR_ROSE),
        ("FAST-PATH LATENCY", "0.14 ms", COLOR_BRAND_ORANGE)
    ]
    m_w = 1.74
    m_gap = 0.08
    for idx, (lbl, val, col) in enumerate(metrics):
        ml = 0.55 + idx * (m_w + m_gap)
        m_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(ml), Inches(1.64), Inches(m_w), Inches(0.48))
        set_shape_flat(m_card, fill_color=COLOR_CARD_BG, line_color=COLOR_CARD_BORDER)
        mtf = m_card.text_frame
        mtf.vertical_anchor = MSO_ANCHOR.MIDDLE
        mtf.margin_left = mtf.margin_right = Inches(0.06)
        p = mtf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        add_run(p, lbl + "\n", bold=True, size=Pt(6.5), color=COLOR_TEXT_DIM, font_name=FONT_HEADING)
        add_run(p, val, bold=True, size=Pt(8.5), color=col, font_name=FONT_MONO)

    # Left Panel: 5-Stage Visual Pipeline
    add_card(slide, 0.55, 2.20, 4.35, 2.34, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=COLOR_BRAND_ORANGE)
    p_hdr = slide.shapes.add_textbox(Inches(0.70), Inches(2.28), Inches(4.00), Inches(0.26))
    p_hdr.text_frame.margin_left = p_hdr.text_frame.margin_top = 0
    add_run(p_hdr.text_frame.paragraphs[0], "LIVE 5-STAGE PIPELINE STATE VISUALIZER", bold=True, size=Pt(8.2), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)

    pipeline_stages = [
        ("Stage 1: Ingestion", "HTTP 422 Detected (Upstream Schema Drift)", COLOR_ROSE),
        ("Stage 2: Rule Cache", "SHA-256 Hash Evaluated (Cache Miss -> Cold Path)", COLOR_TEXT_MUTED),
        ("Stage 3: Gemini 3.8", "Turn 1 JSON Schema Patch Synthesized (380ms)", COLOR_BLUE),
        ("Stage 4: Guardrail", "verifyValueConservation: 100% Provenance PASS", COLOR_EMERALD),
        ("Stage 5: Delivery", "Re-dispatched to Upstream: HTTP 200 OK Ack", COLOR_EMERALD)
    ]
    for s_idx, (stitle, ssub, scol) in enumerate(pipeline_stages):
        sl = 0.70
        st = 2.56 + s_idx * 0.37
        sb = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(sl), Inches(st), Inches(4.05), Inches(0.31))
        set_shape_flat(sb, fill_color=COLOR_CARD_MUTED, line_color=COLOR_CARD_BORDER)
        stf = sb.text_frame
        stf.vertical_anchor = MSO_ANCHOR.MIDDLE
        stf.margin_left = Inches(0.08)
        p = stf.paragraphs[0]
        add_run(p, stitle + ": ", bold=True, size=Pt(7.5), color=scol, font_name=FONT_HEADING)
        add_run(p, ssub, size=Pt(7.2), color=COLOR_TEXT_PRIMARY)

    # Right Panel: Live AST Diff Inspector
    add_card(slide, 5.05, 2.20, 4.35, 2.34, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=COLOR_BLUE)
    d_hdr = slide.shapes.add_textbox(Inches(5.20), Inches(2.28), Inches(4.00), Inches(0.26))
    d_hdr.text_frame.margin_left = d_hdr.text_frame.margin_top = 0
    add_run(d_hdr.text_frame.paragraphs[0], "LIVE AST PAYLOAD DIFF & CODE EXPORTER", bold=True, size=Pt(8.2), color=COLOR_BLUE, font_name=FONT_HEADING)

    # Input AST
    diff_box1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.20), Inches(2.56), Inches(1.90), Inches(1.42))
    set_shape_flat(diff_box1, fill_color=COLOR_ROSE_TINT, line_color=COLOR_ROSE_BORDER)
    dtf1 = diff_box1.text_frame
    dtf1.margin_left = dtf1.margin_top = Inches(0.06)
    p = dtf1.paragraphs[0]
    add_run(p, "DRIFTED WEBHOOK (Source):\n", bold=True, size=Pt(6.5), color=COLOR_ROSE)
    add_run(p, "{\n  \"numero_orden\": \"ORD-78\",\n  \"pago\": {\n    \"monto_usd\": 149.50,\n    \"moneda\": \"USD\"\n  },\n  \"correo\": \"sofia@es\"\n}", size=Pt(6.2), font_name=FONT_MONO)

    add_arrow_badge(slide, 7.10, 3.12, 0.25, 0.30, color=COLOR_BRAND_ORANGE)

    # Repaired AST
    diff_box2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.35), Inches(2.56), Inches(1.90), Inches(1.42))
    set_shape_flat(diff_box2, fill_color=COLOR_EMERALD_TINT, line_color=COLOR_EMERALD_BORDER)
    dtf2 = diff_box2.text_frame
    dtf2.margin_left = dtf2.margin_top = Inches(0.06)
    p = dtf2.paragraphs[0]
    add_run(p, "SYNTHESIZED TARGET (200 OK):\n", bold=True, size=Pt(6.5), color=COLOR_EMERALD)
    add_run(p, "{\n  \"order_id\": \"ORD-78\",\n  \"amount_cents\": 14950,\n  \"currency\": \"USD\",\n  \"customer_email\":\n    \"sofia@es\"\n}", size=Pt(6.2), font_name=FONT_MONO)

    # Buttons Mock
    btn1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.20), Inches(4.08), Inches(1.90), Inches(0.32))
    set_shape_flat(btn1, fill_color=COLOR_CARD_MUTED, line_color=COLOR_CARD_BORDER)
    b1_tf = btn1.text_frame
    b1_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = b1_tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_run(p, "[+] Export Go Middleware", bold=True, size=Pt(7), color=COLOR_TEXT_PRIMARY)

    btn2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.35), Inches(4.08), Inches(1.90), Inches(0.32))
    set_shape_flat(btn2, fill_color=COLOR_BRAND_ORANGE_TINT, line_color=COLOR_BRAND_ORANGE_BORDER)
    b2_tf = btn2.text_frame
    b2_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = b2_tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_run(p, "[>] View GitHub PR (.diff)", bold=True, size=Pt(7), color=COLOR_BRAND_ORANGE)

    # Bottom Chaos Bar
    add_card(slide, 0.55, 4.62, 8.85, 0.64, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, left_accent=COLOR_BRAND_ORANGE)
    c_tb = slide.shapes.add_textbox(Inches(0.72), Inches(4.68), Inches(8.55), Inches(0.52))
    c_tf = c_tb.text_frame
    c_tf.word_wrap = True
    c_tf.margin_left = c_tf.margin_top = 0
    p = c_tf.paragraphs[0]
    add_run(p, "CHAOS STUDIO & BYOA REVERSE PROXY CONTROLS\n", bold=True, size=Pt(7.5), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)

    p2 = c_tf.add_paragraph()
    p2.space_before = Pt(3)
    add_run(p2, "[Preset 1: Stripe Spanish Drift]   •   [Preset 2: 2-Turn AML Compliance Loop]   •   [Preset 3: 422 Safety Veto Trap]   •   [BYOA Target URL]", size=Pt(7), color=COLOR_TEXT_PRIMARY, font_name=FONT_MONO)


def build_slide_7(prs, layout):
    """Slide 7: REAL SYSTEM ARCHITECTURE DIAGRAM WITH TIER ARROWS & OPS BAR"""
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Architecture Diagram of the Proposed Solution", "Google Cloud Run Edge Proxy + Gemini 3.8 Flash + Memorystore Redis", "MULTI-TIER CLOUD ARCHITECTURE")

    tiers = [
        ("TIER 1: INGRESS", "Edge Webhook Senders",
         [("External Webhooks", "Stripe, Adyen, Shopify, SAP ERP, IoT telemetry streams"),
          ("Transport Layer", "TLS 1.3 / HTTPS POST with JSON AST payloads"),
          ("Dynamic Routing", "X-Target-URL header for BYOA live reverse proxying")],
         0.45, 1.22, 1.95, COLOR_TEXT_MUTED, COLOR_CARD_MUTED),

        ("TIER 2: EDGE PROXY", "Google Cloud Run (Go 1.23)",
         [("Reverse Proxy Core", "cmd/neuroproxy + internal/gateway in-flight body buffer"),
          ("Circuit Breaker", "Token-bucket limiter (30 rpm cap) anti-denial-of-wallet"),
          ("L1 In-Memory LRU", "5,000-entry RAM cache (24h TTL) for <0.2ms execution"),
          ("Telemetry Engine", "Thread-safe sync.RWMutex live metrics & RCA state")],
         2.60, 1.22, 2.22, COLOR_BRAND_ORANGE, COLOR_CARD_BG),

        ("TIER 3: AUTONOMOUS AI", "Google Gemini 3.8 Flash",
         [("Structured Synthesis", "JSON Schema output mode (temperature=0.1)"),
          ("2-Turn Agent Loop", "Cascading multi-stage schema + AML compliance repairs"),
          ("Value Guardrail", "verifyValueConservation leaf multiset verifier in Go"),
          ("Safety Veto (422)", "Instant block if any scalar is fabricated or dropped")],
         5.02, 1.22, 2.22, COLOR_BLUE, COLOR_BLUE_TINT),

        ("TIER 4: CACHE & OPS", "Enterprise Cloud Services",
         [("L2 Memorystore Redis", "Zero-dependency raw TCP RESP distributed rule cache"),
          ("Cloud Observability", "Structured JSON stdout logs + X-Cloud-Trace-Context"),
          ("Upstream Backends", "Checkout, inventory, telemetry & live external APIs"),
          ("GitOps Codifier", "1-click compilable Go middleware & GitHub PR .diff")],
         7.44, 1.22, 2.11, COLOR_EMERALD, COLOR_CARD_MUTED)
    ]

    card_h = 3.52
    for idx, (cat, title, items, l, t, w, accent, bg_c) in enumerate(tiers):
        add_card(slide, l, t, w, card_h, bg_color=bg_c, border_color=COLOR_CARD_BORDER, top_accent=accent)
        add_pill(slide, l + 0.10, t + 0.12, w - 0.20, 0.20, cat, COLOR_CARD_BG if bg_c != COLOR_CARD_BG else COLOR_CARD_MUTED, accent, 6.8, True, COLOR_CARD_BORDER)

        tb = slide.shapes.add_textbox(Inches(l + 0.10), Inches(t + 0.38), Inches(w - 0.20), Inches(card_h - 0.46))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p = tf.paragraphs[0]
        add_run(p, title, bold=True, size=Pt(9.2), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

        for ititle, idesc in items:
            p_item = tf.add_paragraph()
            p_item.space_before = Pt(5)
            add_run(p_item, "• " + ititle + ":\n", bold=True, size=Pt(7.8), color=COLOR_TEXT_PRIMARY)
            add_run(p_item, idesc, size=Pt(7.2), color=COLOR_TEXT_MUTED)

        if idx < 3:
            add_arrow_badge(slide, l + w, t + 1.55, 0.20, 0.35, color=accent, bidirectional=(idx == 1))

    # Bottom Full-Width Cloud Operations & Security Strip
    add_card(slide, 0.45, 4.84, 9.10, 0.54, bg_color=COLOR_DARK_BAR, border_color=None, left_accent=COLOR_BRAND_ORANGE)
    tb_ops = slide.shapes.add_textbox(Inches(0.62), Inches(4.88), Inches(8.80), Inches(0.46))
    tf_ops = tb_ops.text_frame
    tf_ops.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_ops.margin_left = tf_ops.margin_top = 0
    p = tf_ops.paragraphs[0]
    add_run(p, "GOOGLE CLOUD OPERATIONS & SECURITY PLANE   |   ", bold=True, size=Pt(7.8), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)
    add_run(p, "Cloud Run Revision neuroproxy-00003-dwh (us-central1)  •  <15MB Distroless Image  •  Cloud Trace Span Correlation  •  SSRF & Quota Guardrails", size=Pt(7.3), color=RGBColor(230, 225, 215), font_name=FONT_MONO)


def build_slide_8(prs, layout):
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Technologies Used in the Solution", "Cloud-Native Go 1.23 + Google Gemini 3.8 Flash + React 19 Stack", "PRODUCTION TECH STACK")

    techs = [
        ("Go 1.23 Standard Library", "Core Reverse Proxy & Data Plane",
         "Single static binary compiling both data plane and embedded SPA. Sub-15ms cold starts, <20MB RAM footprint, thread-safe RWMutex telemetry, and deterministic value-conservation verifier.",
         "Verified: go test -v -race ./...", COLOR_BRAND_ORANGE),

        ("Google Gemini 3.8 Flash", "Structured Agentic Synthesis",
         "Low-latency structured JSON synthesis via responseMimeType='application/json' and temperature=0.1 for deterministic structural key remapping, 2-turn AML repair, and Go patch codegen.",
         "Model: gemini-3.8-flash", COLOR_BLUE),

        ("Google Cloud Run", "Serverless Edge Container Runtime",
         "Multi-stage Docker container (<15MB) deployed on Cloud Run (us-central1, Port 8080). Scales to zero when idle and autoscales horizontally during high-velocity webhook traffic spikes.",
         "Live: neuroproxy-juxh47uzdq-uc.a.run.app", COLOR_EMERALD),

        ("GCP Memorystore (Redis)", "2-Tier Distributed Rule Cache",
         "Zero-dependency raw TCP RESP Redis client paired with a 5,000-entry in-memory LRU cache (24h TTL). Ensures all Cloud Run instances share learned schema mappings in <0.2ms.",
         "L1 RAM LRU + L2 Redis RESP", COLOR_PURPLE),

        ("React 19 + TypeScript + Vite", "Mission Control Dashboard & SPA",
         "Tailwind CSS + Framer Motion engineering console bundled directly into the Go binary. Features Story Walkthrough, live 5-stage pipeline visualizer, diff inspector, and BYOA chaos studio.",
         "Bundle: Pre-Compiled in Binary", COLOR_BRAND_ORANGE),

        ("Google Cloud Logging & Trace", "Structured JSON Observability",
         "Emits GCP-native structured JSON logs on stdout (severity, traceId, latencyMs, turnsUsed, resolutionMode) with automatic X-Cloud-Trace-Context extraction for Cloud Trace waterfalls.",
         "Format: GCP LogEntry JSON", COLOR_BLUE)
    ]

    card_w = 2.90
    card_h = 1.96
    col_gap = 0.20
    row_gap = 0.18

    for idx, (title, sub, desc, badge_txt, accent) in enumerate(techs):
        row = idx // 3
        col = idx % 3
        l = 0.45 + col * (card_w + col_gap)
        t = 1.24 + row * (card_h + row_gap)

        add_card(slide, l, t, card_w, card_h, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=accent)

        tb = slide.shapes.add_textbox(Inches(l + 0.14), Inches(t + 0.12), Inches(card_w - 0.28), Inches(card_h - 0.44))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p = tf.paragraphs[0]
        add_run(p, title, bold=True, size=Pt(9.8), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

        p_sub = tf.add_paragraph()
        p_sub.space_before = Pt(2)
        add_run(p_sub, sub, bold=True, size=Pt(7.8), color=accent)

        p_desc = tf.add_paragraph()
        p_desc.space_before = Pt(4)
        add_run(p_desc, desc, size=Pt(7.6), color=COLOR_TEXT_MUTED)

        add_pill(slide, l + 0.14, t + card_h - 0.27, card_w - 0.28, 0.19, badge_txt, COLOR_CARD_CODE, COLOR_TEXT_PRIMARY, 6.5, True)


def build_slide_9(prs, layout):
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Estimated Implementation Cost & ROI", "1M Monthly Requests + 50 Breaking Schema Drifts = < $15 / Month", "ENTERPRISE ROI: >11,000X")

    # Left Side: Table
    t_shape = slide.shapes.add_table(6, 4, Inches(0.45), Inches(1.25), Inches(5.60), Inches(4.15))
    table = t_shape.table
    table.columns[0].width = Inches(1.30)
    table.columns[1].width = Inches(1.65)
    table.columns[2].width = Inches(1.45)
    table.columns[3].width = Inches(1.20)

    rows_data = [
        ("Component", "GCP Service / Tier", "Monthly Volume", "Est. Cost"),
        ("Edge Compute", "Cloud Run (1 vCPU, 512MB)", "1,000,000 reqs/mo", "$4.20 / mo"),
        ("AI Synthesis", "Gemini 3.8 Flash API", "50 novel drifts (~75K tok)", "< $0.05 / mo"),
        ("Cached Replays", "In-Memory LRU Cache", "999,950 cached hits", "$0.00 (Free)"),
        ("Shared Cache", "Memorystore Redis (Optional)", "Basic M1 / Shared", "$0 - $10.00 / mo"),
        ("TOTAL ESTIMATE", "Full Production Deployment", "1M Webhooks Protected", "~$4.25 - $14.25")
    ]

    for r_idx, row in enumerate(rows_data):
        is_header = (r_idx == 0)
        is_total = (r_idx == 5)
        bg = COLOR_DARK_BAR if is_header else (COLOR_BRAND_ORANGE_TINT if is_total else (COLOR_CARD_MUTED if r_idx % 2 == 1 else COLOR_CARD_BG))
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            text_color = COLOR_CANVAS_WHITE if is_header else (COLOR_BRAND_ORANGE if is_total and c_idx == 3 else COLOR_TEXT_PRIMARY)
            format_cell(cell, val, bold=(is_header or is_total), font_size=8.5, color=text_color, bg_color=bg)

    # Right Side: Card
    add_card(slide, 6.20, 1.25, 3.35, 4.15, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=COLOR_BRAND_ORANGE)
    tb_roi = slide.shapes.add_textbox(Inches(6.35), Inches(1.38), Inches(3.05), Inches(3.30))
    tf_roi = tb_roi.text_frame
    tf_roi.word_wrap = True
    tf_roi.margin_left = tf_roi.margin_top = tf_roi.margin_right = tf_roi.margin_bottom = 0

    p = tf_roi.paragraphs[0]
    add_run(p, "WHY IT COSTS PENNIES\n", bold=True, size=Pt(10), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)

    points = [
        ("O(1) AI Invocation per Drift:", "Gemini 3.8 Flash is only invoked on the FIRST request of a novel schema mutation. Once verified, the mapping is committed to LRU/Redis RAM for $0.00 repeat execution."),
        ("Bounded Spend Circuit Breaker:", "Built-in token-bucket rate limiter (30 calls/min) caps worst-case monthly AI API spend to < $2.00 even under sustained DDoS or drift storms."),
        ("Catastrophic Outage ROI:", "Gartner calculates enterprise downtime at $5,600 / minute ($336,000 / hour). Preventing a single 30-minute webhook failure saves $168,000+.")
    ]

    for p_title, p_desc in points:
        p_pt = tf_roi.add_paragraph()
        p_pt.space_before = Pt(6)
        add_run(p_pt, "• " + p_title + "\n", bold=True, size=Pt(8.2), color=COLOR_TEXT_PRIMARY)
        add_run(p_pt, p_desc, size=Pt(7.8), color=COLOR_TEXT_MUTED)

    add_pill(slide, 6.35, 4.95, 3.05, 0.32, "ROI: $14.25/mo vs $168k Outage (>11,000x)", COLOR_EMERALD_TINT, COLOR_EMERALD, 7.2, True, COLOR_EMERALD_BORDER)


def build_slide_10(prs, layout):
    """Slide 10: BEST-OF-BOTH-WORLDS HYBRID — LIVE UI SCREENSHOTS + STRUCTURED RUNTIME PROOFS"""
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Snapshots of the Prototype", "Live Mission Control UI Captures & Verified Runtime Execution Proofs", "LIVE PROTOTYPE + AUDIT PROOFS")

    # TOP ROW: 2 Real High-Res Browser Captures in Framed Window Cards
    captures = [
        (0.45, "LIVE CAPTURE A  •  5-STAGE PIPELINE & SIDE-BY-SIDE JSON DIFF (200 OK)", CAPTURE_A_PATH, COLOR_EMERALD),
        (5.10, "LIVE CAPTURE B  •  INCIDENT AUDIT TRAIL, 422 SAFETY VETO & RULE CACHE", CAPTURE_B_PATH, COLOR_BRAND_ORANGE),
    ]

    for left_pos, header_txt, img_path, accent in captures:
        card_w = 4.45
        card_h = 2.86
        add_card(slide, left_pos, 1.20, card_w, card_h, bg_color=COLOR_DARK_BAR, border_color=COLOR_CARD_BORDER)

        # Window Header Bar
        hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left_pos), Inches(1.20), Inches(card_w), Inches(0.24))
        set_shape_flat(hdr, fill_color=COLOR_DARK_BAR, line_color=None)
        htf = hdr.text_frame
        htf.vertical_anchor = MSO_ANCHOR.MIDDLE
        htf.margin_left = Inches(0.10)
        hp = htf.paragraphs[0]
        add_run(hp, "●  ", bold=True, size=Pt(7), color=accent, font_name=FONT_MONO)
        add_run(hp, header_txt, bold=True, size=Pt(6.8), color=RGBColor(235, 230, 220), font_name=FONT_MONO)

        if os.path.exists(img_path):
            # Image aspect ratio is 2000x1242 (1.6103). At height 2.60in, width is 4.19in centered cleanly
            img_w = 4.19
            img_h = 2.60
            img_left = left_pos + (card_w - img_w) / 2.0
            slide.shapes.add_picture(img_path, Inches(img_left), Inches(1.44), width=Inches(img_w), height=Inches(img_h))

    # BOTTOM ROW: 3 Compact Structured Runtime Execution Proof Cards
    proofs = [
        ("PROOF 1: STRIPE 200 OK REPAIR",
         "numero_orden: 'ORD-LATAM-94821' -> order_id\npago.monto_usd: 149.5 -> amount_cents: 14950\ncliente.correo_electronico -> customer_email\nResult: HTTP 200 OK (100% Provenance)",
         COLOR_EMERALD, COLOR_EMERALD_TINT, COLOR_EMERALD_BORDER),

        ("PROOF 2: 422 SAFETY VETO TRAP",
         "Broken payload omits 'amount' field entirely.\nGemini attempts default amount_cents: 0.\nverifyValueConservation catches unverified 0!\nResult: HTTP 422 SAFETY_VETO (0 Hallucination)",
         COLOR_ROSE, COLOR_ROSE_TINT, COLOR_ROSE_BORDER),

        ("PROOF 3: <0.2ms CACHE & GIT PR",
         "SHA-256 Fingerprint: fp:6d6060efbc75dcc0\nRepeat Drift Latency: 0.14 ms ($0 LLM Cost)\n2-Turn AML Cascade: Turn 1 (422) -> Turn 2 (409)\n1-Click Export: neuroproxy_middleware.go",
         COLOR_BLUE, COLOR_BLUE_TINT, COLOR_BLUE_BORDER),
    ]

    p_w = 2.90
    p_gap = 0.20
    p_top = 4.14
    p_h = 1.26

    for idx, (ptitle, pbody, accent, tint, brd) in enumerate(proofs):
        pl = 0.45 + idx * (p_w + p_gap)
        add_card(slide, pl, p_top, p_w, p_h, bg_color=COLOR_CARD_BG, border_color=brd, top_accent=accent)
        add_pill(slide, pl + 0.10, p_top + 0.08, p_w - 0.20, 0.19, ptitle, tint, accent, 6.8, True)

        tb = slide.shapes.add_textbox(Inches(pl + 0.10), Inches(p_top + 0.30), Inches(p_w - 0.20), Inches(p_h - 0.34))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        add_run(tf.paragraphs[0], pbody, size=Pt(6.8), color=COLOR_TEXT_PRIMARY, font_name=FONT_MONO)


def build_slide_11(prs, layout):
    """Slide 11: PRECISION LOG-SCALED VECTOR LATENCY BENCHMARK + VERIFICATION MATRIX"""
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Prototype Performance Report & Benchmarking", "Verified Latency Benchmarks, Value Conservation & Concurrency Tests", "MEASURED ON CLOUD RUN")

    metrics = [
        ("< 0.08 ms", "Healthy 2xx Pass-Through", "Zero-overhead reverse proxy streaming", COLOR_TEXT_PRIMARY),
        ("< 0.18 ms", "Cached Drift Replay (Hit)", "O(1) SHA-256 fingerprint lookup in LRU", COLOR_BLUE),
        ("100.0 %", "Value Conservation Rate", "0 hallucinated or dropped leaf scalars", COLOR_EMERALD),
        ("< 15 MB", "Distroless Image Size", "Sub-15ms cold start on Google Cloud Run", COLOR_BRAND_ORANGE)
    ]
    card_w = 2.16
    card_h = 0.92
    col_gap = 0.15

    for idx, (val, title, desc, col) in enumerate(metrics):
        l = 0.45 + idx * (card_w + col_gap)
        add_card(slide, l, 1.24, card_w, card_h, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=col)

        tb = slide.shapes.add_textbox(Inches(l + 0.12), Inches(1.32), Inches(card_w - 0.24), Inches(card_h - 0.12))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        add_run(p, val + "\n", bold=True, size=Pt(13), color=col, font_name=FONT_MONO)
        add_run(p, title + "\n", bold=True, size=Pt(7.5), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)
        add_run(p, desc, size=Pt(7), color=COLOR_TEXT_MUTED)

    # Bottom Left: Precision Log-Scaled Vector Latency Visualizer (replaces broken linear chart)
    add_card(slide, 0.45, 2.28, 4.40, 3.12, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, top_accent=COLOR_BRAND_ORANGE)
    tb_c = slide.shapes.add_textbox(Inches(0.60), Inches(2.38), Inches(4.10), Inches(0.26))
    tb_c.text_frame.margin_left = tb_c.text_frame.margin_top = 0
    add_run(tb_c.text_frame.paragraphs[0], "LATENCY BREAKDOWN BY EXECUTION PATH (LOG SCALE)", bold=True, size=Pt(8.2), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)

    bars_data = [
        ("1. Healthy 2xx Pass-Through", "+0.08 ms", 0.32, COLOR_EMERALD, COLOR_EMERALD_TINT),
        ("2. L1/L2 Cache Hit (Repeat Drift)", "0.14 ms (2,700x)", 0.45, COLOR_BLUE, COLOR_BLUE_TINT),
        ("3. Safety Veto Trap (Guardrail)", "350 ms (VETO)", 2.15, COLOR_ROSE, COLOR_ROSE_TINT),
        ("4. Gemini 3.8 Cold Heal (1-Turn)", "380 ms (200 OK)", 2.35, COLOR_BRAND_ORANGE, COLOR_BRAND_ORANGE_TINT),
        ("5. Cascading AML Heal (2-Turn)", "720 ms (200 OK)", 2.85, COLOR_PURPLE, COLOR_PURPLE_TINT),
    ]

    for b_idx, (blabel, bval, bwidth, bcol, btint) in enumerate(bars_data):
        row_t = 2.68 + b_idx * 0.43
        lbl_tb = slide.shapes.add_textbox(Inches(0.60), Inches(row_t), Inches(2.50), Inches(0.18))
        lbl_tb.text_frame.margin_left = lbl_tb.text_frame.margin_top = 0
        add_run(lbl_tb.text_frame.paragraphs[0], blabel, bold=True, size=Pt(7.2), color=COLOR_TEXT_PRIMARY)

        # Track background
        track = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.60), Inches(row_t + 0.19), Inches(2.85), Inches(0.16))
        set_shape_flat(track, fill_color=COLOR_CARD_MUTED, line_color=COLOR_CARD_BORDER, line_width=0.5)

        # Proportional Bar
        bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.60), Inches(row_t + 0.19), Inches(min(bwidth, 2.85)), Inches(0.16))
        set_shape_flat(bar, fill_color=bcol, line_color=None)

        # Value Pill on Right
        add_pill(slide, 3.52, row_t + 0.14, 1.18, 0.22, bval, btint, bcol, 6.5, True)

    add_pill(slide, 0.60, 4.92, 4.10, 0.34, "FAST PATH: 2,700x SPEEDUP ON CACHED REPLAY  •  0 RACE CONDITIONS", COLOR_DARK_BAR, COLOR_BRAND_ORANGE, 6.8, True)

    # Bottom Right: Table
    t_shape = slide.shapes.add_table(6, 4, Inches(5.00), Inches(2.28), Inches(4.55), Inches(3.12))
    table = t_shape.table
    table.columns[0].width = Inches(1.35)
    table.columns[1].width = Inches(0.85)
    table.columns[2].width = Inches(1.05)
    table.columns[3].width = Inches(1.30)

    matrix_rows = [
        ("Test Scenario", "Measured", "Resolution", "Verification Notes"),
        ("1. Healthy 2xx Traffic", "+0.08 ms", "200 OK (Direct)", "Zero proxy buffering overhead"),
        ("2. Spanish Drift (1-Turn)", "380 ms", "200 OK (Gemini)", "Full AST repair + 100% value check"),
        ("3. AML Conflict (2-Turn)", "720 ms", "200 OK (Cascade)", "Resolves chained compliance error"),
        ("4. Subsequent Drift", "0.14 ms", "200 OK (Cache)", "2,700x speedup; $0 LLM spend"),
        ("5. Missing Price Trap", "350 ms", "422 SAFETY_VETO", "Guardrail blocks fabricated fields")
    ]

    for r_idx, row in enumerate(matrix_rows):
        is_header = (r_idx == 0)
        bg = COLOR_DARK_BAR if is_header else (COLOR_CARD_MUTED if r_idx % 2 == 1 else COLOR_CARD_BG)
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            text_color = COLOR_CANVAS_WHITE if is_header else (COLOR_EMERALD if "200 OK" in val else (COLOR_ROSE if "422" in val else COLOR_TEXT_PRIMARY))
            format_cell(cell, val, bold=(is_header or c_idx == 2), font_size=7.5, color=text_color, bg_color=bg)


def build_slide_12(prs, layout):
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Additional Details & Future Development Plan", "From Self-Healing Runtime Proxy to Autonomous GitOps PR Pipeline", "FUTURE ROADMAP")

    phases = [
        ("PHASE 1", "Autonomous GitHub PR Bot — Closing the DevSecOps Loop", "Q4 2026 • GitOps Automation",
         "NeuroProxy already generates production-ready Go middleware and RFC 6902 JSON Patch code for every healed incident. Phase 1 connects a GitHub App so when a cached rule exceeds 1,000 successful hits, NeuroProxy automatically opens a Pull Request against the upstream repository with complete unit regression tests.",
         COLOR_BRAND_ORANGE, COLOR_BRAND_ORANGE_TINT),

        ("PHASE 2", "Envoy / Istio Wasm Filter — Service Mesh Native Plug-In", "Q1 2027 • Proxy-Wasm SDK",
         "Compile NeuroProxy's structural fingerprinting and deterministic value-conservation engine into a WebAssembly (Proxy-Wasm) module. Enterprise Kubernetes clusters running Istio, Envoy, or Google Cloud Service Mesh can inject NeuroProxy into existing ingress gateways without deploying separate sidecars.",
         COLOR_BLUE, COLOR_BLUE_TINT),

        ("PHASE 3", "OpenAPI 3.1 & Protobuf/gRPC — Multi-Protocol Evolution", "Q2 2027 • Multi-Region Mesh",
         "Extend schema self-healing beyond JSON REST webhooks to binary Protobuf/gRPC wire format field renumbering and GraphQL query mutation evolution, backed by multi-region Google Cloud Memorystore active-active replication.",
         COLOR_EMERALD, COLOR_EMERALD_TINT)
    ]

    card_h = 1.25
    gap = 0.20
    for idx, (phase, title, milestone, desc, accent, tint) in enumerate(phases):
        t = 1.25 + idx * (card_h + gap)
        add_card(slide, 0.45, t, 9.10, card_h, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, left_accent=accent)
        add_pill(slide, 0.62, t + 0.14, 0.85, 0.24, phase, tint, accent, 8, True)
        add_pill(slide, 7.45, t + 0.14, 1.95, 0.22, milestone, COLOR_CARD_MUTED, COLOR_TEXT_MUTED, 6.8, True, COLOR_CARD_BORDER)

        tb = slide.shapes.add_textbox(Inches(1.60), Inches(t + 0.12), Inches(5.75), Inches(0.28))
        tf_t = tb.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = 0
        add_run(tf_t.paragraphs[0], title, bold=True, size=Pt(10), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

        tb_d = slide.shapes.add_textbox(Inches(1.60), Inches(t + 0.42), Inches(7.80), Inches(card_h - 0.48))
        tf_d = tb_d.text_frame
        tf_d.word_wrap = True
        tf_d.margin_left = tf_d.margin_top = 0
        add_run(tf_d.paragraphs[0], desc, size=Pt(8.2), color=COLOR_TEXT_MUTED)


def build_slide_13(prs, layout):
    slide = prs.slides.add_slide(layout)
    add_slide_header(slide, "Project Links & Verification Resources", "Public GitHub Repository, Live Cloud Run Deployment & Demo Video", "SUBMISSION RESOURCES")

    links = [
        ("1. GITHUB PUBLIC REPOSITORY", "https://github.com/Jotadebeese/neuroproxy", "https://github.com/Jotadebeese/neuroproxy",
         "Complete Go 1.23 source code, embedded React 19 Mission Control UI, multi-stage Cloud Run Dockerfile, automated value-conservation unit tests (go test -v -race ./...), and architecture documentation.",
         "VERIFIED PUBLIC REPO", COLOR_TEXT_PRIMARY, COLOR_CARD_MUTED),

        ("2. LIVE PRODUCT DEPLOYMENT (GOOGLE CLOUD RUN)", "https://neuroproxy-juxh47uzdq-uc.a.run.app", "https://neuroproxy-juxh47uzdq-uc.a.run.app",
         "Interactive Mission Control Console & Story Walkthrough hosted live on Google Cloud Run (us-central1) with real-time Gemini 3.8 Flash synthesis, 4 enterprise drift presets, and BYOA external endpoint proxy.",
         "LIVE CLOUD RUN ACTIVE", COLOR_BLUE, COLOR_BLUE_TINT),

        ("3. DEMO VIDEO WALKTHROUGH (3 MINUTES)", "https://youtu.be/[DEMO-VIDEO-LINK-HERE]", None,
         "End-to-end live walkthrough covering the schema-drift outage problem, 1-click self-healing, 2-turn cascading AML compliance repair, 422 deterministic safety veto, <0.2ms 10x cache burst, and Go middleware export.",
         "VIDEO WALKTHROUGH", COLOR_BRAND_ORANGE, COLOR_BRAND_ORANGE_TINT)
    ]

    card_h = 1.25
    gap = 0.20
    for idx, (title, url_text, click_url, desc, badge_txt, col, tint) in enumerate(links):
        t = 1.25 + idx * (card_h + gap)
        add_card(slide, 0.45, t, 9.10, card_h, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER, left_accent=col)
        add_pill(slide, 7.50, t + 0.14, 1.90, 0.22, badge_txt, tint, col, 7, True)

        tb = slide.shapes.add_textbox(Inches(0.65), Inches(t + 0.12), Inches(6.75), Inches(card_h - 0.20))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p = tf.paragraphs[0]
        add_run(p, title, bold=True, size=Pt(10), color=COLOR_TEXT_PRIMARY, font_name=FONT_HEADING)

        p_url = tf.add_paragraph()
        p_url.space_before = Pt(3)
        add_run(p_url, url_text, bold=True, size=Pt(9), color=col, font_name=FONT_MONO, url=click_url)

        p_desc = tf.add_paragraph()
        p_desc.space_before = Pt(4)
        add_run(p_desc, desc, size=Pt(8), color=COLOR_TEXT_MUTED)


def build_slide_14(prs, layout):
    slide = prs.slides.add_slide(layout)
    if os.path.exists(CLOSING_SLIDE_PATH):
        slide.shapes.add_picture(CLOSING_SLIDE_PATH, Inches(0), Inches(0), width=Inches(10.0), height=Inches(5.625))
    if os.path.exists(BOTTOM_BAR_PATH):
        slide.shapes.add_picture(BOTTOM_BAR_PATH, Inches(0), Inches(5.565), width=Inches(10.0), height=Inches(0.06))

    add_card(slide, 0.45, 4.30, 9.10, 1.02, bg_color=COLOR_DARK_BAR, border_color=RGBColor(60, 55, 50), left_accent=COLOR_BRAND_ORANGE)
    tb = slide.shapes.add_textbox(Inches(0.68), Inches(4.38), Inches(8.65), Inches(0.86))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p = tf.paragraphs[0]
    add_run(p, "TEAM ZENITH SYSTEMS   •   GOOGLE CLOUD AI BUILDER CUP 2026\n", bold=True, size=Pt(9.5), color=COLOR_BRAND_ORANGE, font_name=FONT_HEADING)

    p2 = tf.add_paragraph()
    p2.space_before = Pt(3)
    add_run(p2, "Lead Architect: Juan Diego Bedoya   •   Team Members: Hitesh Dhawan, Nivedhitha A N\n", size=Pt(8), color=RGBColor(220, 215, 205), font_name=FONT_MONO)
    add_run(p2, "Live Cloud Run: ", bold=True, size=Pt(8), color=COLOR_BRAND_ORANGE, font_name=FONT_MONO)
    add_run(p2, "https://neuroproxy-juxh47uzdq-uc.a.run.app", size=Pt(8), color=RGBColor(147, 197, 253), font_name=FONT_MONO, url="https://neuroproxy-juxh47uzdq-uc.a.run.app")
    add_run(p2, "   •   GitHub: ", bold=True, size=Pt(8), color=COLOR_BRAND_ORANGE, font_name=FONT_MONO)
    add_run(p2, "https://github.com/Jotadebeese/neuroproxy", size=Pt(8), color=RGBColor(147, 197, 253), font_name=FONT_MONO, url="https://github.com/Jotadebeese/neuroproxy")


def main():
    print("Building Best-of-Both-Worlds Hybrid Pitch Deck for NeuroProxy...")
    prs = pptx.Presentation()
    prs.slide_width = Inches(10.0)
    prs.slide_height = Inches(5.625)
    layout = prs.slide_layouts[6]

    build_slide_1(prs, layout)
    build_slide_2(prs, layout)
    build_slide_3(prs, layout)
    build_slide_4(prs, layout)
    build_slide_5(prs, layout)
    build_slide_6(prs, layout)
    build_slide_7(prs, layout)
    build_slide_8(prs, layout)
    build_slide_9(prs, layout)
    build_slide_10(prs, layout)
    build_slide_11(prs, layout)
    build_slide_12(prs, layout)
    build_slide_13(prs, layout)
    build_slide_14(prs, layout)

    primary_out = TARGET_OUTPUT_PATHS[0]
    os.makedirs(os.path.dirname(primary_out), exist_ok=True)
    prs.save(primary_out)
    print(f"Saved primary deck ({len(prs.slides)} slides) -> {primary_out}")

    for extra_path in TARGET_OUTPUT_PATHS[1:]:
        os.makedirs(os.path.dirname(extra_path), exist_ok=True)
        shutil.copy2(primary_out, extra_path)
        print(f"Synced copy -> {extra_path}")


if __name__ == "__main__":
    main()
