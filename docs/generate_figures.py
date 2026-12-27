"""Generate crisp academic diagrams (architecture, wireframe, delegation chart,
and 3-wallet test state chart) for the CRS Project Report and PPTX."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

OUT_DIR = r"C:\Users\ASUS\Documents\CAMPUS REWARD SYSTEM(CRS) [ blockchain ]\docs\figures"
os.makedirs(OUT_DIR, exist_ok=True)

# Brand palette matching the web dashboard & project brief
INDIGO = "#241357"
INDIGO_MID = "#3A2378"
VIOLET = "#6D28D9"
VIOLET_LIGHT = "#EDE9FE"
BG_SOFT = "#F6F5FC"
BORDER = "#C9BCE9"
TEXT_DARK = "#1F1B2E"
TEXT_MUTED = "#5D5675"
TEAL = "#0F766E"
TEAL_BG = "#E6F7F5"
GRAY_BAR = "#DCD8EA"


def draw_architecture():
    fig, ax = plt.subplots(figsize=(11, 4.4), dpi=220)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.4)
    ax.axis("off")

    boxes = [
        (0.35, 1.55, 2.05, 1.75, "1", "User / Roles",
         "Reward Coordinator\nStudent Achiever\nMentor Delegate", "#F6F5FC", VIOLET),
        (2.95, 1.55, 2.25, 1.75, "2", "Web UI + Ethers.js",
         "HTML / CSS / JS (Vite)\nEthers.js v6\nSession History & Validation", "#F2EEFC", INDIGO_MID),
        (5.75, 1.55, 2.05, 1.75, "3", "MetaMask Wallet",
         "Account Selection\nNetwork Verification\nTransaction Signing", "#F6F5FC", VIOLET),
        (8.35, 1.55, 2.30, 1.75, "4", "ERC-20 Contract",
         "CampusRewardToken.sol\nOpenZeppelin 5.2.0\nHardhat / Sepolia", "#EDE9FE", INDIGO),
    ]

    for x, y, w, h, num, title, desc, fill, accent in boxes:
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.16",
                               facecolor=fill, edgecolor=accent, linewidth=2.0)
        ax.add_patch(patch)
        # Step badge
        circ = Circle((x + 0.25, y + h + 0.34), 0.22, facecolor=accent, edgecolor="none")
        ax.add_patch(circ)
        ax.text(x + 0.25, y + h + 0.34, num, color="white", fontsize=11,
                fontweight="bold", ha="center", va="center")
        ax.text(x + w / 2, y + h - 0.38, title, color=INDIGO, fontsize=11.5,
                fontweight="bold", ha="center", va="center")
        ax.text(x + w / 2, y + 0.62, desc, color=TEXT_MUTED, fontsize=8.8,
                ha="center", va="center", linespacing=1.45)

    # Forward arrows
    for x1, x2 in [(2.48, 2.87), (5.28, 5.67), (7.88, 8.27)]:
        arr = FancyArrowPatch((x1, 2.42), (x2, 2.42),
                              arrowstyle="-|>,head_length=8,head_width=5",
                              linewidth=2.2, color=VIOLET)
        ax.add_patch(arr)

    # Return RPC feedback arrow
    ret = FancyArrowPatch((9.50, 1.38), (4.05, 1.38),
                          connectionstyle="arc3,rad=0.14",
                          arrowstyle="-|>,head_length=8,head_width=5",
                          linewidth=1.8, linestyle="--", color=TEAL)
    ax.add_patch(ret)
    ax.text(6.75, 0.72, "RPC Provider returns live state, balances, allowances & transaction receipts",
            color=TEAL, fontsize=9.2, fontweight="bold", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.35", facecolor=TEAL_BG, edgecolor="#5EEAD4", linewidth=1))

    # Static hosting note
    ax.text(5.5, 0.22,
            "Vercel hosts the static frontend bundle (frontend/dist)  |  Smart contract executes independently on Ethereum (31337 / 11155111)",
            color=TEXT_MUTED, fontsize=8.3, ha="center", va="center")

    fig.tight_layout(pad=0.2)
    fig.savefig(os.path.join(OUT_DIR, "architecture.png"), dpi=220, bbox_inches="tight")
    plt.close(fig)


def draw_delegation_chart():
    fig, ax = plt.subplots(figsize=(8.6, 3.6), dpi=220)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    labels = ["After Revocation\n(approve(B, 0))", "After B Spends 30\n(transferFrom)", "Initial Approval\n(approve(B, 50))"]
    values = [0, 20, 50]
    colors = [GRAY_BAR, VIOLET, INDIGO]

    # Background capacity bars
    ax.barh(labels, [50, 50, 50], color=VIOLET_LIGHT, height=0.52, edgecolor="none", zorder=1)
    bars = ax.barh(labels, values, color=colors, height=0.52, edgecolor="none", zorder=2)

    for bar, val in zip(bars, values):
        text_x = val + 1.4 if val < 42 else val - 1.6
        color = INDIGO if val < 42 else "white"
        ha = "left" if val < 42 else "right"
        ax.text(text_x, bar.get_y() + bar.get_height() / 2, f"{val} CRS",
                va="center", ha=ha, fontsize=11, fontweight="bold", color=color, zorder=3)

    ax.set_xlim(0, 58)
    ax.set_xlabel("Remaining Allowance Granted by Account A to Account B (CRS)", fontsize=9.5, color=TEXT_MUTED, labelpad=8)
    ax.set_title("Delegated Spending Limit Lifecycle (Verified on Hardhat Localhost)", fontsize=12, fontweight="bold", color=INDIGO, pad=12)
    ax.tick_params(axis="y", labelsize=9.8, colors=TEXT_DARK)
    ax.tick_params(axis="x", labelsize=9, colors=TEXT_MUTED)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)
    ax.grid(axis="x", linestyle=":", color=BORDER, zorder=0)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "delegation_lifecycle.png"), dpi=220, bbox_inches="tight")
    plt.close(fig)


def draw_achievement_outcome():
    fig, ax = plt.subplots(figsize=(7.6, 3.2), dpi=220)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    labels = ["Cancelled Award\n(Academic 20 CRS)", "After Confirmed\n(Volunteering 10 CRS)", "Before Award\n(Account D)"]
    vals = [10, 10, 0]
    colors = [TEAL, VIOLET, GRAY_BAR]

    ax.barh(labels, [14, 14, 14], color=BG_SOFT, height=0.5, zorder=1)
    bars = ax.barh(labels, vals, color=colors, height=0.5, zorder=2)

    notes = ["10 CRS (0 change!)", "10 CRS (+10)", "0 CRS"]
    for bar, val, note in zip(bars, vals, notes):
        ax.text(val + 0.35, bar.get_y() + bar.get_height() / 2, note,
                va="center", ha="left", fontsize=10, fontweight="bold", color=INDIGO, zorder=3)

    ax.set_xlim(0, 16.5)
    ax.set_xlabel("Student Recipient Balance — Account D (CRS)", fontsize=9.5, color=TEXT_MUTED, labelpad=8)
    ax.set_title("Achievement Reward Acceptance Test (On-Chain Balance Verification)", fontsize=11.5, fontweight="bold", color=INDIGO, pad=10)
    ax.tick_params(axis="y", labelsize=9.5, colors=TEXT_DARK)
    ax.tick_params(axis="x", labelsize=9, colors=TEXT_MUTED)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)
    ax.grid(axis="x", linestyle=":", color=BORDER, zorder=0)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "achievement_outcome.png"), dpi=220, bbox_inches="tight")
    plt.close(fig)


def draw_gas_chart():
    fig, ax = plt.subplots(figsize=(8.6, 3.6), dpi=220)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    ops = ["Revoke\nAllowance", "Approve\n50 CRS", "Award\n10 CRS", "Transfer\n100 CRS", "Delegated\nTransfer (30)"]
    gas = [24980, 46964, 52210, 52222, 58464]
    colors = [TEAL, INDIGO_MID, "#7C3AED", VIOLET, INDIGO]

    bars = ax.bar(ops, gas, color=colors, width=0.55, zorder=2)
    for bar, g in zip(bars, gas):
        ax.text(bar.get_x() + bar.get_width() / 2, g + 1400, f"{g:,}",
                ha="center", va="bottom", fontsize=9.3, fontweight="bold", color=INDIGO)

    ax.set_ylim(0, 70000)
    ax.set_ylabel("Gas Used (Units)", fontsize=9.5, color=TEXT_MUTED)
    ax.set_title("Actual Gas Consumption per CRS Operation (Hardhat Localhost — Deploy: 973,217 gas)",
                 fontsize=10.8, fontweight="bold", color=INDIGO, pad=10)
    ax.tick_params(axis="x", labelsize=9.2, colors=TEXT_DARK)
    ax.tick_params(axis="y", labelsize=8.8, colors=TEXT_MUTED)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)
    ax.grid(axis="y", linestyle=":", color=BORDER, zorder=0)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "gas_metrics.png"), dpi=220, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    draw_architecture()
    draw_delegation_chart()
    draw_achievement_outcome()
    draw_gas_chart()
    print("Generated all figures in:", OUT_DIR)
