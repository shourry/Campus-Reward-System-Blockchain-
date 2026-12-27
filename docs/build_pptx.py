"""Build the 15-slide humanized academic PowerPoint presentation for the
Campus Reward System (CRS) — Group 03, Bansal Institute of Science and Technology, Bhopal."""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = r"C:\Users\ASUS\Documents\CAMPUS REWARD SYSTEM(CRS) [ blockchain ]"
FIG_DIR = os.path.join(ROOT, "docs", "figures")
OUT_PATH = os.path.join(ROOT, "docs", "Campus_Reward_System_Presentation.pptx")

# Palette matching the bright academic dashboard & project brief
INDIGO = RGBColor(0x24, 0x13, 0x57)
INDIGO_MID = RGBColor(0x3A, 0x23, 0x78)
VIOLET = RGBColor(0x6D, 0x28, 0xD9)
VIOLET_SOFT = RGBColor(0xED, 0xE9, 0xFE)
BG_SOFT = RGBColor(0xF6, 0xF5, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xDC, 0xD4, 0xF0)
TEXT_DARK = RGBColor(0x1F, 0x1B, 0x2E)
TEXT_MUTED = RGBColor(0x5D, 0x56, 0x75)
TEAL = RGBColor(0x0F, 0x76, 0x6E)
TEAL_BG = RGBColor(0xE6, 0xF7, 0xF5)
AMBER = RGBColor(0xB4, 0x53, 0x09)
AMBER_BG = RGBColor(0xFE, 0xF3, 0xC7)
CRIMSON = RGBColor(0xB9, 0x1C, 0x1C)
CRIMSON_BG = RGBColor(0xFE, 0xE2, 0xE2)

FONT_HEAD = "Segoe UI"
FONT_BODY = "Segoe UI"
FONT_MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

FOOTER_TEXT = "BIST BHOPAL  /  DEPT. OF CSE (5TH SEM)  /  GROUP 03  •  CAMPUS REWARD SYSTEM (CRS)"


def set_bg(slide, color=WHITE):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=1.0, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, x, y, w, h)
    if rounded and len(shp.adjustments) > 0:
        shp.adjustments[0] = 0.06
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color is not None:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def add_text(slide, x, y, w, h, text, size=14, color=TEXT_DARK, bold=False,
             italic=False, font=FONT_BODY, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.18):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return box


def add_bullets(slide, x, y, w, h, items, size=13, color=TEXT_DARK, space_after=8):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.2
        if isinstance(item, tuple):
            lead, body = item
            r1 = p.add_run()
            r1.text = f"•  {lead}: "
            r1.font.name = FONT_BODY
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = INDIGO
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT_BODY
            r2.font.size = Pt(size)
            r2.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = f"•  {item}"
            r.font.name = FONT_BODY
            r.font.size = Pt(size)
            r.font.color.rgb = color
    return box


def add_chrome(slide, section_tag, title, subtitle, slide_num):
    set_bg(slide, WHITE)
    # Top violet bar
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.11), VIOLET)
    # Section eyebrow
    add_text(slide, Inches(0.65), Inches(0.36), Inches(10), Inches(0.28),
             section_tag.upper(), size=10.5, color=VIOLET, bold=True)
    # Title
    add_text(slide, Inches(0.65), Inches(0.62), Inches(12), Inches(0.55),
             title, size=27, color=INDIGO, bold=True, font=FONT_HEAD)
    # Subtitle
    if subtitle:
        add_text(slide, Inches(0.65), Inches(1.18), Inches(11.8), Inches(0.34),
                 subtitle, size=13, color=TEXT_MUTED)
    # Bottom hairline + footer
    add_rect(slide, Inches(0.65), Inches(6.95), Inches(12.03), Inches(0.015), BORDER)
    add_text(slide, Inches(0.65), Inches(7.02), Inches(10.5), Inches(0.32),
             FOOTER_TEXT, size=9, color=TEXT_MUTED, bold=True)
    add_text(slide, Inches(11.8), Inches(7.02), Inches(0.88), Inches(0.32),
             f"{slide_num:02d} / 15", size=9, color=VIOLET, bold=True, align=PP_ALIGN.RIGHT)


def add_callout(slide, y, text, fill_color=VIOLET_SOFT, text_color=INDIGO, h=0.52):
    add_rect(slide, Inches(0.65), y, Inches(12.03), Inches(h), fill_color,
             border_color=BORDER, border_pt=0.8, rounded=True)
    add_text(slide, Inches(0.88), y, Inches(11.55), Inches(h),
             text, size=11.5, color=text_color, bold=True, valign=MSO_ANCHOR.MIDDLE)


def add_accent_card(slide, x, y, w, h, heading, body_lines, accent=VIOLET, fill=BG_SOFT):
    add_rect(slide, x, y, w, h, fill, border_color=BORDER, border_pt=0.9, rounded=True)
    add_rect(slide, x, y, Inches(0.09), h, accent)
    add_text(slide, x + Inches(0.26), y + Inches(0.22), w - Inches(0.42), Inches(0.4),
             heading, size=15.5, color=INDIGO, bold=True)
    if isinstance(body_lines, str):
        add_text(slide, x + Inches(0.26), y + Inches(0.68), w - Inches(0.42), h - Inches(0.85),
                 body_lines, size=12.5, color=TEXT_DARK, line_spacing=1.35)
    else:
        add_bullets(slide, x + Inches(0.26), y + Inches(0.68), w - Inches(0.42), h - Inches(0.85),
                    body_lines, size=12.2, space_after=7)


def style_table(table, col_widths, headers, rows, font_size=10.5, header_bg=INDIGO):
    for i, w in enumerate(col_widths):
        table.columns[i].width = Inches(w)

    for c, h_text in enumerate(headers):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = header_bg
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_BODY
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = WHITE

    for r_idx, row in enumerate(rows, start=1):
        bg = WHITE if r_idx % 2 == 1 else BG_SOFT
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            r.font.name = FONT_BODY
            r.font.size = Pt(font_size)
            r.font.bold = (c_idx == 0)
            r.font.color.rgb = INDIGO if c_idx == 0 else TEXT_DARK


def build():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 — TITLE PAGE (with exact team details & BIST Bhopal)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s, WHITE)
    # Right dark indigo panel
    add_rect(s, Inches(8.55), Inches(0), Inches(4.783), SLIDE_H, INDIGO)
    # Subtle top bar on left
    add_rect(s, Inches(0), Inches(0), Inches(8.55), Inches(0.11), VIOLET)

    # CRS Token Medallion on right panel
    outer = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.44), Inches(1.75), Inches(3.0), Inches(3.0))
    outer.fill.solid()
    outer.fill.fore_color.rgb = VIOLET_SOFT
    outer.line.color.rgb = RGBColor(0x8B, 0x5C, 0xF6)
    outer.line.width = Pt(8)
    add_text(s, Inches(9.44), Inches(2.72), Inches(3.0), Inches(1.0),
             "CRS", size=48, color=INDIGO, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, Inches(9.0), Inches(5.05), Inches(3.88), Inches(0.45),
             "EDUCATIONAL ERC-20 TOKEN", size=12.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(9.0), Inches(5.5), Inches(3.88), Inches(0.75),
             "Fixed Supply: 1,000,000 CRS\nHardhat (31337)  •  Sepolia (11155111)",
             size=11, color=RGBColor(0xDD, 0xD6, 0xFE), align=PP_ALIGN.CENTER, line_spacing=1.45)

    # Left title block
    add_text(s, Inches(0.75), Inches(0.72), Inches(7.2), Inches(0.35),
             "MAJOR PROJECT  •  GROUP 03  •  5TH SEMESTER (CSE)", size=11.5, color=VIOLET, bold=True)
    add_text(s, Inches(0.75), Inches(1.22), Inches(7.3), Inches(1.55),
             "Campus Reward\nSystem (CRS)", size=46, color=INDIGO, bold=True, line_spacing=1.08)
    add_text(s, Inches(0.75), Inches(2.86), Inches(7.2), Inches(0.6),
             "Blockchain-based ERC-20 token & MetaMask-connected portal for\ntransparent student achievement rewards.",
             size=14, color=TEXT_MUTED, line_spacing=1.35)

    # College & Faculty badge
    add_rect(s, Inches(0.75), Inches(3.62), Inches(7.25), Inches(0.88), BG_SOFT, border_color=BORDER, rounded=True)
    add_rect(s, Inches(0.75), Inches(3.62), Inches(0.08), Inches(0.88), VIOLET)
    add_text(s, Inches(1.0), Inches(3.74), Inches(6.8), Inches(0.34),
             "BANSAL INSTITUTE OF SCIENCE AND TECHNOLOGY, BHOPAL",
             size=12.5, color=INDIGO, bold=True)
    add_text(s, Inches(1.0), Inches(4.08), Inches(6.8), Inches(0.3),
             "Dept. of Computer Science & Engineering   |   Faculty Guide: Sir Sreeman K",
             size=11, color=TEXT_MUTED)

    # Team table card
    add_text(s, Inches(0.75), Inches(4.74), Inches(6.5), Inches(0.3),
             "SUBMITTED BY — GROUP 03", size=10.5, color=VIOLET, bold=True)
    t_shape = s.shapes.add_table(5, 3, Inches(0.75), Inches(5.06), Inches(7.25), Inches(1.88))
    style_table(
        t_shape.table,
        [2.35, 1.85, 3.05],
        ["Student Name", "Enrollment No.", "Primary Contribution"],
        [
            ["SHOURY THAKUR", "0112CS241184", "Smart contract & architecture"],
            ["VANSH VISHWAY", "0112CS241219", "Hardhat tests & deployment evidence"],
            ["SOURABH RAJAK", "0112CS241196", "Frontend UI & MetaMask / Ethers.js"],
            ["YASH GHOSH", "0112CS241229", "Achievement flow, report & PPTX"],
        ],
        font_size=10
    )

    # =========================================================================
    # SLIDE 2 — INTRODUCTION
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "01 / Introduction", "What is the Campus Reward System?",
               "Turning campus achievements into verifiable, test-network ERC-20 reward credits", 2)

    add_accent_card(s, Inches(0.65), Inches(1.85), Inches(3.8), Inches(3.5), "Reward Coordinator", [
        "Holds the initial 1,000,000 CRS treasury supply.",
        "Distributes tokens for recognized student achievements.",
        "Grants and revokes spending limits for mentors."
    ], accent=VIOLET)

    add_accent_card(s, Inches(4.77), Inches(1.85), Inches(3.8), Inches(3.5), "Student Achiever", [
        "Connects MetaMask wallet directly in browser.",
        "Checks live CRS balance and transaction receipts.",
        "Voluntarily transfers CRS tokens peer-to-peer."
    ], accent=INDIGO)

    add_accent_card(s, Inches(8.88), Inches(1.85), Inches(3.8), Inches(3.5), "Mentor Delegate", [
        "Receives an explicit CRS allowance from coordinator.",
        "Moves treasury tokens only up to approved limit.",
        "Cannot overspend or access unapproved funds."
    ], accent=TEAL)

    add_callout(s, Inches(5.78),
                "Educational test-only prototype: uses dedicated test wallets & test ETH only. No personal data or real funds are handled.")

    # =========================================================================
    # SLIDE 3 — PROBLEM STATEMENT
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "01 / Problem Statement", "What problem are we solving?",
               "Comparing fragmented manual tracking with an auditable ERC-20 ledger", 3)

    add_accent_card(s, Inches(0.65), Inches(1.88), Inches(3.82), Inches(3.55), "Before (Manual Process)", [
        "Awards scattered across paper certificates and separate Google forms.",
        "Students lack a single place to verify total earned credits.",
        "Coordinators cannot easily audit or reconcile historical payouts."
    ], accent=CRIMSON, fill=RGBColor(0xFF, 0xF7, 0xF7))

    add_accent_card(s, Inches(4.76), Inches(1.88), Inches(3.82), Inches(3.55), "Proposed CRS Solution", [
        "Fixed-supply OpenZeppelin ERC-20 token on Ethereum testnets.",
        "Browser DApp powered by Ethers.js v6 and MetaMask signing.",
        "Category-tagged achievement reward workflow with preview & cancel."
    ], accent=VIOLET, fill=VIOLET_SOFT)

    add_accent_card(s, Inches(8.87), Inches(1.88), Inches(3.82), Inches(3.55), "After (Verifiable State)", [
        "Instant live balance lookup for any public wallet address.",
        "Immutable transaction hashes & gas receipts on-chain.",
        "Enforceable delegated allowances with instant revocation."
    ], accent=TEAL, fill=TEAL_BG)

    add_callout(s, Inches(5.82),
                "Honest scope: an on-chain transfer proves token movement only — it does not independently prove that an offline activity occurred.",
                fill_color=AMBER_BG, text_color=AMBER)

    # =========================================================================
    # SLIDE 4 — PROJECT OBJECTIVES
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "01 / Project Scope", "Project Objectives",
               "Nine measurable capabilities engineered end-to-end across contract, web UI, and verification", 4)

    objectives = [
        ("01", "MetaMask Connection", "Connect/disconnect, account & chain change listeners, stale-config detection."),
        ("02", "Live Token Dashboard", "Display token name, symbol, 1,000,000 supply, and connected wallet balance."),
        ("03", "Direct CRS Transfer", "Validated peer-to-peer ERC-20 transfers with pre-flight balance checks."),
        ("04", "Approval & Allowance", "Grant spending permissions to mentors and query remaining limits gas-free."),
        ("05", "Delegated Transfers", "Move treasury tokens via transferFrom() strictly within approved limit."),
        ("06", "Allowance Revocation", "Reset any delegate's allowance immediately back to zero via approve(spender, 0)."),
        ("07", "Achievement Rewards", "Volunteering, Academic Participation & Mentoring with preview/confirm/cancel."),
        ("08", "Audit History", "Session-stored activity feed, optional on-chain Transfer event sync."),
        ("09", "Etherscan Verification", "Automatic Sepolia explorer links for contracts and confirmed transactions."),
    ]
    for idx, (num, head, desc) in enumerate(objectives):
        col = idx % 3
        row = idx // 3
        x = Inches(0.65 + col * 4.10)
        y = Inches(1.80 + row * 1.56)
        add_rect(s, x, y, Inches(3.84), Inches(1.36), BG_SOFT, border_color=BORDER, rounded=True)
        badge = add_rect(s, x + Inches(0.18), y + Inches(0.18), Inches(0.50), Inches(0.36), VIOLET, rounded=True)
        add_text(s, x + Inches(0.18), y + Inches(0.18), Inches(0.50), Inches(0.36),
                 num, size=10.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + Inches(0.80), y + Inches(0.20), Inches(2.9), Inches(0.34),
                 head, size=13.5, color=INDIGO, bold=True)
        add_text(s, x + Inches(0.18), y + Inches(0.64), Inches(3.48), Inches(0.6),
                 desc, size=10.8, color=TEXT_MUTED, line_spacing=1.25)

    # =========================================================================
    # SLIDE 5 — TECHNOLOGIES USED
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "02 / Technology Stack", "Technologies & Pinned Versions",
               "Reproducible toolchain following the exact student practical specification", 5)

    t_shape = s.shapes.add_table(9, 3, Inches(0.65), Inches(1.82), Inches(12.03), Inches(4.15))
    style_table(
        t_shape.table,
        [2.7, 2.85, 6.48],
        ["Layer / Technology", "Version Used", "Role in Campus Reward System"],
        [
            ["Solidity", "0.8.20 (paris EVM)", "Implements the ERC-20 smart contract CampusRewardToken.sol"],
            ["OpenZeppelin Contracts", "5.2.0", "Provides audited ERC20 base implementation and custom errors"],
            ["Hardhat + hardhat-ethers", "2.26.3 / 3.0.8", "Compiles contracts, runs local chain (31337), tests & deploys"],
            ["Ethers.js", "6.13.5", "BrowserProvider, Signer, formatting, and contract calls"],
            ["Chai", "Latest dev", "Assertion library for all 13 automated smart contract tests"],
            ["HTML5 / CSS3 / JS + Vite", "Vite 8.x (ES Modules)", "Bright responsive academic dashboard & static build pipeline"],
            ["MetaMask & Sepolia", "Chain ID 11155111", "Test wallet signing, public testnet execution & Etherscan links"],
            ["GitHub & Vercel", "Cloud Hosting", "Safe source control (.env ignored) & static public hosting"],
        ],
        font_size=11
    )

    add_callout(s, Inches(6.22),
                "Note: Project brief recommends Node.js 22.x LTS; local build, compilation, and all 13 tests were also verified cleanly on Node v24.15.0.")

    # =========================================================================
    # SLIDE 6 — SYSTEM ARCHITECTURE
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "03 / System Architecture", "Four-Layer Web3 Architecture",
               "Zero custom backend or database required — blockchain state is read directly via RPC", 6)

    arch_img = os.path.join(FIG_DIR, "architecture.png")
    if os.path.exists(arch_img):
        s.shapes.add_picture(arch_img, Inches(0.65), Inches(1.78), width=Inches(12.03))

    add_callout(s, Inches(6.18),
                "Public ABI & address config is regenerated automatically into frontend/contract-config.json by scripts/deploy.js — zero secrets exposed.")

    # =========================================================================
    # SLIDE 7 — ERC-20 SMART CONTRACT
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "04 / Smart Contract", "CampusRewardToken.sol (ERC-20)",
               "Minimal, fixed-supply OpenZeppelin implementation with zero unnecessary attack surface", 7)

    # Code panel
    add_rect(s, Inches(0.65), Inches(1.85), Inches(6.95), Inches(3.8), INDIGO, rounded=True)
    add_text(s, Inches(0.95), Inches(2.05), Inches(6.35), Inches(0.32),
             "contracts/CampusRewardToken.sol", size=10.5, color=RGBColor(0xC4, 0xB5, 0xFD), bold=True, font=FONT_MONO)
    code = (
        "// SPDX-License-Identifier: MIT\n"
        "pragma solidity 0.8.20;\n\n"
        'import "@openzeppelin/contracts/token/ERC20/ERC20.sol";\n\n'
        "contract CampusRewardToken is ERC20 {\n\n"
        '    constructor() ERC20("Campus Reward System", "CRS") {\n'
        "        _mint(msg.sender, 1_000_000 * 10 ** decimals());\n"
        "    }\n"
        "}"
    )
    add_text(s, Inches(0.95), Inches(2.50), Inches(6.35), Inches(2.85),
             code, size=12, color=WHITE, font=FONT_MONO, line_spacing=1.35)

    # Spec panel
    add_accent_card(s, Inches(7.90), Inches(1.85), Inches(4.78), Inches(3.8), "Token Specification", [
        ("Token Name", "Campus Reward System"),
        ("Symbol / Ticker", "CRS"),
        ("Decimals", "18 (standard precision)"),
        ("Total Supply", "1,000,000 CRS (fixed)"),
        ("Initial Holder", "Deployer wallet (msg.sender)"),
        ("Omitted by Spec", "No external mint, burn, payable checkout, or custom owner"),
    ], accent=VIOLET)

    add_callout(s, Inches(5.96),
                "Compiler Output: Compiled 6 Solidity files successfully (evm target: paris)  •  Deploy Gas: 973,217 gas  •  Deploy Fee (local): 0.001078 ETH",
                fill_color=TEAL_BG, text_color=TEAL)

    # =========================================================================
    # SLIDE 8 — HARDHAT TESTING (13 PASSING)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "05 / Automated Testing", "Hardhat & Chai Test Suite (13 / 13 Passing)",
               "Covers all 11 required checks, zero-address rejection, and full three-wallet scenario", 8)

    t_shape = s.shapes.add_table(8, 3, Inches(0.65), Inches(1.82), Inches(12.03), Inches(3.98))
    style_table(
        t_shape.table,
        [1.1, 7.63, 3.3],
        ["Test #", "Assertion Verified in CampusRewardToken.test.js", "Result"],
        [
            ["1 – 3", "Token name = Campus Reward System, symbol = CRS, decimals = 18", "PASS (3 / 3)"],
            ["4 – 5", "Fixed total supply = 1,000,000 CRS assigned entirely to deployer", "PASS (2 / 2)"],
            ["6 – 7", "Direct transfer updates balances; exceeding balance reverts", "PASS (2 / 2)"],
            ["8 – 9", "approve() sets limit without moving tokens; transferFrom() deducts allowance", "PASS (2 / 2)"],
            ["10", "Delegated transfer exceeding remaining allowance (21 > 20) reverts", "PASS (1 / 1)"],
            ["11", "Owner revokes spender allowance back to zero via approve(spender, 0)", "PASS (1 / 1)"],
            ["12 – 13", "Zero-address transfer reverts + full mandatory A/B/C three-wallet scenario", "PASS (2 / 2)"],
        ],
        font_size=11
    )

    add_callout(s, Inches(6.08),
                "Authentic CLI result: npx hardhat test  →  13 passing (2s)  |  Full raw log archived in docs/TEST_OUTPUT.txt",
                fill_color=TEAL_BG, text_color=TEAL)

    # =========================================================================
    # SLIDE 9 — METAMASK & ORIGINAL DASHBOARD UI
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "06 / Frontend & MetaMask", "Bright Academic Dashboard & Wallet Integration",
               "Original responsive violet/indigo UI built with HTML, CSS, JavaScript, Vite & Ethers.js v6", 9)

    add_accent_card(s, Inches(0.65), Inches(1.85), Inches(5.85), Inches(3.85), "Dashboard Sections (5 Tabs)", [
        ("Achievement Dashboard", "KPI summary strip, hero contract card, 3 category tiles & session milestones."),
        ("Issue Reward", "Category selector, student input, preview/confirm/cancel & receipt card."),
        ("Wallet & Balance", "Direct transfer CRS form + gas-free wallet balance lookup."),
        ("Mentor Allowance", "Approve, check allowance, transferFrom & revoke controls."),
        ("History", "Session audit log, optional event sync & Sepolia Etherscan links."),
    ], accent=VIOLET)

    add_accent_card(s, Inches(6.82), Inches(1.85), Inches(5.86), Inches(3.85), "Resilience & MetaMask Safety", [
        ("Account & Network Listeners", "Live updates on accountsChanged and chainChanged events."),
        ("Stale Config Detection", "Calls eth_getCode() to warn if local Hardhat node restarted."),
        ("Duplicate Write Lock", "Disables write buttons while a transaction awaits confirmation."),
        ("Friendly Error Decoding", "Handles 4001 reject, insufficient balance/allowance & wrong chain."),
        ("One-Click Extras", "Switch to Sepolia/Localhost & Add CRS to MetaMask (watchAsset)."),
    ], accent=INDIGO)

    add_callout(s, Inches(6.0),
                "Responsive breakpoints tested for desktop, tablet & phone layouts (1024px / 768px / 480px) • Vite production build: 719 ms.")

    # =========================================================================
    # SLIDE 10 — CRS TRANSFER DEMONSTRATION (REAL LOCAL TX EVIDENCE)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "07 / Live Demonstration", "Mandatory Three-Wallet Transfer & Validation",
               "Actual on-chain results captured from Hardhat Localhost (Chain ID 31337) via scripts/verify-local.js", 10)

    t_shape = s.shapes.add_table(8, 6, Inches(0.65), Inches(1.82), Inches(12.03), Inches(3.98))
    style_table(
        t_shape.table,
        [3.15, 1.45, 1.25, 1.15, 1.35, 3.68],
        ["Operation", "A (CRS)", "B (CRS)", "C (CRS)", "Allow(A→B)", "Block / Outcome"],
        [
            ["Initial Deploy", "1,000,000", "0", "0", "0", "Block #1 • 973,217 gas"],
            ["A transfers 100 to B", "999,900", "100", "0", "0", "Block #2 • 52,222 gas"],
            ["A approves B for 50", "999,900", "100", "0", "50", "Block #3 • 46,964 gas"],
            ["B sends 30 (A → C)", "999,870", "100", "30", "20", "Block #4 • 58,464 gas"],
            ["B tries 21 more", "999,870", "100", "30", "20", "REVERT: InsufficientAllowance"],
            ["C tries to send 31", "999,870", "100", "30", "20", "REVERT: InsufficientBalance"],
            ["A revokes B (0)", "999,870", "100", "30", "0", "Block #7 • 24,980 gas"],
        ],
        font_size=10.3
    )

    add_callout(s, Inches(6.08),
                "Invariant preserved: Total supply remained exactly 1,000,000.0 CRS across all valid and rejected operations.")

    # =========================================================================
    # SLIDE 11 — APPROVAL & DELEGATED TRANSFER
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "08 / ERC-20 Mechanics", "Delegated Spending: Permission, Not Payment",
               "How mentor allowance enforces safe spending limits without transferring custody upfront", 11)

    del_img = os.path.join(FIG_DIR, "delegation_lifecycle.png")
    if os.path.exists(del_img):
        s.shapes.add_picture(del_img, Inches(0.65), Inches(1.88), width=Inches(7.75))

    add_accent_card(s, Inches(8.70), Inches(1.88), Inches(3.98), Inches(3.75), "Key Security Lesson", [
        ("No Immediate Transfer", "approve(B, 50) leaves A = 999,900 and B = 100."),
        ("Spends Owner's Balance", "transferFrom(A, C, 30) deducts from A, not B."),
        ("Enforced Cap", "Attempting 21 with 20 left triggers ERC20InsufficientAllowance."),
        ("Instant Revocation", "approve(B, 0) removes remaining access in 24,980 gas."),
    ], accent=VIOLET)

    add_callout(s, Inches(5.96),
                "Verified real revert: ERC20InsufficientAllowance('0x7099…79C8', 20e18, 21e18) — zero state mutation.")

    # =========================================================================
    # SLIDE 12 — ACHIEVEMENT REWARD SYSTEM (GROUP FEATURE)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "09 / Group-Specific Feature", "Campus Achievement Rewards Workflow",
               "Category-tagged award distribution with mandatory Preview → Confirm / Cancel safeguard", 12)

    # 3 category pills across top
    cats = [
        ("1. Volunteering", "10 CRS suggested", "Drives, outreach & service", VIOLET),
        ("2. Academic Participation", "20 CRS suggested", "Hackathons, seminars & labs", INDIGO),
        ("3. Mentoring", "15 CRS suggested", "Peer tutoring & onboarding", TEAL),
    ]
    for i, (t, amt, sub, acc) in enumerate(cats):
        x = Inches(0.65 + i * 4.10)
        add_rect(s, x, Inches(1.78), Inches(3.84), Inches(1.18), BG_SOFT, border_color=BORDER, rounded=True)
        add_rect(s, x, Inches(1.78), Inches(3.84), Inches(0.08), acc)
        add_text(s, x + Inches(0.22), Inches(1.98), Inches(3.4), Inches(0.32),
                 t, size=14, color=INDIGO, bold=True)
        add_text(s, x + Inches(0.22), Inches(2.34), Inches(3.4), Inches(0.45),
                 f"{amt}  •  {sub}", size=10.8, color=TEXT_MUTED)

    ach_img = os.path.join(FIG_DIR, "achievement_outcome.png")
    if os.path.exists(ach_img):
        s.shapes.add_picture(ach_img, Inches(0.65), Inches(3.22), width=Inches(7.35))

    add_accent_card(s, Inches(8.28), Inches(3.22), Inches(4.40), Inches(2.75), "Verified Test Evidence", [
        ("Confirmed Award", "Volunteering 10 CRS → Account D (Block #8, 52,210 gas)."),
        ("Cancelled Award", "Academic 20 CRS previewed & cancelled → zero tx sent."),
        ("On-Chain Check", "Account D stayed strictly at 10.0 CRS."),
    ], accent=TEAL, fill=TEAL_BG)

    add_callout(s, Inches(6.14),
                "Interface-only label disclosure: categories are stored in browser sessionStorage; each confirmed award runs a real ERC-20 transfer().",
                fill_color=AMBER_BG, text_color=AMBER)

    # =========================================================================
    # SLIDE 13 — SEPOLIA & VERCEL DEPLOYMENT
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "10 / Deployment", "Local Evidence & Sepolia / Vercel Readiness",
               "Clean separation between private credentials (.env) and public hosting artifacts", 13)

    add_accent_card(s, Inches(0.65), Inches(1.85), Inches(5.85), Inches(3.75), "Local Hardhat (Verified)", [
        ("Chain ID", "31337 (http://127.0.0.1:8545)"),
        ("Contract Address", "0x5FbDB2315678afecb367f032d93F642f64180aa3"),
        ("Deployment Block", "Block #1  •  973,217 gas"),
        ("Deploy Fee", "0.00107776 ETH (@ 1.107 gwei)"),
        ("Tx Hash", "0xc89236e9…aef1c643040c"),
        ("Evidence File", "docs/LOCAL_EVIDENCE.md"),
    ], accent=TEAL, fill=TEAL_BG)

    add_accent_card(s, Inches(6.82), Inches(1.85), Inches(5.86), Inches(3.75), "Sepolia, GitHub & Vercel (Ready)", [
        ("Hardhat Config", "Chain ID 11155111 reads SEPOLIA_RPC_URL & PRIVATE_KEY from .env"),
        ("Deploy Command", "npx hardhat run scripts/deploy.js --network sepolia"),
        ("Auto Config", "deploy.js updates frontend/contract-config.json safely"),
        ("Explorer Links", "Auto-links sepolia.etherscan.io/tx/<hash>"),
        ("Vercel Config", "vercel.json → build: npm run build, out: frontend/dist"),
        ("Safe Repo", ".gitignore excludes .env, node_modules, artifacts, cache"),
    ], accent=VIOLET)

    add_callout(s, Inches(5.96),
                "Security reminder: Never commit .env, private keys, or seed phrases to GitHub. Local Hardhat keys must never be used on public networks.")

    # =========================================================================
    # SLIDE 14 — RESULTS & LIMITATIONS
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "11 / Analysis", "Gas Results & Honest Limitations",
               "Measured execution cost on Hardhat Localhost alongside transparent prototype boundaries", 14)

    gas_img = os.path.join(FIG_DIR, "gas_metrics.png")
    if os.path.exists(gas_img):
        s.shapes.add_picture(gas_img, Inches(0.65), Inches(1.85), width=Inches(7.75))

    add_accent_card(s, Inches(8.68), Inches(1.85), Inches(4.0), Inches(3.8), "Key Limitations", [
        ("Off-Chain Labels", "Achievement tags live in sessionStorage, not verified on-chain."),
        ("Single Treasury Key", "Initial 1M CRS rests in one deployer wallet (no multisig)."),
        ("Session History", "Browser tab close clears sessionStorage (mitigated by Event Sync)."),
        ("Testnet Scope", "Built strictly for educational test ETH demos, not real currency."),
    ], accent=AMBER, fill=AMBER_BG)

    add_callout(s, Inches(5.96),
                "Summary: Revoking an allowance is the cheapest write (24,980 gas); delegated transferFrom is the highest routine write (58,464 gas).")

    # =========================================================================
    # SLIDE 15 — CONCLUSION & FUTURE SCOPE
    # =========================================================================
    s = prs.slides.add_slide(blank)
    add_chrome(s, "12 / Conclusion", "Conclusion & Future Enhancements",
               "Complete end-to-end educational ERC-20 prototype ready for demonstration & viva", 15)

    add_accent_card(s, Inches(0.65), Inches(1.85), Inches(5.85), Inches(3.65), "What We Delivered", [
        "Fixed-supply OpenZeppelin ERC-20 contract (1,000,000 CRS).",
        "13 / 13 passing automated Hardhat/Chai contract tests.",
        "Verified local deployment with real hashes, gas & revert logs.",
        "Bright, responsive academic dashboard with MetaMask + Ethers v6.",
        "Complete Achievement Rewards flow (Volunteering / Academic / Mentoring).",
        "Clean documentation: README.md, Project Report & 15-slide PPTX.",
    ], accent=TEAL, fill=TEAL_BG)

    add_accent_card(s, Inches(6.82), Inches(1.85), Inches(5.86), Inches(3.65), "Future Scope", [
        "On-chain achievement events or EAS/IPFS credential attestations.",
        "Multi-signature treasury wallet (e.g., Safe) for faculty governance.",
        "Persistent subgraph/indexer for cross-device student transcripts.",
        "Privacy-preserving campus SSO linking without exposing PII on-chain.",
    ], accent=VIOLET)

    # Thank you banner
    add_rect(s, Inches(0.65), Inches(5.78), Inches(12.03), Inches(0.88), INDIGO, rounded=True)
    add_text(s, Inches(0.95), Inches(5.88), Inches(11.4), Inches(0.38),
             "Thank You!  —  Questions & Live Demonstration",
             size=18, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.95), Inches(6.28), Inches(11.4), Inches(0.28),
             "Group 03: Shoury Thakur • Vansh Vishway • Sourabh Rajak • Yash Ghosh   |   BIST Bhopal   |   Guide: Sir Sreeman K",
             size=10.5, color=RGBColor(0xDD, 0xD6, 0xFE), align=PP_ALIGN.CENTER)

    prs.save(OUT_PATH)
    print("Saved 15-slide PPTX to:", OUT_PATH)


if __name__ == "__main__":
    build()
