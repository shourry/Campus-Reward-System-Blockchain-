"""Generate the final 20-page academic Project Report (HTML -> PDF via headless Edge)
embedding all real Sepolia screenshots, figures, contract code, and authentic evidence."""

import html
import os
import pathlib
import subprocess

ROOT = pathlib.Path(r"C:\Users\ASUS\Documents\CAMPUS REWARD SYSTEM(CRS) [ blockchain ]")
DOCS = ROOT / "docs"
SHOTS = DOCS / "Screenshots"
FIGS = DOCS / "figures"
HTML_OUT = DOCS / "Campus_Reward_System_Final_Report.html"
PDF_OUT = DOCS / "Campus_Reward_System_Final_Report.pdf"


def uri(path_obj: pathlib.Path) -> str:
    return path_obj.resolve().as_uri()


def read_escaped(path_obj: pathlib.Path) -> str:
    return html.escape(path_obj.read_text(encoding="utf-8"))


sol_code = read_escaped(ROOT / "contracts" / "CampusRewardToken.sol")
config_code = read_escaped(ROOT / "hardhat.config.js")
deploy_code = read_escaped(ROOT / "scripts" / "deploy.js")
test_out = read_escaped(DOCS / "TEST_OUTPUT.txt")

# Image URIs (real screenshots + generated diagrams)
fig_arch = uri(FIGS / "architecture.png")
fig_del = uri(FIGS / "delegation_lifecycle.png")
fig_ach = uri(FIGS / "achievement_outcome.png")
fig_gas = uri(FIGS / "gas_metrics.png")
logo_bgi = uri(FIGS / "bgi_logo.png")
logo_rgpv = uri(FIGS / "rgpv_logo.png")

shot_dash = uri(SHOTS / "Screenshot 2026-12-29 202112.png")
shot_tx = uri(SHOTS / "Direct transfer ( 100 CRS from A TO B ).png")
shot_bal = uri(SHOTS / "Balance lookup.png")
shot_mentor = uri(SHOTS / "Screenshot 2026-12-29 225007.png")
shot_approve = uri(SHOTS / "approve(50 CRS) + Allowance lookup(50 CRS).png")
shot_reject = uri(SHOTS / "Rejected attempt.png")
shot_revoke = uri(SHOTS / "revoke allowance.png")
shot_receipt = uri(SHOTS / "Screenshot 2026-12-29 231031.png")
shot_history = uri(SHOTS / "confirm+cancel+history.png")
shot_etherscan = uri(SHOTS / "sepolia etherscan verification.png")
shot_tests = uri(SHOTS / "hardhat automated tests.png")

report_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>Campus Reward System (CRS) — Final Project Report</title>
<style>
  @page {{
    size: A4;
    margin: 11mm 13mm 13mm 13mm;
    @bottom-left {{
      content: "Campus Reward System (CRS)  •  Group 03  •  BIST Bhopal";
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 7.5pt;
      color: #6b6482;
    }}
    @bottom-right {{
      content: "Page " counter(page);
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 7.5pt;
      font-weight: 700;
      color: #6d28d9;
    }}
  }}

  @page :first {{
    @bottom-left {{ content: none; }}
    @bottom-right {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}

  body {{
    font-family: "Segoe UI", system-ui, -apple-system, Arial, sans-serif;
    color: #1f1b2e;
    font-size: 8.5pt;
    line-height: 1.36;
    margin: 0;
    padding: 0;
    background: #ffffff;
  }}

  .page {{
    page-break-after: always;
    position: relative;
  }}
  .page:last-child {{
    page-break-after: auto;
  }}

  /* Cover */
  .cover-wrap {{
    border: 2px solid #dcd4f0;
    border-top: 14px solid #241357;
    border-radius: 10px;
    padding: 34px 32px 28px 32px;
    background: linear-gradient(160deg, #f6f4ff 0%, #ffffff 65%);
    min-height: 262mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .cover-top {{ text-align: center; }}
  .cover-header-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    margin-bottom: 6px;
  }}
  .cover-logo {{
    width: 80px;
    height: 80px;
    object-fit: contain;
    flex-shrink: 0;
    border-radius: 50%;
    background: #ffffff;
    padding: 3px;
    border: 1px solid #e3ddf4;
  }}
  .cover-header-text {{
    flex: 1;
    text-align: center;
  }}
  .cover-inst {{
    font-size: 12.2pt;
    font-weight: 800;
    color: #241357;
    letter-spacing: 0.03em;
    text-transform: uppercase;
    line-height: 1.25;
  }}
  .cover-dept {{
    font-size: 9.2pt;
    color: #5d5675;
    margin-top: 4px;
    font-weight: 600;
  }}
  .cover-divider {{
    width: 110px;
    height: 4px;
    background: #6d28d9;
    margin: 18px auto;
    border-radius: 2px;
  }}
  .cover-tag {{
    display: inline-block;
    background: #ede9fe;
    color: #6d28d9;
    font-weight: 700;
    font-size: 8.5pt;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    padding: 5px 14px;
    border-radius: 999px;
    border: 1px solid #c4b5fd;
  }}
  .cover-title {{
    font-size: 30pt;
    font-weight: 800;
    color: #241357;
    line-height: 1.12;
    margin: 16px 0 8px 0;
  }}
  .cover-sub {{
    font-size: 11.2pt;
    color: #5d5675;
    max-width: 500px;
    margin: 0 auto 18px auto;
  }}
  .crs-badge {{
    width: 92px;
    height: 92px;
    border-radius: 50%;
    background: linear-gradient(145deg, #241357, #6d28d9);
    color: #fff;
    font-size: 20pt;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 10px auto 16px auto;
    border: 5px solid #ede9fe;
  }}
  .cover-links {{
    background: #fff;
    border: 1px solid #d5cbed;
    border-left: 5px solid #6d28d9;
    border-radius: 6px;
    padding: 11px 14px;
    font-size: 8.5pt;
    text-align: left;
    margin: 12px 0;
  }}
  .cover-links p {{ margin: 3px 0; word-break: break-all; }}
  .cover-footer {{
    border-top: 1px solid #dcd4f0;
    padding-top: 14px;
    display: flex;
    justify-content: space-between;
    font-size: 9.2pt;
    color: #3a2378;
    font-weight: 600;
  }}

  /* Headings */
  .ch-eyebrow {{
    font-size: 7.8pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #6d28d9;
    margin-bottom: 2px;
  }}
  h1 {{
    font-size: 14.5pt;
    color: #241357;
    margin: 0 0 7px 0;
    padding-bottom: 4px;
    border-bottom: 2px solid #6d28d9;
  }}
  h2 {{
    font-size: 10.3pt;
    color: #241357;
    margin: 8px 0 3px 0;
  }}
  h3 {{
    font-size: 9pt;
    color: #3a2378;
    margin: 6px 0 2px 0;
  }}
  p {{ margin: 0 0 5px 0; text-align: justify; }}
  ul, ol {{ margin: 2px 0 5px 0; padding-left: 17px; }}
  li {{ margin-bottom: 2.2px; }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 4px 0 8px 0;
    font-size: 7.65pt;
  }}
  th {{
    background: #241357;
    color: #fff;
    padding: 4px 6.5px;
    text-align: left;
    font-weight: 600;
  }}
  td {{
    padding: 3.3px 6.5px;
    border-bottom: 1px solid #e3ddf4;
    vertical-align: top;
    word-break: break-word;
  }}
  tr:nth-child(even) td {{ background: #f8f6fc; }}
  tr {{ page-break-inside: avoid; }}

  /* Boxes */
  .callout {{
    background: #f3f0ff;
    border: 1px solid #d5cbed;
    border-left: 4px solid #6d28d9;
    border-radius: 6px;
    padding: 7px 10px;
    margin: 6px 0;
    font-size: 8.1pt;
  }}
  .callout.teal {{
    background: #e6f7f5;
    border-color: #99f6e4;
    border-left-color: #0f766e;
    color: #114b46;
  }}
  .callout.amber {{
    background: #fef3c7;
    border-color: #fcd34d;
    border-left-color: #b45309;
    color: #78350f;
  }}

  /* Code */
  pre {{
    background: #1d1244;
    color: #f3f0ff;
    padding: 7px 10px;
    border-radius: 6px;
    font-family: Consolas, "Courier New", monospace;
    font-size: 6.45pt;
    line-height: 1.3;
    overflow: hidden;
    white-space: pre-wrap;
    word-break: break-word;
    margin: 4px 0 7px 0;
  }}
  code {{
    font-family: Consolas, "Courier New", monospace;
    background: #ede9fe;
    color: #3a2378;
    padding: 0.5px 3px;
    border-radius: 3px;
    font-size: 7.4pt;
  }}

  /* Figures & Screenshots */
  .fig-box {{
    border: 1px solid #dcd4f0;
    border-radius: 7px;
    padding: 6px;
    margin: 5px 0 8px 0;
    background: #fcfbff;
    text-align: center;
    page-break-inside: avoid;
  }}
  .fig-box img {{
    max-width: 100%;
    max-height: 98mm;
    border: 1px solid #e3ddf4;
    border-radius: 4px;
    display: block;
    margin: 0 auto;
  }}
  .fig-box.tall img {{
    max-height: 82mm;
  }}
  .fig-box.compact img {{
    max-height: 55mm;
  }}
  .fig-cap {{
    font-size: 7.5pt;
    color: #4f4868;
    margin-top: 4px;
    font-weight: 600;
    text-align: center;
  }}
  .fig-cap span {{
    color: #6d28d9;
  }}

  .two-col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
  }}
  .mini-card {{
    border: 1px solid #dcd4f0;
    border-top: 3px solid #6d28d9;
    border-radius: 6px;
    padding: 9px 11px;
    background: #fcfbff;
  }}
  .mini-card h3 {{ margin-top: 0; }}
  .sig-row {{
    display: flex;
    justify-content: space-between;
    margin-top: 32px;
    gap: 24px;
  }}
  .sig-box {{
    flex: 1;
    border-top: 1px solid #3a2378;
    padding-top: 6px;
    font-size: 8.5pt;
    text-align: center;
    color: #241357;
    font-weight: 600;
  }}
  .toc-table td {{
    padding: 2.8px 6.5px;
    font-size: 7.7pt;
  }}
  .toc-page {{ text-align: right; font-weight: 700; color: #6d28d9; width: 48px; }}
  .badge-ok {{
    display: inline-block;
    background: #e6f7f5;
    color: #0f766e;
    font-weight: 700;
    font-size: 7.4pt;
    padding: 1px 6px;
    border-radius: 999px;
    border: 1px solid #99f6e4;
  }}
</style>
</head>
<body>

<!-- PAGE 1: COVER PAGE -->
<section class="page">
  <div class="cover-wrap">
    <div class="cover-top">
      <div class="cover-header-row">
        <img src="{logo_bgi}" alt="BGI Bhopal Logo" class="cover-logo" />
        <div class="cover-header-text">
          <div class="cover-inst">Bansal Institute of Science and Technology, Bhopal</div>
          <div class="cover-dept">Affiliated to RGPV, Bhopal &bull; Dept. of CSE<br/>5th Semester &bull; Group 03</div>
        </div>
        <img src="{logo_rgpv}" alt="RGPV Bhopal Logo" class="cover-logo" />
      </div>
      <div class="cover-divider"></div>
      <span class="cover-tag">Major Project Final Report</span>
      <div class="cover-title">Campus Reward System (CRS)</div>
      <div class="cover-sub">
        An Educational ERC-20 Token &amp; MetaMask-Integrated Academic Recognition Portal Deployed on Ethereum Sepolia &amp; Vercel
      </div>
      <div class="crs-badge">CRS</div>
      <p style="text-align:center; font-size:9.3pt; color:#5d5675; margin-bottom:14px;">
        <strong>Token Standard:</strong> OpenZeppelin ERC-20 (Solidity <code>0.8.20</code>) &nbsp;&bull;&nbsp;
        <strong>Fixed Supply:</strong> <code>1,000,000 CRS</code> &nbsp;&bull;&nbsp;
        <strong>Decimals:</strong> <code>18</code>
      </p>

      <table style="margin-top:8px;">
        <thead>
          <tr>
            <th style="width:10%;">#</th>
            <th style="width:30%;">Student Name</th>
            <th style="width:22%;">Enrollment No.</th>
            <th style="width:38%;">Primary Role</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>1</td><td><strong>SHOURY THAKUR</strong></td><td><code>0112CS241184</code></td><td>Smart contract &amp; system architecture</td></tr>
          <tr><td>2</td><td><strong>VANSH VISHWAY</strong></td><td><code>0112CS241219</code></td><td>Automated Hardhat tests &amp; evidence</td></tr>
          <tr><td>3</td><td><strong>SOURABH RAJAK</strong></td><td><code>0112CS241196</code></td><td>Frontend dashboard, MetaMask &amp; Ethers.js</td></tr>
          <tr><td>4</td><td><strong>YASH GHOSH</strong></td><td><code>0112CS241229</code></td><td>Achievement workflow, report &amp; PPTX</td></tr>
        </tbody>
      </table>

      <div class="cover-links">
        <p><strong>Live Website (Vercel):</strong> https://campus-reward-system-blockchain.vercel.app</p>
        <p><strong>GitHub Repository:</strong> https://github.com/shourry/Campus-Reward-System-Blockchain-</p>
        <p><strong>Sepolia Contract:</strong> <code>0xbF9a143985900679CE66967F1649eBFC3650EA13</code> (Chain ID <code>11155111</code>, Block <code>#12437118</code>)</p>
        <p><strong>Deploy Tx (Etherscan):</strong> https://sepolia.etherscan.io/tx/0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d</p>
      </div>
    </div>

    <div class="cover-footer">
      <span>Submitted To / Faculty Guide: Sir Sreeman K</span>
      <span>Academic Year: 2026</span>
    </div>
  </div>
</section>

<!-- PAGE 2: CERTIFICATE, DECLARATION, ACKNOWLEDGEMENT & ABSTRACT -->
<section class="page">
  <div class="ch-eyebrow">Front Matter</div>
  <h1>Declaration, Acknowledgement &amp; Abstract</h1>

  <h2>Student Declaration</h2>
  <p>
    We, <strong>Shoury Thakur (0112CS241184)</strong>, <strong>Vansh Vishway (0112CS241219)</strong>,
    <strong>Sourabh Rajak (0112CS241196)</strong>, and <strong>Yash Ghosh (0112CS241229)</strong>, students of
    <strong>5th Semester, Department of Computer Science &amp; Engineering, Bansal Institute of Science and Technology, Bhopal</strong>,
    hereby declare that this project report titled <strong>&ldquo;Campus Reward System (CRS)&rdquo;</strong> is our genuine,
    original work completed under the guidance of <strong>Sir Sreeman K</strong>. All test logs, transaction hashes,
    Etherscan links, and screenshots included in this report are authentic outputs generated from our own local Hardhat
    and live Ethereum Sepolia deployments. No private keys, recovery phrases, or secret credentials have been uploaded to
    GitHub, Vercel, or this document.
  </p>

  <div class="sig-row">
    <div class="sig-box">Shoury Thakur<br/>0112CS241184</div>
    <div class="sig-box">Vansh Vishway<br/>0112CS241219</div>
    <div class="sig-box">Sourabh Rajak<br/>0112CS241196</div>
    <div class="sig-box">Yash Ghosh<br/>0112CS241229</div>
  </div>

  <h2 style="margin-top:20px;">Faculty Guide Certificate</h2>
  <p>
    This is to certify that the major project report entitled <strong>&ldquo;Campus Reward System (CRS)&rdquo;</strong>
    submitted by <strong>Group 03</strong> fulfills the academic requirements prescribed for the Blockchain practical
    major project assessment in 5th Semester CSE at Bansal Institute of Science and Technology, Bhopal.
  </p>
  <div class="sig-row" style="margin-top:28px; max-width:260px;">
    <div class="sig-box">Sir Sreeman K<br/>Faculty Guide</div>
  </div>

  <h2 style="margin-top:20px;">Acknowledgement</h2>
  <p>
    We extend our sincere gratitude to our faculty guide, <strong>Sir Sreeman K</strong>, for his clear project brief,
    structured practical milestones, and guidance on ERC-20 standards, smart contract testing, and secure Web3 development.
    We also thank the Department of Computer Science &amp; Engineering, Bansal Institute of Science and Technology, Bhopal,
    for providing the academic environment to explore blockchain engineering hands-on.
  </p>

  <h2 style="margin-top:18px;">Abstract</h2>
  <div class="callout">
    <p style="margin-bottom:6px;">
      Traditional university reward systems track student participation across paper certificates, spreadsheets, and
      disconnected forms. Students lack a unified way to verify earned credits, while coordinators struggle to reconcile
      distributions or delegate limited budgets safely. The <strong>Campus Reward System (CRS)</strong> is an educational
      test-only decentralized application (DApp) that models campus achievement rewards using a fixed-supply
      <strong>ERC-20</strong> smart contract (<code>1,000,000 CRS</code>, 18 decimals) built with <strong>Solidity 0.8.20</strong>
      and <strong>OpenZeppelin Contracts 5.2.0</strong>.
    </p>
    <p style="margin:0;">
      The contract is validated by <strong>13 passing automated Hardhat tests</strong>, verified locally on Hardhat
      Localhost (<code>31337</code>), and deployed live on <strong>Ethereum Sepolia Testnet</strong> (<code>11155111</code>)
      at <code>0xbF9a143985900679CE66967F1649eBFC3650EA13</code>. The accompanying bright academic web dashboard—built
      with HTML5, CSS3, JavaScript, Vite, and Ethers.js v6—is publicly hosted on <strong>Vercel</strong> and integrates
      directly with <strong>MetaMask</strong> to support wallet connection, direct transfers, balance lookups, mentor
      allowances, delegated transfers, revocation, session-based history, Etherscan links, and a dedicated
      <strong>Campus Achievement Rewards</strong> preview/confirm/cancel workflow.
    </p>
  </div>
</section>

<!-- PAGE 3: TABLE OF CONTENTS -->
<section class="page">
  <div class="ch-eyebrow">Contents</div>
  <h1>Table of Contents</h1>

  <table class="toc-table">
    <thead>
      <tr><th style="width:14%;">Section</th><th>Title</th><th style="width:10%; text-align:right;">Page</th></tr>
    </thead>
    <tbody>
      <tr><td>&mdash;</td><td>Cover Page</td><td class="toc-page">1</td></tr>
      <tr><td>&mdash;</td><td>Declaration, Certificate, Acknowledgement &amp; Abstract</td><td class="toc-page">2</td></tr>
      <tr><td>&mdash;</td><td>Table of Contents &amp; List of Figures</td><td class="toc-page">3</td></tr>
      <tr><td>Chapter 1</td><td>Introduction, Objectives &amp; Educational Scope</td><td class="toc-page">4</td></tr>
      <tr><td>Chapter 2</td><td>Problem Statement, System Comparison &amp; Intended Users</td><td class="toc-page">5</td></tr>
      <tr><td>Chapter 3</td><td>System Architecture, Tech Stack &amp; Repository Layout</td><td class="toc-page">6</td></tr>
      <tr><td>Chapter 4</td><td>ERC-20 Smart Contract Design (<code>CampusRewardToken.sol</code>)</td><td class="toc-page">7</td></tr>
      <tr><td>Chapter 5</td><td>Hardhat Configuration &amp; Deployment Automation</td><td class="toc-page">8</td></tr>
      <tr><td>Chapter 6</td><td>Automated Smart Contract Testing (13 / 13 Passing)</td><td class="toc-page">9</td></tr>
      <tr><td>Chapter 7</td><td>Frontend Architecture, Wireframe &amp; Responsive Design</td><td class="toc-page">10</td></tr>
      <tr><td>Chapter 8</td><td>MetaMask Integration, Error Handling &amp; Security</td><td class="toc-page">11</td></tr>
      <tr><td>Chapter 9</td><td>Live Sepolia Deployment &amp; Etherscan Verification</td><td class="toc-page">12</td></tr>
      <tr><td>Chapter 10</td><td>Live Application Screenshots (Dashboard, Transfers &amp; Lookup)</td><td class="toc-page">13</td></tr>
      <tr><td>Chapter 10</td><td>Live Application Screenshots (Mentor Allowance Interface)</td><td class="toc-page">14</td></tr>
      <tr><td>Chapter 10</td><td>Live Application Screenshots (Approve, Allowance &amp; Rejection)</td><td class="toc-page">15</td></tr>
      <tr><td>Chapter 10</td><td>Live Application Screenshots (Revoke, Receipt &amp; History)</td><td class="toc-page">16</td></tr>
      <tr><td>Chapter 11</td><td>Local Hardhat Validation &amp; Gas Consumption Analysis</td><td class="toc-page">17</td></tr>
      <tr><td>Chapter 12</td><td>Campus Achievement Rewards Workflow (Group Feature)</td><td class="toc-page">18</td></tr>
      <tr><td>Chapter 13</td><td>Challenges Encountered, Honest Limitations &amp; Future Scope</td><td class="toc-page">19</td></tr>
      <tr><td>Chapter 14</td><td>Team Contributions, Conclusion, References &amp; Final Checklist</td><td class="toc-page">20</td></tr>
    </tbody>
  </table>

  <h2 style="margin-top:16px;">List of Figures &amp; Real Evidence</h2>
  <table class="toc-table">
    <thead>
      <tr><th style="width:16%;">Figure</th><th>Caption</th><th style="width:10%; text-align:right;">Page</th></tr>
    </thead>
    <tbody>
      <tr><td>Figure 3.1</td><td>Four-layer Web3 DApp architecture (<code>architecture.png</code>)</td><td class="toc-page">6</td></tr>
      <tr><td>Figure 6.1</td><td>Actual VS Code terminal showing 13 passing Hardhat tests</td><td class="toc-page">9</td></tr>
      <tr><td>Figure 9.1</td><td>Sepolia Etherscan transaction history for deployer wallet</td><td class="toc-page">12</td></tr>
      <tr><td>Figure 10.1</td><td>Live Vercel dashboard connected to Sepolia (<code>1,000,000 CRS</code>)</td><td class="toc-page">13</td></tr>
      <tr><td>Figure 10.2</td><td>Direct transfer of <code>100 CRS</code> confirmed in block <code>#12437868</code></td><td class="toc-page">13</td></tr>
      <tr><td>Figure 10.3</td><td>Gas-free wallet balance lookup confirming Account B holds <code>100 CRS</code></td><td class="toc-page">14</td></tr>
      <tr><td>Figure 10.4</td><td>Mentor Allowance management workspace (Approve, Check, TransferFrom, Revoke)</td><td class="toc-page">14</td></tr>
      <tr><td>Figure 10.5</td><td>Confirmed <code>50 CRS</code> approval and remaining allowance check</td><td class="toc-page">15</td></tr>
      <tr><td>Figure 10.6</td><td>Rejected delegated transfer demonstrating insufficient allowance safeguard</td><td class="toc-page">15</td></tr>
      <tr><td>Figure 10.7</td><td>Confirmed allowance revocation resetting spender limit to <code>0 CRS</code></td><td class="toc-page">16</td></tr>
      <tr><td>Figure 10.8</td><td>Volunteering achievement confirmed receipt (<code>10 CRS</code>, block <code>#12437977</code>)</td><td class="toc-page">16</td></tr>
      <tr><td>Figure 10.9</td><td>Session audit history showing confirmed transactions and cancelled reward</td><td class="toc-page">16</td></tr>
      <tr><td>Figure 11.1</td><td>Delegated spending lifecycle chart (50 &rarr; 20 &rarr; 0 CRS)</td><td class="toc-page">17</td></tr>
      <tr><td>Figure 11.2</td><td>Gas consumption comparison across routine CRS operations</td><td class="toc-page">17</td></tr>
      <tr><td>Figure 12.1</td><td>Achievement reward confirm vs. cancel on-chain balance chart</td><td class="toc-page">18</td></tr>
    </tbody>
  </table>
</section>

<!-- PAGE 4: CHAPTER 1 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 1</div>
  <h1>Introduction, Objectives &amp; Educational Scope</h1>

  <h2>1.1 Background</h2>
  <p>
    Higher-education institutions routinely encourage students to participate in activities outside classroom lectures:
    volunteering drives, technical seminars, hackathons, workshops, lab assistance, and peer mentoring. Recognizing these
    efforts motivates consistent engagement across semesters. However, when recognition is recorded solely on paper
    certificates or scattered departmental sheets, both students and faculty coordinators lose visibility into accumulated
    credits and historical distributions.
  </p>
  <p>
    Blockchain technology offers a shared, append-only ledger that removes single-point record disputes. Using Ethereum's
    <strong>ERC-20</strong> token standard, campus credits become standardized digital units that any compatible wallet
    such as <strong>MetaMask</strong> can display and transfer, while block explorers like <strong>Etherscan</strong>
    independently verify every state transition.
  </p>

  <h2>1.2 Project Objectives</h2>
  <ol>
    <li><strong>ERC-20 Smart Contract:</strong> Design and compile <code>CampusRewardToken.sol</code> using Solidity <code>0.8.20</code> and OpenZeppelin Contracts <code>5.2.0</code> with a fixed supply of <code>1,000,000 CRS</code>.</li>
    <li><strong>Automated Verification:</strong> Write comprehensive Hardhat/Chai unit tests verifying metadata, initial supply, transfers, approvals, delegated spending, revocation, and failure/revert conditions.</li>
    <li><strong>Local &amp; Public Testnet Deployment:</strong> Validate end-to-end on Hardhat Localhost (<code>31337</code>), then deploy publicly to Ethereum Sepolia Testnet (<code>11155111</code>) with authentic Etherscan verification.</li>
    <li><strong>Wallet-Connected Web Dashboard:</strong> Build a bright, responsive academic interface using HTML5, CSS3, JavaScript, Vite, and Ethers.js v6 with MetaMask integration.</li>
    <li><strong>Delegated Spending Controls:</strong> Demonstrate that <code>approve()</code> grants permission without moving tokens, <code>transferFrom()</code> enforces the spending cap, and <code>approve(spender, 0)</code> revokes access.</li>
    <li><strong>Group-Specific Achievement Workflow:</strong> Provide selectable tiles for <em>Volunteering</em>, <em>Academic Participation</em>, and <em>Mentoring</em> with mandatory <strong>Preview &rarr; Confirm / Cancel</strong> confirmation and session-tagged receipts.</li>
    <li><strong>Public Hosting &amp; Documentation:</strong> Publish clean, secret-free source code to GitHub, deploy the static frontend on Vercel, and provide reproducible new-PC documentation.</li>
  </ol>

  <h2>1.3 Educational Scope &amp; Safety Rules</h2>
  <div class="callout amber">
    <strong>Important Prototype Boundary:</strong> The Campus Reward System (CRS) is strictly an
    <strong>educational, test-only prototype</strong> using dedicated test wallets and free Sepolia/Hardhat test ETH.
    It does <strong>not</strong> collect personal student information, handle real money, or claim to prove that an offline
    campus activity occurred. Achievement categories (<em>Volunteering</em>, <em>Academic Participation</em>,
    <em>Mentoring</em>) are interface-only labels stored in browser <code>sessionStorage</code>; each confirmed award
    executes a standard ERC-20 <code>transfer()</code> on-chain.
  </div>

  <h2>1.4 Evaluation Alignment (100 Marks)</h2>
  <table>
    <thead>
      <tr><th>Assessment Criterion</th><th style="width:14%; text-align:right;">Marks</th><th>Delivered Artifact</th></tr>
    </thead>
    <tbody>
      <tr><td>Smart contract development &amp; ERC-20</td><td style="text-align:right;">20</td><td><code>contracts/CampusRewardToken.sol</code> (compiled cleanly)</td></tr>
      <tr><td>Hardhat testing &amp; validation</td><td style="text-align:right;">15</td><td><code>test/CampusRewardToken.test.js</code> (13/13 passing)</td></tr>
      <tr><td>Sepolia smart contract deployment</td><td style="text-align:right;">15</td><td>Live contract <code>0xbF9a…EA13</code> + Etherscan evidence</td></tr>
      <tr><td>Frontend &amp; MetaMask integration</td><td style="text-align:right;">15</td><td><code>frontend/</code> dashboard + live wallet/chain handlers</td></tr>
      <tr><td>Transfer, approval &amp; reward flow</td><td style="text-align:right;">10</td><td>All 5 tabs + live Sepolia tx receipts + cancel check</td></tr>
      <tr><td>Website deployment on Vercel</td><td style="text-align:right;">5</td><td>https://campus-reward-system-blockchain.vercel.app</td></tr>
      <tr><td>Project report &amp; documentation</td><td style="text-align:right;">10</td><td>This 20-page PDF report + reproducible <code>README.md</code></td></tr>
      <tr><td>PPT presentation (max 15 slides)</td><td style="text-align:right;">5</td><td><code>docs/Campus_Reward_System_Presentation.pptx</code></td></tr>
      <tr><td>Live demonstration &amp; viva</td><td style="text-align:right;">5</td><td>Study/viva guide + live Vercel demo ready</td></tr>
    </tbody>
  </table>
</section>

<!-- PAGE 5: CHAPTER 2 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 2</div>
  <h1>Problem Statement, System Comparison &amp; Users</h1>

  <h2>2.1 Problem Statement</h2>
  <p>
    Students participate in academic events, volunteering drives, and peer mentoring throughout their degree program, yet
    recognition records are commonly stored as paper certificates, emails, or separate Google Forms maintained by individual
    clubs or faculty coordinators. As a result:
  </p>
  <ul>
    <li>Students cannot easily inspect a single trustworthy total of their earned campus credits.</li>
    <li>Activity coordinators cannot quickly confirm whether a specific student has already been credited.</li>
    <li>Reconciling awards across multiple organizers at semester end is slow and error-prone.</li>
    <li>Delegating a limited reward budget to a faculty mentor has no automated, enforceable spending limit.</li>
  </ul>
  <p>
    CRS addresses these gaps by demonstrating how a fixed-supply ERC-20 token on an Ethereum testnet provides a transparent,
    self-auditing balance sheet and cryptographically signed transfer history accessible right from a browser.
  </p>

  <h2>2.2 Traditional Process vs. Campus Reward System</h2>
  <table>
    <thead>
      <tr><th style="width:24%;">Dimension</th><th style="width:38%;">Manual Paper / Forms</th><th style="width:38%;">CRS (ERC-20 Prototype)</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Balance Visibility</strong></td><td>Scattered across folders &amp; PDFs</td><td>Single live <code>balanceOf()</code> call from blockchain</td></tr>
      <tr><td><strong>Audit Trail</strong></td><td>Hard to prove exact timestamp/sender</td><td>Immutable tx hash &amp; block number on Etherscan</td></tr>
      <tr><td><strong>Spending Limits</strong></td><td>Verbal trust or shared spreadsheet access</td><td>On-chain <code>approve()</code> / <code>transferFrom()</code> cap</td></tr>
      <tr><td><strong>Revoking Access</strong></td><td>Requires changing passwords or sheets</td><td>Instant one-click <code>approve(spender, 0)</code></td></tr>
      <tr><td><strong>Supply Integrity</strong></td><td>Points can be silently edited or duplicated</td><td>Fixed <code>1,000,000 CRS</code> minted once; no extra mint</td></tr>
      <tr><td><strong>Infrastructure</strong></td><td>Central admin database &amp; backups</td><td>Static Vercel site + public blockchain RPC</td></tr>
    </tbody>
  </table>

  <h2>2.3 Intended User Roles</h2>
  <div class="two-col" style="margin-top:8px;">
    <div class="mini-card">
      <h3>1. Reward Coordinator (Account A)</h3>
      <p style="font-size:8.6pt;">Deploys the contract and receives the initial <code>1,000,000 CRS</code> treasury supply. Issues direct transfers, confirms or cancels campus achievement awards, and grants or revokes mentor allowances.</p>
    </div>
    <div class="mini-card">
      <h3>2. Student Achiever (Account C / D)</h3>
      <p style="font-size:8.6pt;">Connects MetaMask to view their live CRS balance, inspect transaction history and Etherscan receipts, look up any public wallet balance, and voluntarily transfer CRS peer-to-peer.</p>
    </div>
  </div>
  <div class="mini-card" style="margin-top:10px; border-top-color:#0f766e;">
    <h3>3. Mentor Delegate (Account B)</h3>
    <p style="font-size:8.6pt;">Receives an explicit, bounded allowance from the coordinator via <code>approve()</code>. Can distribute tokens from the coordinator's balance using <code>transferFrom()</code> strictly up to the remaining limit—any attempt above that limit is automatically rejected by both the interface and the smart contract.</p>
  </div>

  <h2>2.4 Key Functional Requirements Satisfied</h2>
  <ul>
    <li>Connect and disconnect MetaMask wallet; handle live <code>accountsChanged</code> and <code>chainChanged</code> events.</li>
    <li>Read real token metadata (<code>name</code>, <code>symbol</code>, <code>decimals</code>, <code>totalSupply</code>) and balances from the deployed contract.</li>
    <li>Support direct transfer, balance lookup, approval, allowance lookup, delegated transfer, and revocation.</li>
    <li>Validate addresses, amounts, chain ID, balances, allowances, and stale contract bytecode before writes.</li>
    <li>Display pending, confirmed, rejected, and cancelled feedback states with clickable Sepolia Etherscan links.</li>
  </ul>
</section>

<!-- PAGE 6: CHAPTER 3 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 3</div>
  <h1>System Architecture, Tech Stack &amp; Structure</h1>

  <h2>3.1 Four-Layer Web3 Architecture</h2>
  <p>
    The Campus Reward System deliberately avoids any custom backend server or centralized database. All token balances,
    approvals, and confirmed receipts live on the Ethereum network (Hardhat Localhost during testing, Sepolia in live
    deployment), while Vercel serves only the static frontend bundle compiled by Vite.
  </p>

  <div class="fig-box tall">
    <img src="{fig_arch}" alt="Campus Reward System Architecture Diagram" />
    <div class="fig-cap"><span>Figure 3.1:</span> Four-layer Web3 architecture connecting users, Ethers.js v6, MetaMask, and CampusRewardToken.sol.</div>
  </div>

  <h2>3.2 Technology Stack &amp; Pinned Versions</h2>
  <table>
    <thead>
      <tr><th style="width:26%;">Technology</th><th style="width:24%;">Version</th><th>Application in CRS</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Solidity</strong></td><td><code>0.8.20</code></td><td>ERC-20 smart contract compiled for <code>paris</code> EVM target</td></tr>
      <tr><td><strong>OpenZeppelin Contracts</strong></td><td><code>5.2.0</code></td><td>Audited base <code>ERC20</code> implementation &amp; custom errors</td></tr>
      <tr><td><strong>Hardhat</strong></td><td><code>2.26.3</code></td><td>Compilation, local blockchain (<code>31337</code>), testing &amp; deploy</td></tr>
      <tr><td><strong>hardhat-ethers</strong></td><td><code>3.0.8</code></td><td>Integrates Ethers v6 into Hardhat scripts &amp; tests</td></tr>
      <tr><td><strong>Ethers.js</strong></td><td><code>6.13.5</code></td><td><code>BrowserProvider</code>, <code>Signer</code>, ABI encoding &amp; formatting</td></tr>
      <tr><td><strong>Chai</strong></td><td>Dev dependency</td><td>Assertions inside <code>CampusRewardToken.test.js</code></td></tr>
      <tr><td><strong>HTML5 / CSS3 / JS</strong></td><td>ES Modules</td><td>Bright violet/indigo academic dashboard UI &amp; logic</td></tr>
      <tr><td><strong>Vite</strong></td><td><code>8.4.6</code></td><td>Fast dev server (<code>5173</code>) &amp; production build (<code>frontend/dist</code>)</td></tr>
      <tr><td><strong>MetaMask</strong></td><td>Browser extension</td><td>Key storage, account selection &amp; transaction signing</td></tr>
      <tr><td><strong>dotenv</strong></td><td>Latest</td><td>Loads <code>SEPOLIA_RPC_URL</code> &amp; <code>PRIVATE_KEY</code> from local <code>.env</code></td></tr>
      <tr><td><strong>Node.js</strong></td><td><code>22.x LTS</code> (tested <code>24.15.0</code>)</td><td>JavaScript runtime for Hardhat &amp; Vite</td></tr>
      <tr><td><strong>Sepolia / Etherscan</strong></td><td>Chain ID <code>11155111</code></td><td>Public testnet execution &amp; independent verification</td></tr>
      <tr><td><strong>GitHub &amp; Vercel</strong></td><td>Cloud platforms</td><td>Safe repository hosting &amp; continuous static deployment</td></tr>
    </tbody>
  </table>

  <h2>3.3 Repository Structure</h2>
  <pre>CAMPUS REWARD SYSTEM(CRS) [ blockchain ]/
├── contracts/CampusRewardToken.sol      # Fixed-supply OpenZeppelin ERC-20 token
├── scripts/deploy.js                    # Deploys &amp; regenerates frontend/contract-config.json
├── scripts/verify-local.js              # Runs A/B/C + award checks; saves LOCAL_EVIDENCE.md
├── test/CampusRewardToken.test.js       # 13 automated Hardhat/Chai tests
├── frontend/
│   ├── index.html, style.css, app.js    # Responsive dashboard + MetaMask/Ethers.js v6
│   └── contract-config.json             # Public (non-secret) ABI &amp; network addresses
├── docs/                                # Report PDF, PPTX, study notes, screenshots &amp; logs
├── hardhat.config.js, vite.config.js, vercel.json, package.json, package-lock.json
└── .env.example, .gitignore, README.md  # Secret-free config templates &amp; new-PC setup</pre>
</section>

<!-- PAGE 7: CHAPTER 4 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 4</div>
  <h1>ERC-20 Smart Contract Design</h1>

  <h2>4.1 Source Code: <code>contracts/CampusRewardToken.sol</code></h2>
  <pre>{sol_code}</pre>

  <h2>4.2 Design Decisions &amp; Line-by-Line Explanation</h2>
  <table>
    <thead>
      <tr><th style="width:28%;">Element</th><th>Purpose &amp; Security Benefit</th></tr>
    </thead>
    <tbody>
      <tr><td><code>pragma solidity 0.8.20;</code></td><td>Locks the exact compiler version specified in the brief, avoiding unexpected behavior across compiler updates and enabling built-in overflow/underflow checks.</td></tr>
      <tr><td><code>import ".../ERC20.sol";</code></td><td>Reuses OpenZeppelin v5.2.0's audited implementation instead of writing risky custom transfer or balance-tracking logic from scratch.</td></tr>
      <tr><td><code>ERC20("Campus Reward System", "CRS")</code></td><td>Initializes token metadata so MetaMask, Etherscan, and Ethers.js automatically display the full name and ticker symbol <code>CRS</code>.</td></tr>
      <tr><td><code>_mint(msg.sender, 1_000_000 * 10 ** decimals())</code></td><td>Mints exactly one million tokens (multiplied by <code>10^18</code> smallest base units since Solidity uses integers, not floating-point decimals) once to the deploying coordinator wallet.</td></tr>
      <tr><td><strong>No extra functions</strong></td><td>Deliberately omits external <code>mint()</code>, <code>burn()</code>, <code>payable</code> checkout, or custom ownership modifiers, guaranteeing a permanently fixed supply and minimal attack surface.</td></tr>
    </tbody>
  </table>

  <h2>4.3 Inherited ERC-20 Standard Interface</h2>
  <table>
    <thead>
      <tr><th style="width:30%;">Function / Event</th><th style="width:14%;">Type</th><th>Behavior in Campus Reward System</th></tr>
    </thead>
    <tbody>
      <tr><td><code>name()</code>, <code>symbol()</code>, <code>decimals()</code></td><td>Read (Free)</td><td>Returns <code>"Campus Reward System"</code>, <code>"CRS"</code>, and <code>18</code>.</td></tr>
      <tr><td><code>totalSupply()</code></td><td>Read (Free)</td><td>Always returns <code>1,000,000 &times; 10<sup>18</sup></code> base units.</td></tr>
      <tr><td><code>balanceOf(address)</code></td><td>Read (Free)</td><td>Queries the live CRS balance of any public wallet address.</td></tr>
      <tr><td><code>allowance(owner, spender)</code></td><td>Read (Free)</td><td>Returns how many CRS tokens <code>spender</code> may still move from <code>owner</code>.</td></tr>
      <tr><td><code>transfer(to, amount)</code></td><td>Write (Gas)</td><td>Moves caller's own CRS tokens to <code>to</code>; reverts on zero address or low balance.</td></tr>
      <tr><td><code>approve(spender, amount)</code></td><td>Write (Gas)</td><td>Sets spending permission without moving tokens; passing <code>0</code> revokes access.</td></tr>
      <tr><td><code>transferFrom(from, to, amount)</code></td><td>Write (Gas)</td><td>Moves tokens from <code>from</code> to <code>to</code> using caller's remaining allowance.</td></tr>
      <tr><td><code>Transfer</code> &amp; <code>Approval</code></td><td>Events</td><td>Emitted on-chain so Etherscan and our History Event Sync can index activity.</td></tr>
    </tbody>
  </table>

  <div class="callout teal">
    <strong>Compilation Result:</strong> <code>npx.cmd hardhat compile</code> &rarr;
    <strong>Compiled 6 Solidity files successfully (evm target: paris).</strong><br/>
    OpenZeppelin v5 custom errors (<code>ERC20InsufficientBalance</code> and <code>ERC20InsufficientAllowance</code>)
    automatically protect invalid operations with clear revert reasons.
  </div>
</section>

<!-- PAGE 8: CHAPTER 5 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 5</div>
  <h1>Hardhat Configuration &amp; Deployment Automation</h1>

  <h2>5.1 Network Configuration: <code>hardhat.config.js</code></h2>
  <p>
    Hardhat conditionally registers the Ethereum Sepolia network only when <code>SEPOLIA_RPC_URL</code> and
    <code>PRIVATE_KEY</code> are defined in local <code>.env</code>. This lets any reviewer clone the repository and run
    compilation, all 13 automated tests, and local deployments cleanly <em>without</em> needing private credentials.
  </p>
  <pre>{config_code}</pre>

  <h2>5.2 Automated Public Config Generation: <code>scripts/deploy.js</code></h2>
  <p>
    Beyond printing the deployed contract address, name, symbol, and supply, our deployment script also captures authentic
    metadata (deployer address, chain ID, deployment tx hash, block number, gas estimate, actual gas used, effective gas
    price, and actual ETH fee) and automatically updates <code>frontend/contract-config.json</code> with public ABI and
    per-network deployment records. Because Sepolia is preferred as <code>defaultChainId</code> once deployed, the Vite
    production build on Vercel points cleanly to Sepolia (<code>11155111</code>) while preserving localhost testing.
  </p>
  <pre>{deploy_code[:780]}
  ... (writes public ABI &amp; network entry to frontend/contract-config.json safely)</pre>

  <h2>5.3 Environment &amp; Hosting Configuration</h2>
  <ul>
    <li><strong><code>.env.example</code>:</strong> Commits empty key names (<code>SEPOLIA_RPC_URL=</code>, <code>PRIVATE_KEY=</code>) so setup steps are transparent without exposing secrets.</li>
    <li><strong><code>.gitignore</code>:</strong> Excludes <code>node_modules/</code>, <code>.env</code>, <code>.env.local</code>, <code>artifacts/</code>, <code>cache/</code>, <code>coverage/</code>, and <code>frontend/dist/</code>.</li>
    <li><strong><code>vercel.json</code>:</strong> Declares <code>installCommand: "npm install"</code>, <code>buildCommand: "npm run build"</code>, and <code>outputDirectory: "frontend/dist"</code> with the Vite preset for zero-configuration cloud builds.</li>
  </ul>
</section>

<!-- PAGE 9: CHAPTER 6 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 6</div>
  <h1>Automated Smart Contract Testing (13 / 13 Passing)</h1>

  <p>
    Before deploying to any network, <code>test/CampusRewardToken.test.js</code> runs 13 automated tests using Hardhat and
    Chai. This exceeds the minimum 7 tests required by the brief and verifies all 11 practical checklist scenarios plus
    zero-address rejection and the complete three-wallet acceptance sequence.
  </p>

  <table>
    <thead>
      <tr><th style="width:7%;">#</th><th>Test Case Verified</th><th style="width:26%;">Expected Outcome</th><th style="width:12%;">Result</th></tr>
    </thead>
    <tbody>
      <tr><td>1</td><td>Token name check</td><td><code>"Campus Reward System"</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>2</td><td>Token symbol check</td><td><code>"CRS"</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>3</td><td>Decimals value check</td><td><code>18</code> (returned as BigInt <code>18n</code>)</td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>4</td><td>Fixed total supply check</td><td><code>1,000,000 CRS</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>5</td><td>Deployer receives entire initial supply</td><td><code>balanceOf(A) == 1,000,000 CRS</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>6</td><td>Direct token transfer (<code>A &rarr; B</code>, 100 CRS)</td><td><code>A=999,900; B=100</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>7</td><td>Transfer exceeding available balance</td><td>Reverted; balances unchanged</td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>8</td><td>Token approval (<code>A &rarr; B</code>, 50 CRS)</td><td><code>allowance=50</code>; balances unchanged</td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>9</td><td>Delegated transfer (<code>B</code> moves 30 <code>A &rarr; C</code>)</td><td><code>A=999,870; C=30; allow=20</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>10</td><td>Delegated transfer exceeding allowance (21)</td><td>Reverted; allowance stays <code>20</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>11</td><td>Revoke spender allowance (<code>approve(B, 0)</code>)</td><td><code>allowance == 0</code></td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>12</td><td>Transfer to zero address (<code>0x000…000</code>)</td><td>Reverted; balance preserved</td><td><span class="badge-ok">PASS</span></td></tr>
      <tr><td>13</td><td>Complete A/B/C mandatory 3-wallet scenario</td><td>Sum of balances = <code>1,000,000 CRS</code></td><td><span class="badge-ok">PASS</span></td></tr>
    </tbody>
  </table>

  <div class="fig-box compact">
    <img src="{shot_tests}" alt="Hardhat automated test output showing 13 passing" />
    <div class="fig-cap"><span>Figure 6.1:</span> Authentic VS Code PowerShell terminal output running <code>npm test</code> (13 passing in 4s).</div>
  </div>

  <h3>Captured Test Output Log (<code>docs/TEST_OUTPUT.txt</code>)</h3>
  <pre style="font-size:6.9pt;">{test_out}</pre>
</section>

<!-- PAGE 10: CHAPTER 7 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 7</div>
  <h1>Frontend Architecture, Wireframe &amp; Design</h1>

  <h2>7.1 Visual Direction &amp; Design System</h2>
  <p>
    Matching the Student Project Brief's visual guideline, the interface uses a <strong>bright academic dashboard</strong>
    rather than dark speculative crypto styling. The palette pairs soft lavender-tinted surfaces (<code>#F6F5FC</code>) and
    crisp white cards (<code>#FFFFFF</code>) with deep indigo headings (<code>#241357</code>), royal violet primary accents
    (<code>#6D28D9</code>), teal confirmation badges (<code>#0F766E</code>), amber pending alerts (<code>#B45309</code>),
    and crimson validation errors (<code>#B91C1C</code>). Typography uses <em>Plus Jakarta Sans</em> for headings,
    <em>Inter</em> for body readability, and <em>JetBrains Mono</em> for Ethereum addresses and transaction hashes.
  </p>

  <h2>7.2 Original Interface Wireframe</h2>
  <pre style="font-size:7.2pt;">+------------------------------------------------------------------------------------+
| [CRS Logo] Campus Reward System | Achievement Dashboard | Issue Reward |           |
|                                 | Wallet &amp; Balance | Mentor Allowance | History    |
|                                 | [Network Status Pill] [Connect / Disconnect]     |
+------------------------------------------------------------------------------------+
| Educational test-only notice strip               | Contract: CRS (11155111) 0xbF9a |
+------------------------------------------------------------------------------------+
| Live Feedback Alert Banner (aria-live="polite" — pending / confirmed / error)      |
+------------------------------------------------------------------------------------+
| [KPI: Connected Wallet] [KPI: Your CRS Balance] [KPI: Supply 1M] [KPI: Chain/Swap] |
+------------------------------------------------------------------------------------+
| Hero Card: Academic Recognition Ledger    | Dark Indigo Spec Card (CRS Medallion)  |
| [Issue Achievement] [Manage Allowance]    | Name, Symbol, ERC-20, Etherscan Link   |
+------------------------------------------------------------------------------------+
| Achievement Category Tiles:                                                        |
|  [01 Volunteering • 10 CRS]  [02 Academic • 20 CRS]  [03 Mentoring • 15 CRS]       |
+------------------------------------------------------------------------------------+
| Session Milestones (1-4 live tracker)     | Recent Activity Feed (latest 4 items)  |
+------------------------------------------------------------------------------------+</pre>

  <h2>7.3 Five-Tab Navigation &amp; Responsive Breakpoints</h2>
  <ul>
    <li><strong>Achievement Dashboard:</strong> Overview KPIs, contract specs, 3 clickable achievement tiles, milestone checklist, and recent session activity.</li>
    <li><strong>Issue Reward:</strong> Dedicated group-specific workflow with category radios, student wallet input, Preview Award panel, Confirm/Cancel buttons, and session-only confirmed receipt card.</li>
    <li><strong>Wallet &amp; Balance:</strong> Direct <code>transfer()</code> form with pre-flight balance check alongside a gas-free <code>balanceOf()</code> lookup tool.</li>
    <li><strong>Mentor Allowance:</strong> Four clearly numbered cards covering <em>1. Approve CRS</em>, <em>2. Check Allowance</em>, <em>3. Delegated Transfer (Transfer From)</em>, and <em>4. Revoke Allowance</em>.</li>
    <li><strong>History:</strong> Full session audit table (<code>sessionStorage</code>) with Etherscan links, <em>Sync On-Chain Events</em> button, and <em>Clear Session History</em> control.</li>
  </ul>
  <p>
    Responsive CSS media queries at <strong>1024px</strong> (tablet 2-column KPIs), <strong>768px</strong> (single-column cards
    &amp; scrollable navigation bar), and <strong>480px</strong> (stacked buttons &amp; wallet controls) ensure clean phone usability.
  </p>
</section>

<!-- PAGE 11: CHAPTER 8 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 8</div>
  <h1>MetaMask Integration, Error Handling &amp; Security</h1>

  <h2>8.1 Provider, Signer &amp; Contract Lifecycle (<code>frontend/app.js</code>)</h2>
  <p>
    Ethers.js v6 cleanly separates read and write responsibilities. On wallet connection, <code>connectWallet()</code>
    checks for <code>window.ethereum</code>, requests account access via <code>eth_requestAccounts</code>, constructs a
    <code>BrowserProvider</code>, resolves the active chain ID, validates bytecode presence, acquires a <code>Signer</code>
    for authorizing transactions, and instantiates <code>new ethers.Contract(address, abi, signer)</code> using the
    public <code>frontend/contract-config.json</code> bundle.
  </p>

  <h2>8.2 Defensive Edge-Case Handling Matrix</h2>
  <table>
    <thead>
      <tr><th style="width:28%;">Condition / Error</th><th>How CRS Handles It Gracefully</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>MetaMask Not Installed</strong></td><td>Displays clear install guidance instead of throwing an uncaught ReferenceError.</td></tr>
      <tr><td><strong>Invalid / Zero Address</strong></td><td>Validates with <code>ethers.isAddress()</code> and explicitly rejects <code>ethers.ZeroAddress</code>.</td></tr>
      <tr><td><strong>Zero / Negative / Bad Amount</strong></td><td>Regex enforces positive decimals (&le; 18 places) and checks <code>parsed &gt; 0n</code>.</td></tr>
      <tr><td><strong>Insufficient Balance</strong></td><td>Pre-checks <code>balanceOf()</code> before opening MetaMask and decodes on-chain reverts.</td></tr>
      <tr><td><strong>Insufficient Allowance</strong></td><td>Pre-checks <code>allowance(owner, caller)</code> and shows remaining CRS limit clearly.</td></tr>
      <tr><td><strong>Wrong Network</strong></td><td>Rejects unsupported chains with one-click <em>Switch to Sepolia</em> / <em>Local (31337)</em> helpers (handling EIP-3085 error <code>4902</code> fallback).</td></tr>
      <tr><td><strong>Stale Contract Config</strong></td><td>Calls <code>provider.getCode(address)</code> on connect—immediately detects if a local Hardhat node restarted and wiped deployed bytecode.</td></tr>
      <tr><td><strong>User Rejects Tx (4001)</strong></td><td>Catches <code>ACTION_REJECTED</code> / code <code>4001</code>, logs <code>Rejected</code> in history, and keeps UI responsive.</td></tr>
      <tr><td><strong>Duplicate Submissions</strong></td><td>Locks all write buttons with <code>isTxPending</code> while MetaMask confirmation or mining is active.</td></tr>
      <tr><td><strong>Account / Chain Switch</strong></td><td>Binds <code>accountsChanged</code> and <code>chainChanged</code> listeners to clear drafts and refresh live balances automatically.</td></tr>
    </tbody>
  </table>

  <h2>8.3 Security Practices Followed</h2>
  <ul>
    <li><strong>Zero Secrets in Frontend or Git:</strong> Private keys and secret Alchemy URLs exist strictly in the developer's local <code>.env</code>, which is listed in <code>.gitignore</code> and verified absent from <code>git ls-files</code>.</li>
    <li><strong>Read-Only Static Hosting:</strong> Vercel serves only compiled HTML/CSS/JS and the public ABI/address JSON—zero server-side keys or custodial wallets.</li>
    <li><strong>Dedicated Test Wallet Isolation:</strong> Hardhat's publicly known localhost keys were strictly kept off Sepolia. A dedicated test account (<code>0x1BFDA…2C06</code>) funded with free faucet ETH was used exclusively for Sepolia.</li>
    <li><strong>Safe HTML Escaping:</strong> All dynamic table and alert content passes through an <code>escapeHtml()</code> helper to prevent DOM injection.</li>
  </ul>
</section>

<!-- PAGE 12: CHAPTER 9 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 9</div>
  <h1>Live Sepolia Deployment &amp; Etherscan Evidence</h1>

  <h2>9.1 Live Production &amp; Testnet Identifiers</h2>
  <table>
    <thead>
      <tr><th style="width:30%;">Parameter</th><th>Verified Live Value</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Public Website (Vercel)</strong></td><td>https://campus-reward-system-blockchain.vercel.app</td></tr>
      <tr><td><strong>GitHub Repository</strong></td><td>https://github.com/shourry/Campus-Reward-System-Blockchain-</td></tr>
      <tr><td><strong>Target Network</strong></td><td>Ethereum Sepolia Testnet (Chain ID: <code>11155111</code>)</td></tr>
      <tr><td><strong>Contract Address</strong></td><td><code>0xbF9a143985900679CE66967F1649eBFC3650EA13</code></td></tr>
      <tr><td><strong>Deployer Wallet (Account A)</strong></td><td><code>0x1BFDAf3c43c569A20862Fc08F67E20dfE05b2C06</code></td></tr>
      <tr><td><strong>Account B (Mentor / Delegate)</strong></td><td><code>0xE80c3f2d8a6f62b35212543CfF7F29656fD400E4</code></td></tr>
      <tr><td><strong>Account C (Student Recipient)</strong></td><td><code>0xE0FC681832550f8a376dB05F7e63ED4c2513d33C</code></td></tr>
      <tr><td><strong>Deployment Tx Hash</strong></td><td><code>0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d</code></td></tr>
      <tr><td><strong>Deployment Block / Gas</strong></td><td>Block <code>#12437118</code> &bull; Est: <code>6,413,344</code> &bull; Used: <code>6,361,687</code> &bull; Fee: <code>0.00636166 ETH</code></td></tr>
      <tr><td><strong>Etherscan Contract Link</strong></td><td>https://sepolia.etherscan.io/address/0xbF9a143985900679CE66967F1649eBFC3650EA13</td></tr>
      <tr><td><strong>Etherscan Token Page</strong></td><td>https://sepolia.etherscan.io/token/0xbF9a143985900679CE66967F1649eBFC3650EA13</td></tr>
    </tbody>
  </table>

  <h2>9.2 Verified Live Sepolia Transactions</h2>
  <table>
    <thead>
      <tr><th style="width:28%;">Operation</th><th style="width:12%;">Block</th><th>Transaction Hash</th><th style="width:15%;">Fee (ETH)</th><th style="width:12%;">Status</th></tr>
    </thead>
    <tbody>
      <tr><td>Faucet Funding (<code>0.05 ETH</code>)</td><td><code>12436948</code></td><td><code>0x98ee25faa86…</code></td><td><code>0.00000005</code></td><td>Confirmed</td></tr>
      <tr><td>Contract Deploy (Mint 1M)</td><td><code>12437118</code></td><td><code>0x0e354c3f…b99c6a4d</code></td><td><code>0.00636165</code></td><td>Confirmed</td></tr>
      <tr><td>Transfer <code>100 CRS</code> (A &rarr; B)</td><td><code>12437868</code></td><td><code>0x4c3b74b599…95b1</code></td><td><code>0.00075968</code></td><td>Confirmed</td></tr>
      <tr><td>Approve <code>50 CRS</code> (A &rarr; B)</td><td><code>12437901</code></td><td><code>0x6972a832…aed42ba1</code></td><td><code>0.00019339</code></td><td>Confirmed</td></tr>
      <tr><td>Delegated Transfer Attempt (<code>30</code>)</td><td>&mdash;</td><td>Blocked before submit (0 allowance)</td><td><code>0</code></td><td>Rejected</td></tr>
      <tr><td>Revoke Allowance (A &rarr; B = 0)</td><td><code>12437953</code></td><td><code>0xba3fd8bd…56aaeff</code></td><td><code>0.00003706</code></td><td>Confirmed</td></tr>
      <tr><td>Award: Volunteering (<code>10 CRS</code>)</td><td><code>12437977</code></td><td><code>0xa63cb4c6…01896a29</code></td><td><code>0.00069525</code></td><td>Confirmed</td></tr>
      <tr><td>Award: Academic (<code>20 CRS</code>)</td><td>&mdash;</td><td>Cancelled at preview (no tx sent)</td><td><code>0</code></td><td>Cancelled</td></tr>
    </tbody>
  </table>

  <div class="fig-box compact">
    <img src="{shot_etherscan}" alt="Sepolia Etherscan transaction history" />
    <div class="fig-cap"><span>Figure 9.1:</span> Real Sepolia Etherscan ledger confirming all 6 on-chain transactions for deployer <code>0x1BFDA…2C06</code>.</div>
  </div>
</section>

<!-- PAGE 13: SCREENSHOTS 1/4 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 10 &bull; Live Application Evidence (1 / 4)</div>
  <h1>Connected Dashboard &amp; Direct Transfer</h1>

  <div class="fig-box">
    <img src="{shot_dash}" alt="Live Vercel dashboard connected on Ethereum Sepolia" />
    <div class="fig-cap"><span>Figure 10.1:</span> Live Vercel deployment (<code>campus-reward-system-blockchain.vercel.app</code>) connected via MetaMask to Ethereum Sepolia (<code>11155111</code>), displaying <code>1,000,000 CRS</code> coordinator balance and contract badge <code>0xbF9a…EA13</code>.</div>
  </div>

  <div class="fig-box">
    <img src="{shot_tx}" alt="Confirmed 100 CRS direct transfer on Sepolia" />
    <div class="fig-cap"><span>Figure 10.2:</span> Confirmed direct transfer of <code>100 CRS</code> from Coordinator A to Account B in Sepolia block <code>#12437868</code> (Tx <code>0x4c3b…95b1</code>). Live coordinator balance updated automatically to <code>999,900 CRS</code>.</div>
  </div>
</section>

<!-- PAGE 14: SCREENSHOTS 2/4 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 10 &bull; Live Application Evidence (2 / 4)</div>
  <h1>Balance Lookup &amp; Mentor Allowance Workspace</h1>

  <div class="fig-box">
    <img src="{shot_bal}" alt="Check wallet balance showing 100 CRS for Account B" />
    <div class="fig-cap"><span>Figure 10.3:</span> Read-only, gas-free <code>contract.balanceOf()</code> lookup verifying recipient Account B (<code>0xE80c…00E4</code>) holds exactly <code>100 CRS</code> on Ethereum Sepolia after the transfer.</div>
  </div>

  <div class="fig-box">
    <img src="{shot_mentor}" alt="Mentor Allowance management interface" />
    <div class="fig-cap"><span>Figure 10.4:</span> Dedicated <strong>Mentor Allowance Management</strong> tab presenting Approve CRS, Check Allowance, Delegated Transfer (<code>transferFrom</code>), and Revoke Allowance cards side by side before submitting the <code>50 CRS</code> approval.</div>
  </div>
</section>

<!-- PAGE 15: SCREENSHOTS 3/4 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 10 &bull; Live Application Evidence (3 / 4)</div>
  <h1>Token Approval, Allowance Check &amp; Rejection</h1>

  <div class="fig-box">
    <img src="{shot_approve}" alt="Confirmed 50 CRS approval and allowance lookup" />
    <div class="fig-cap"><span>Figure 10.5:</span> Coordinator A approved Account B for <code>50 CRS</code> (Tx <code>0x6972…2ba1</code>, Block <code>#12437901</code>). The read-only Allowance Lookup card confirms <code>Remaining Allowance: 50 CRS</code> while Account A's token balance stays unchanged.</div>
  </div>

  <div class="fig-box">
    <img src="{shot_reject}" alt="Rejected delegated transfer due to insufficient allowance" />
    <div class="fig-cap"><span>Figure 10.6:</span> Real error-handling safeguard on Sepolia: attempting a delegated transfer without sufficient remaining allowance displays <em>&ldquo;Insufficient allowance. Ask the token owner to approve a higher CRS limit first.&rdquo;</em> and blocks the invalid transaction without spending gas.</div>
  </div>
</section>

<!-- PAGE 16: SCREENSHOTS 4/4 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 10 &bull; Live Application Evidence (4 / 4)</div>
  <h1>Revocation, Achievement Receipt &amp; Audit History</h1>

  <div class="two-col">
    <div class="fig-box compact">
      <img src="{shot_revoke}" alt="Confirmed allowance revocation" />
      <div class="fig-cap"><span>Figure 10.7:</span> Allowance revocation confirmed in block <code>#12437953</code> (Tx <code>0xba3f…aeff</code>), resetting B's limit to <code>0 CRS</code>.</div>
    </div>
    <div class="fig-box compact">
      <img src="{shot_receipt}" alt="Volunteering confirmed achievement receipt" />
      <div class="fig-cap"><span>Figure 10.8:</span> Confirmed <strong>Volunteering</strong> award (<code>10 CRS</code>) receipt in block <code>#12437977</code> (Tx <code>0xa63c…6a29</code>) with Etherscan button.</div>
    </div>
  </div>

  <div class="fig-box">
    <img src="{shot_history}" alt="Session transaction history table" />
    <div class="fig-cap"><span>Figure 10.9:</span> Live <strong>Recent Transaction History</strong> audit trail recording the confirmed Direct Transfer (<code>100 CRS</code>), Approve (<code>50 CRS</code>), Revoke (<code>0 CRS</code>), Volunteering Award (<code>10 CRS</code>), and Cancelled Academic Participation preview (<code>20 CRS</code>, no tx hash).</div>
  </div>
</section>

<!-- PAGE 17: CHAPTER 11 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 11</div>
  <h1>Local Hardhat Validation &amp; Gas Analysis</h1>

  <p>
    In addition to our live Sepolia tests, <code>scripts/verify-local.js</code> executed the complete mandatory
    three-wallet acceptance scenario and OpenZeppelin revert checks on a fresh local Hardhat node (<code>31337</code>,
    contract <code>0x5FbDB2315678afecb367f032d93F642f64180aa3</code>). Full hashes are archived in
    <code>docs/LOCAL_EVIDENCE.md</code>.
  </p>

  <table>
    <thead>
      <tr><th style="width:29%;">Operation</th><th style="width:12%;">Status</th><th style="width:8%;">Blk</th><th style="width:11%;">Gas</th><th>Expected vs. Actual State</th></tr>
    </thead>
    <tbody>
      <tr><td>Initial Deploy</td><td>DEPLOYED</td><td>1</td><td>973,217</td><td><code>A=1,000,000; B=0; C=0; Allow=0</code> (Match)</td></tr>
      <tr><td>A transfers 100 to B</td><td>CONFIRMED</td><td>2</td><td>52,222</td><td><code>A=999,900; B=100; C=0</code> (Match)</td></tr>
      <tr><td>A approves B for 50</td><td>CONFIRMED</td><td>3</td><td>46,964</td><td>Balances unchanged; <code>Allow(A&rarr;B)=50</code> (Match)</td></tr>
      <tr><td>B sends 30 (A &rarr; C)</td><td>CONFIRMED</td><td>4</td><td>58,464</td><td><code>A=999,870; B=100; C=30; Allow=20</code> (Match)</td></tr>
      <tr><td>B tries 21 more from A</td><td>REJECTED</td><td>&mdash;</td><td>&mdash;</td><td><code>ERC20InsufficientAllowance</code>; unchanged</td></tr>
      <tr><td>C tries to send 31</td><td>REJECTED</td><td>&mdash;</td><td>&mdash;</td><td><code>ERC20InsufficientBalance</code>; unchanged</td></tr>
      <tr><td>A revokes B (<code>approve 0</code>)</td><td>CONFIRMED</td><td>7</td><td>24,980</td><td><code>Allow=0; supply=1,000,000</code> (Match)</td></tr>
      <tr><td>Volunteering 10 to D</td><td>CONFIRMED</td><td>8</td><td>52,210</td><td><code>D=10.0; A=999,860</code> (Match)</td></tr>
    </tbody>
  </table>

  <div class="two-col">
    <div class="fig-box compact">
      <img src="{fig_del}" alt="Delegated spending lifecycle chart" />
      <div class="fig-cap"><span>Figure 11.1:</span> Allowance cap drops from 50 to 20 after delegated spending, then 0 upon revocation.</div>
    </div>
    <div class="fig-box compact">
      <img src="{fig_gas}" alt="Gas metrics bar chart" />
      <div class="fig-cap"><span>Figure 11.2:</span> Actual gas consumption on Hardhat Localhost. Revocation is cheapest (24,980 gas).</div>
    </div>
  </div>
</section>

<!-- PAGE 18: CHAPTER 12 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 12</div>
  <h1>Campus Achievement Rewards (Group Feature)</h1>

  <h2>12.1 Workflow &amp; User Experience</h2>
  <p>
    Our group's assigned feature transforms standard ERC-20 token transfers into a structured academic recognition
    workflow inside the <strong>Issue Reward</strong> tab and dashboard tiles:
  </p>
  <ol>
    <li><strong>Select Category Tile:</strong> Coordinator chooses <em>Volunteering</em> (<code>10 CRS</code> suggested), <em>Academic Participation</em> (<code>20 CRS</code> suggested), or <em>Mentoring</em> (<code>15 CRS</code> suggested).</li>
    <li><strong>Enter Student Details:</strong> Pastes the student's public wallet address, confirms or adjusts the CRS amount, and optionally types a session-only activity note.</li>
    <li><strong>Preview Award:</strong> Displays the exact sender, recipient, category tag, amount, on-chain method (<code>ERC20.transfer(to, amount)</code>), and an explicit disclosure banner before opening MetaMask.</li>
    <li><strong>Confirm or Cancel:</strong>
      <ul>
        <li><strong>Confirm Reward:</strong> Submits a real ERC-20 transfer, waits for confirmation, refreshes live balances, and renders a green <strong>Confirmed Receipt</strong> card tagged with the selected category for the current session only.</li>
        <li><strong>Cancel:</strong> Clears the draft immediately, logs a <code>Cancelled</code> entry in session history, sends <strong>zero</strong> blockchain transactions, and leaves all token balances unchanged.</li>
      </ul>
    </li>
  </ol>

  <div class="fig-box compact">
    <img src="{fig_ach}" alt="Achievement reward acceptance chart" />
    <div class="fig-cap"><span>Figure 12.1:</span> Confirmed Volunteering award increases student balance by exactly <code>10 CRS</code>; cancelled Academic Participation award produces <code>0 CRS</code> change.</div>
  </div>

  <h2>12.2 Verified On-Chain Test Note</h2>
  <div class="callout teal">
    <strong>Sepolia Confirmation:</strong> Volunteering award of <code>10 CRS</code> to Student Account C
    (<code>0xE0FC…d33C</code>) confirmed in Sepolia Block <code>#12437977</code>
    (Tx <code>0xa63cb4c6889ba3f9a0eda28b9094d9fd748fc9af59e2edf726d8c5fd01896a29</code>), followed by previewing and
    cancelling a <code>20 CRS</code> Academic Participation award (zero tx hash, shown as <em>Cancelled</em> in Figure 10.9).
  </div>
</section>

<!-- PAGE 19: CHAPTER 13 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 13</div>
  <h1>Challenges, Honest Limitations &amp; Future Scope</h1>

  <h2>13.1 Real Engineering Challenges Encountered &amp; Solved</h2>
  <table>
    <thead>
      <tr><th style="width:30%;">Real Issue Hit</th><th>Root Cause &amp; How We Resolved It</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>PowerShell Path Brackets</strong></td><td>Project folder name contains <code>[ blockchain ]</code>, which PowerShell treats as wildcard characters; resolved by consistently using <code>-LiteralPath</code> and absolute paths.</td></tr>
      <tr><td><strong>Chai <code>decimals()</code> Type Error</strong></td><td>Ethers v6 returns <code>decimals()</code> as BigInt <code>18n</code>, causing initial test #3 failure against JS number <code>18</code>; fixed with <code>Number(await token.decimals())</code> &rarr; 13/13 passing.</td></tr>
      <tr><td><strong>New MetaMask Multi-Chain UI</strong></td><td>Free Sepolia ETH displays as <code>$0.00</code> on MetaMask's home screen and network rows are toggles rather than clickable selectors; verified funded <code>0.05 ETH</code> directly on Sepolia Etherscan.</td></tr>
      <tr><td><strong>Alchemy Default Mainnet URL</strong></td><td>Alchemy onboarding displayed <code>eth-mainnet</code> by default; updated endpoint host to <code>eth-sepolia</code> with the same API key inside local <code>.env</code>.</td></tr>
      <tr><td><strong><code>HH8</code> Short Private Key</strong></td><td>Initial <code>.env</code> entry contained the 42-char public wallet address instead of the 64-char private key; replaced safely from MetaMask Account Details before deploying.</td></tr>
      <tr><td><strong>Delegated Transfer Snapshot</strong></td><td>On Sepolia, our captured screenshot demonstrates the <em>rejected</em> insufficient-allowance case directly, while the confirmed <code>30 CRS</code> <code>transferFrom</code> sequence was validated cleanly on Hardhat Localhost (Block <code>#4</code>) and automated tests #9 &amp; #13.</td></tr>
    </tbody>
  </table>

  <h2>13.2 Honest Prototype Limitations</h2>
  <ul>
    <li><strong>Interface-Only Achievement Labels:</strong> Categories live in browser <code>sessionStorage</code>; the smart contract records only token transfers and does not verify offline participation, attendance, or identity.</li>
    <li><strong>Session-Scoped History:</strong> Closing the browser tab clears <code>sessionStorage</code> tags, though on-chain token movements remain permanently verifiable via <em>Sync On-Chain Events</em> or Etherscan.</li>
    <li><strong>Single Coordinator Treasury:</strong> The entire initial <code>1,000,000 CRS</code> supply is assigned to one deployer wallet rather than a multi-signature treasury.</li>
    <li><strong>Testnet Scope:</strong> Intended strictly for educational demonstration with free test ETH—not production financial value.</li>
  </ul>

  <h2>13.3 Proposed Future Improvements</h2>
  <ul>
    <li><strong>On-Chain Achievement Attestations:</strong> Emit structured achievement events or attach EAS/IPFS credential hashes so category tags survive across browsers permanently.</li>
    <li><strong>Multi-Signature Treasury Governance:</strong> Move coordinator control to a Safe (multi-sig) contract requiring multiple faculty approvals for large distributions.</li>
    <li><strong>Persistent Event Indexing:</strong> Pair with a subgraph or lightweight read-only indexer to render cross-device student transcripts automatically.</li>
    <li><strong>Privacy-Preserving Campus SSO:</strong> Bind institutional emails to student wallets off-chain without publishing personal data on the public blockchain.</li>
  </ul>
</section>

<!-- PAGE 20: CHAPTER 14 -->
<section class="page">
  <div class="ch-eyebrow">Chapter 14</div>
  <h1>Team Contributions, Conclusion &amp; References</h1>

  <h2>14.1 Individual Team Contributions (Group 03)</h2>
  <table>
    <thead>
      <tr><th style="width:24%;">Team Member</th><th style="width:18%;">Enrollment No.</th><th>Individual Contribution &amp; Viva Ownership</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Shoury Thakur</strong></td><td><code>0112CS241184</code></td><td>Smart contract development (<code>CampusRewardToken.sol</code>), Hardhat/Sepolia deployment script (<code>deploy.js</code>), system architecture, and live Sepolia/GitHub/Vercel setup.</td></tr>
      <tr><td><strong>Vansh Vishway</strong></td><td><code>0112CS241219</code></td><td>Automated Hardhat/Chai test suite (13 passing tests), local acceptance verification (<code>verify-local.js</code>), gas analysis, and evidence documentation.</td></tr>
      <tr><td><strong>Sourabh Rajak</strong></td><td><code>0112CS241196</code></td><td>Bright violet/indigo academic dashboard (<code>index.html</code>, <code>style.css</code>), MetaMask wallet connection, network switching, stale config detection, and Ethers.js v6 error decoding.</td></tr>
      <tr><td><strong>Yash Ghosh</strong></td><td><code>0112CS241229</code></td><td>Campus Achievement Rewards workflow (tiles, preview, confirm/cancel, session receipts), history tracking, <code>README.md</code>, 15-slide PPTX, and Final Project Report PDF.</td></tr>
    </tbody>
  </table>

  <h2>14.2 Conclusion</h2>
  <p>
    The <strong>Campus Reward System (CRS)</strong> successfully demonstrates an end-to-end decentralized academic reward
    workflow. We engineered and compiled a minimal, audited OpenZeppelin ERC-20 token (<code>1,000,000 CRS</code>),
    verified all standard and invalid edge cases through <strong>13 passing automated Hardhat tests</strong>, captured
    authentic local blockchain evidence, deployed live to <strong>Ethereum Sepolia Testnet</strong>
    (<code>0xbF9a143985900679CE66967F1649eBFC3650EA13</code>), published clean secret-free source code to
    <strong>GitHub</strong>, and hosted a responsive MetaMask-connected dashboard on <strong>Vercel</strong>.
    All required features—including our group-specific achievement preview/confirm/cancel workflow—operate reliably and are
    transparently verified through real screenshots and Etherscan links.
  </p>

  <h2>14.3 References</h2>
  <ol style="font-size:8.6pt;">
    <li>Ethereum ERC-20 Token Standard (EIP-20): https://eips.ethereum.org/EIPS/eip-20</li>
    <li>OpenZeppelin Contracts v5.2.0 Documentation: https://docs.openzeppelin.com/contracts/5.x/</li>
    <li>Hardhat Documentation (v2.26.x): https://hardhat.org/docs</li>
    <li>Ethers.js v6 Documentation: https://docs.ethers.org/v6/</li>
    <li>Ethereum Sepolia Etherscan Explorer: https://sepolia.etherscan.io/</li>
    <li>MetaMask Developer Documentation: https://docs.metamask.io/</li>
    <li>BGI / Blockchain CoE — <em>Campus Reward System Student Project Brief &amp; Assignment Deck</em> (Sir Sreeman K).</li>
  </ol>

  <h2>14.4 Final Submission Checklist</h2>
  <table>
    <thead>
      <tr><th style="width:42%;">Mandatory Deliverable</th><th style="width:16%;">Status</th><th>Location / Link</th></tr>
    </thead>
    <tbody>
      <tr><td>Solidity contract, tests &amp; deploy script</td><td><span class="badge-ok">COMPLETE</span></td><td><code>contracts/</code>, <code>test/</code>, <code>scripts/</code> on GitHub</td></tr>
      <tr><td>GitHub repository (zero secrets)</td><td><span class="badge-ok">COMPLETE</span></td><td><code>shourry/Campus-Reward-System-Blockchain-</code></td></tr>
      <tr><td>Live Vercel website URL</td><td><span class="badge-ok">COMPLETE</span></td><td><code>campus-reward-system-blockchain.vercel.app</code></td></tr>
      <tr><td>Sepolia contract + Etherscan tx links</td><td><span class="badge-ok">COMPLETE</span></td><td><code>0xbF9a…EA13</code> (Block <code>#12437118</code>)</td></tr>
      <tr><td>Real screenshots (11 verified PNGs)</td><td><span class="badge-ok">COMPLETE</span></td><td><code>docs/Screenshots/</code> &amp; Chapter 10</td></tr>
      <tr><td>Project Presentation (15 slides PPTX)</td><td><span class="badge-ok">COMPLETE</span></td><td><code>docs/Campus_Reward_System_Presentation.pptx</code></td></tr>
      <tr><td>Project Report (20-page PDF)</td><td><span class="badge-ok">COMPLETE</span></td><td><code>docs/Campus_Reward_System_Final_Report.pdf</code></td></tr>
      <tr><td>Demo Video + Google Drive + Form</td><td>User upload</td><td>Upload to <code>CRS_Project_Group03</code> (Viewer)</td></tr>
    </tbody>
  </table>
</section>

</body>
</html>
"""

HTML_OUT.write_text(report_html, encoding="utf-8")
print("Wrote HTML report:", HTML_OUT)

edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge):
    edge = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

subprocess.run([
    edge,
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={PDF_OUT}",
    HTML_OUT.resolve().as_uri(),
], check=True)

print("Wrote PDF report:", PDF_OUT, "size:", os.path.getsize(PDF_OUT), "bytes")
