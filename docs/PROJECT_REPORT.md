# Campus Reward System (CRS) — Project Report

**Institute:** Bansal Institute of Science and Technology, Bhopal  
**Department:** Computer Science & Engineering  
**Semester:** 5th Semester  
**Group Number:** Group 03  
**Faculty Guide:** Sir Sreeman K  
**Token Standard:** ERC-20 (`Campus Reward System`, Symbol: `CRS`, 18 Decimals, Fixed Supply: `1,000,000 CRS`)  
**Networks:** Hardhat Localhost (`31337`) and Ethereum Sepolia Testnet (`11155111`)

### Group Members & Individual Contributions

| # | Name | Enrollment No. | Individual Contribution |
|---:|---|---|---|
| 1 | Shoury Thakur | `0112CS241184` | Smart contract design (`CampusRewardToken.sol`), deployment script (`deploy.js`), and overall DApp architecture |
| 2 | Vansh Vishway | `0112CS241219` | Automated Hardhat/Chai test suite (13 test cases), local verification script, gas/evidence capture, and Sepolia checklist |
| 3 | Sourabh Rajak | `0112CS241196` | Responsive frontend dashboard (`index.html`, `style.css`), MetaMask connection, network switching, and Ethers.js v6 integration |
| 4 | Yash Ghosh | `0112CS241229` | Campus Achievement Rewards workflow (tiles, preview/cancel, session receipt), history tracking, `README.md`, report, and 15-slide PPTX |

---

## 1. Project Title

**Campus Reward System (CRS): An Educational ERC-20 Token & MetaMask-Integrated Academic Recognition Portal**

---

## 2. Introduction

Universities regularly reward students for co-curricular and academic achievements such as volunteering drives, technical workshops, hackathons, and peer mentoring. Traditionally, these recognitions are logged on paper certificates, Excel sheets, and isolated departmental forms. The **Campus Reward System (CRS)** demonstrates how an ERC-20 token deployed on an Ethereum-compatible blockchain transforms reward tracking into a transparent, auditable digital ledger that students, mentors, and coordinators can inspect independently through a browser and MetaMask.

This prototype is strictly educational and test-only: it uses dedicated test wallets, Hardhat Localhost (`31337`), and Ethereum Sepolia (`11155111`). No real funds or personal student information are collected.

---

## 3. Problem Statement

Under manual record-keeping:
- Student achievement credits remain fragmented across forms, PDFs, and paper certificates.
- Students cannot check a single reliable balance of their recognized campus credits.
- Coordinators struggle to reconcile issued awards or prove when a distribution happened.
- Delegating limited reward budgets to faculty mentors lacks an enforceable spending cap.

A fixed-supply ERC-20 smart contract combined with a wallet-connected web application resolves these issues by providing verifiable balances, atomic transfers, enforceable allowances, and instant transaction receipts.

---

## 4. Project Objectives

1. Implement a clean, fixed-supply ERC-20 token (`CampusRewardToken.sol`) using OpenZeppelin Contracts `5.2.0` and Solidity `0.8.20`.
2. Write and pass automated Hardhat tests covering metadata, supply, transfers, approvals, delegated spending, revocation, and invalid/revert scenarios.
3. Deploy locally on Hardhat (`31337`), capture genuine transaction evidence (hashes, blocks, gas, fees, reverts), and prepare seamless Ethereum Sepolia (`11155111`) deployment.
4. Build an original, bright, responsive academic dashboard using HTML, CSS, JavaScript (Vite), and Ethers.js v6 with MetaMask wallet integration.
5. Deliver the group-specific **Campus Achievement Rewards** workflow (`Volunteering`, `Academic Participation`, `Mentoring`) with **Preview → Confirm / Cancel** and session-only category-tagged receipts.
6. Provide clear error handling (invalid address, zero amount, insufficient balance/allowance, wrong network, disconnected wallet, user rejection, stale contract config, duplicate submission prevention).
7. Prepare reproducible GitHub documentation (`README.md`), Vercel hosting configuration, report, and a 15-slide presentation.

---

## 5. Technologies Used

| Technology | Version / Spec | Purpose |
|---|---|---|
| Solidity | `0.8.20` | ERC-20 smart contract language |
| OpenZeppelin Contracts | `5.2.0` | Audited standard `ERC20` implementation |
| Hardhat | `2.26.3` | Compilation, local blockchain node, testing, deployment |
| `@nomicfoundation/hardhat-ethers` | `3.0.8` | Ethers v6 integration plugin for Hardhat |
| Ethers.js | `6.13.5` | Provider, signer, formatting, and contract interaction |
| Chai | Latest dev | Test assertions in `CampusRewardToken.test.js` |
| HTML5 / CSS3 / JS | ES Modules | Academic dashboard UI and wallet state logic |
| Vite | Latest dev | Development server & production static bundler |
| MetaMask | Browser extension | Wallet connection, network switching, tx signing |
| dotenv | Latest | Local `.env` loading for Sepolia deployment |
| Node.js | `22.x LTS` recommended *(verified on `v24.15.0`)* | JavaScript runtime |
| Sepolia / Etherscan | Chain ID `11155111` | Public testnet & transaction verification |
| GitHub / Vercel | Cloud | Source control & static frontend hosting |

---

## 6. System Architecture

The application follows a clean four-layer Web3 architecture with no custom backend or database required:

![Campus Reward System Architecture](figures/architecture.png)

1. **User / Roles:** Reward Coordinator (holds initial 1,000,000 CRS treasury), Student Achiever (checks balance & transfers voluntarily), and Mentor (exercises limited approved spending via `transferFrom`).
2. **Browser UI + Ethers.js v6:** Static web bundle hosted locally (`localhost:5173`) or on Vercel (`frontend/dist`). Handles form validation, preview/cancel state, `sessionStorage` audit logs, and prepares ABI-encoded calls via `frontend/contract-config.json`.
3. **MetaMask Wallet:** Signs state-changing transactions (`transfer`, `approve`, `transferFrom`) without exposing private keys to the website.
4. **ERC-20 Smart Contract:** `CampusRewardToken` executes atomically on Hardhat (`31337`) or Sepolia (`11155111`) and returns state/receipts via RPC.

---

## 7. Smart Contract Development

File: `contracts/CampusRewardToken.sol`

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";

contract CampusRewardToken is ERC20 {
    constructor() ERC20("Campus Reward System", "CRS") {
        _mint(msg.sender, 1_000_000 * 10 ** decimals());
    }
}
```

### Design Rationale
- **Token Name / Symbol:** `Campus Reward System` (`CRS`), `18` decimals.
- **Fixed Supply:** `1,000,000 * 10^18` base units minted once to `msg.sender`.
- **No unnecessary surface area:** No external `mint`, `burn`, payable checkout, or custom ownership modifiers, reducing attack surface strictly to the project specification.
- **Standard Interface:** Inherits `name`, `symbol`, `decimals`, `totalSupply`, `balanceOf`, `transfer`, `allowance`, `approve`, and `transferFrom` plus `Transfer` / `Approval` events and OpenZeppelin v5 custom errors (`ERC20InsufficientBalance`, `ERC20InsufficientAllowance`).

Compilation result: `Compiled 6 Solidity files successfully (evm target: paris).`

---

## 8. Smart Contract Testing

File: `test/CampusRewardToken.test.js`  
Command: `npx hardhat test`  
Result: **13 passing (2s)** — exceeding the minimum 7 tests required by the brief and covering all 11 practical steps plus zero-address rejection and the full A/B/C scenario.

| # | Test Case | Expected Result | Status |
|---:|---|---|---|
| 1 | Token name | `"Campus Reward System"` | PASS |
| 2 | Token symbol | `"CRS"` | PASS |
| 3 | Decimals | `18` | PASS |
| 4 | Fixed total supply | `1,000,000 CRS` | PASS |
| 5 | Deployer initial balance | `1,000,000 CRS` | PASS |
| 6 | Standard transfer (`A -> B`, 100 CRS) | `A=999,900`, `B=100` | PASS |
| 7 | Transfer exceeding balance | Transaction reverted | PASS |
| 8 | Approval (`A -> B`, 50 CRS) | Allowance `= 50`, balances unchanged | PASS |
| 9 | Delegated transfer (`B` calls `transferFrom`, 30 CRS `A -> C`) | `A=999,870`, `C=30`, allowance `= 20` | PASS |
| 10 | Delegated transfer exceeding allowance (21 CRS) | Transaction reverted; state unchanged | PASS |
| 11 | Revoke allowance (`approve(B, 0)`) | Allowance `= 0` | PASS |
| 12 | Transfer to zero address (`0x0`) | Transaction reverted | PASS |
| 13 | Complete mandatory A/B/C scenario | Final sum `= 1,000,000 CRS` | PASS |

Full raw console output is archived in `docs/TEST_OUTPUT.txt`.

---

## 9. Frontend Development & Wireframe Design

Following the brief's visual direction, the UI uses a **bright academic dashboard** with off-white lavender surfaces (`#F6F5FC`), crisp white cards (`#FFFFFF`), deep indigo typography (`#241357`), and royal violet accents (`#6D28D9`).

### Navigation Architecture (Original Layout)

```text
+-----------------------------------------------------------------------------+
| [CRS] Campus Reward System | Achievement Dashboard | Issue Reward |         |
|                            | Wallet & Balance | Mentor Allowance | History  |
|                            | [Chain Pill] [Connect / Disconnect Wallet]     |
+-----------------------------------------------------------------------------+
| Educational test-only notice strip               | Contract: 0x5FbD…0aa3    |
+-----------------------------------------------------------------------------+
| KPI: Connected Wallet | Your CRS Balance | Token Supply | Active Chain      |
+-----------------------------------------------------------------------------+
| Hero Banner + Live Contract Specification Card                              |
| Achievement Tiles: [1. Volunteering 10] [2. Academic 20] [3. Mentoring 15]  |
| Session Milestones (1–4)              | Recent Activity Feed (latest 4)     |
+-----------------------------------------------------------------------------+
```

### Accessibility & Responsiveness
- Semantic `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, and `aria-live="polite"` status banner.
- Mobile breakpoints (`1024px`, `768px`, `480px`) stack cards, grids, navigation pills, and action buttons cleanly with zero horizontal page overflow.

---

## 10. MetaMask Integration

Implemented in `frontend/app.js` using Ethers.js `BrowserProvider`:
- Checks `window.ethereum` availability and guides users cleanly if MetaMask is absent.
- Requests accounts via `eth_requestAccounts`, resolves chain ID, and binds `accountsChanged` / `chainChanged` listeners.
- Automatically verifies bytecode presence using `provider.getCode(address)` to catch **stale contract configurations** (e.g., when a local Hardhat node restarts).
- Supports one-click network switching (`wallet_switchEthereumChain` / `wallet_addEthereumChain` fallback for error `4902`).
- Provides **Add CRS to MetaMask** (`wallet_watchAsset`) and clean session disconnect.

---

## 11. Token Transactions & Delegated Spending

Every write action validates inputs before invoking MetaMask, locks submit buttons (`isTxPending`) to prevent duplicate submissions, shows pending/confirmed/rejected states, refreshes live balances after confirmation, and records the action in `sessionStorage`:

- **Direct Transfer:** `contract.transfer(to, amount)` with pre-check against `balanceOf(currentAddress)`.
- **Balance Lookup:** Gas-free read via `contract.balanceOf(walletAddress)`.
- **Approve Spender:** `contract.approve(spender, amount)` without moving tokens.
- **Allowance Lookup:** Gas-free read via `contract.allowance(owner, spender)`.
- **Delegated Transfer:** `contract.transferFrom(owner, recipient, amount)` verifying both owner balance and caller's remaining allowance.
- **Revoke Allowance:** `contract.approve(spender, 0)`.

![Delegated Spending Lifecycle](figures/delegation_lifecycle.png)

---

## 12. Achievement Reward Functionality (Group-Specific Feature)

Located in the **Issue Reward** tab and linked directly from the three dashboard tiles:
1. **Select Category:** Volunteering (`10 CRS`), Academic Participation (`20 CRS`), or Mentoring (`15 CRS`).
2. **Enter Details:** Student wallet address, CRS amount, and optional session-only note.
3. **Preview Award:** Displays exact coordinator sender, student recipient, category tag, amount, on-chain method (`ERC20.transfer`), and scope disclaimer.
4. **Confirm or Cancel:**
   - **Confirm Reward** sends a real ERC-20 `transfer()` and generates a **Confirmed Receipt** card tagged with the achievement category for the current session only.
   - **Cancel** clears the preview, records a `Cancelled` entry in session history, sends **no** blockchain transaction, and changes **no** token balances.

![Achievement Reward Verification](figures/achievement_outcome.png)

> **Important Scope Note:** Achievement labels are strictly interface-level tags stored in `sessionStorage`. The smart contract itself records only the ERC-20 token movement and does not verify offline participation.

---

## 13. Deployment & Authentic Evidence (Local Hardhat `31337`)

Executed using `scripts/deploy.js` and `scripts/verify-local.js` against a live local Hardhat node (`http://127.0.0.1:8545`).

- **Contract Address:** `0x5FbDB2315678afecb367f032d93F642f64180aa3`
- **Deployer (Account A):** `0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266`
- **Account B (Delegate):** `0x70997970C51812dc3A010C7d01b50e0d17dc79C8`
- **Account C (Recipient):** `0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC`
- **Account D (Student):** `0x90F79bf6EB2c4f870365E785982E1f101E93b906`
- **Deployment Tx Hash:** `0xc89236e959b39697bb05eb0489e9f0d84ed7b5997ad89ae67d83aef1c643040c`
- **Deployment Block:** `1` | **Estimated / Actual Gas:** `973,217` | **Fee:** `0.001077761794921875 ETH`

### Expected vs. Actual Validation Table

| Operation | Status | Block | Gas Used | Expected State | Actual State |
|---|---|---:|---:|---|---|
| Initial deploy | DEPLOYED | 1 | 973,217 | A=1,000,000; B=0; C=0 | A=1,000,000.0; B=0.0; C=0.0; Allow=0.0 |
| A sends 100 to B | CONFIRMED | 2 | 52,222 | A=999,900; B=100 | A=999,900.0; B=100.0; C=0.0 |
| A approves B for 50 | CONFIRMED | 3 | 46,964 | Balances unchanged; Allow=50 | A=999,900.0; B=100.0; Allow=50.0 |
| B sends 30 A→C | CONFIRMED | 4 | 58,464 | A=999,870; B=100; C=30; Allow=20 | A=999,870.0; B=100.0; C=30.0; Allow=20.0 |
| B tries 21 more | REJECTED | — | — | Reverted; state unchanged | `ERC20InsufficientAllowance` (unchanged) |
| C tries to send 31 | REJECTED | — | — | Reverted; state unchanged | `ERC20InsufficientBalance` (unchanged) |
| A revokes B | CONFIRMED | 7 | 24,980 | Allow=0; supply=1,000,000 | Allow=0.0; supply=1,000,000.0 |
| Volunteering Award (10 to D) | CONFIRMED | 8 | 52,210 | D=10; A=999,860 | D=10.0; A=999,860.0 |
| Academic Award (20, Cancel) | CANCELLED | — | 0 | No tx; D unchanged | D=10.0 CRS (unchanged) |

![Gas Metrics](figures/gas_metrics.png)

*(Full transaction hashes are recorded in `docs/LOCAL_EVIDENCE.md`.)*

---

## 14. Sepolia Deployment & Etherscan Verification Status

The smart contract is **deployed live on Ethereum Sepolia Testnet (`11155111`)**:
- **Contract Address:** `0xbF9a143985900679CE66967F1649eBFC3650EA13`
- **Deployer Address:** `0x1BFDAf3c43c569A20862Fc08F67E20dfE05b2C06`
- **Deployment Tx Hash:** `0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d`
- **Block Number:** `12437118` | **Estimated Gas:** `6,413,344` | **Actual Gas Used:** `6,361,687` | **Fee:** `0.006361659014938887 ETH`
- **Etherscan Contract Link:** https://sepolia.etherscan.io/address/0xbF9a143985900679CE66967F1649eBFC3650EA13
- **Etherscan Deployment Tx:** https://sepolia.etherscan.io/tx/0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d
- **ERC-20 Token Page:** https://sepolia.etherscan.io/token/0xbF9a143985900679CE66967F1649eBFC3650EA13
- **GitHub Repository URL:** https://github.com/shourry/Campus-Reward-System-Blockchain-
- **Public Vercel URL:** https://campus-reward-system-blockchain.vercel.app

Full Sepolia records are saved in `docs/SEPOLIA_EVIDENCE.md`.

---

## 15. Results

- Smart contract compiled cleanly under Solidity `0.8.20` (`evm target: paris`).
- All **13/13** automated Hardhat tests passed in ~2 seconds.
- Production Vite frontend bundle compiled cleanly in under 1 second (`frontend/dist`).
- Full three-wallet acceptance scenario, expected OpenZeppelin reverts, and achievement confirm/cancel workflows all passed on Hardhat Localhost with total supply remaining strictly `1,000,000.0 CRS`.

---

## 16. Limitations

1. **Interface-Only Achievement Labels:** Category tags are stored in browser `sessionStorage` and do not prove offline event participation.
2. **Single Treasury Signer:** Initial supply rests in one deployer wallet rather than a multi-signature treasury.
3. **Session-Scoped History:** Closing the browser tab clears `sessionStorage` (mitigated partially by the on-chain **Sync On-Chain Events** button and Etherscan).
4. **Testnet Only:** Intended strictly for educational demonstration with test ETH.

---

## 17. Future Improvements

1. Emit an on-chain achievement event or store compact category hashes (e.g., IPFS/EAS attestations) for permanent verification.
2. Move the coordinator treasury to a multi-signature wallet (e.g., Safe) for departmental approval transparency.
3. Add event indexing (e.g., The Graph or backend indexer) for persistent cross-device reward transcripts.
4. Integrate campus SSO / verifiable credentials to bind student wallets safely without exposing PII on-chain.

---

## 18. Conclusion

The **Campus Reward System (CRS)** fulfills the complete end-to-end engineering objective: an audited OpenZeppelin ERC-20 token, comprehensive automated tests, authentic local transaction evidence, a bright responsive MetaMask-connected academic dashboard featuring the team's achievement reward workflow, and reproducible configuration ready for Ethereum Sepolia, GitHub, and Vercel deployment.
