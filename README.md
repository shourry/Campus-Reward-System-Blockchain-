# Campus Reward System (CRS)

An educational ERC-20 token and MetaMask-connected web portal for distributing, inspecting, and auditing student achievement credits on **Hardhat Localhost (Chain ID `31337`)** and **Ethereum Sepolia Testnet (Chain ID `11155111`)**.

Developed by **Group 03 — 5th Semester, Dept. of Computer Science & Engineering**  
**Bansal Institute of Science and Technology, Bhopal**  
**Faculty Guide:** Sir Sreeman K

---

## Team Members & Contributions

| # | Name | Enrollment No. | Responsibility |
|---:|---|---|---|
| 1 | Shoury Thakur | `0112CS241184` | ERC-20 smart contract (`CampusRewardToken.sol`), deployment script, and system architecture |
| 2 | Vansh Vishway | `0112CS241219` | Automated Hardhat test suite, local/Sepolia deployment verification, and evidence logs |
| 3 | Sourabh Rajak | `0112CS241196` | Responsive dashboard UI (`index.html`, `style.css`), MetaMask integration, and Ethers.js v6 logic |
| 4 | Yash Ghosh | `0112CS241229` | Achievement reward workflow, session history, `README.md`, project report, and presentation |

---

## Scope & Safety Notice

- **Educational test-only prototype.** Use dedicated test wallets and test ETH only.
- **No real money, personal data, or offline verification.** Achievement categories (`Volunteering`, `Academic Participation`, `Mentoring`) are interface-only labels stored in browser `sessionStorage`. Every confirmed award executes a standard ERC-20 `transfer()` and does **not** prove offline participation, attendance, or eligibility.
- **Fixed supply.** Exactly `1,000,000 CRS` (18 decimals) minted once to the deployer at deployment time. There is no external `mint`, `burn`, payable checkout, or custom ownership logic.
- **Never commit secrets.** `.env`, private keys, recovery phrases, and secret RPC URLs must never be pushed to GitHub or shared in screenshots.

---

## Key Features

1. **MetaMask Wallet Integration:** Connect/disconnect session handling, live network badge, `accountsChanged` and `chainChanged` listeners, one-click network switching, stale contract detection (`eth_getCode`), and **Add CRS to MetaMask**.
2. **Token Dashboard:** Reads `name()`, `symbol()`, `decimals()`, `totalSupply()`, and `balanceOf()` directly from the deployed contract, plus milestone indicators and recent activity.
3. **Direct Transfer & Balance Lookup:** Send CRS with client-side validation and pre-flight balance checks; query any public wallet's balance without gas.
4. **Mentor Allowance Controls:** Approve a spender limit, check remaining allowance, execute delegated transfers (`transferFrom`), and revoke allowance back to `0`.
5. **Campus Achievement Rewards (Group Feature):**
   - Three achievement tiles: **Volunteering** (`10 CRS`), **Academic Participation** (`20 CRS`), and **Mentoring** (`15 CRS`).
   - Full **Preview Award → Confirm / Cancel** flow.
   - Cancelling sends zero blockchain transactions and leaves all balances unchanged.
   - Confirming executes a real ERC-20 `transfer()` and displays a category-tagged receipt for the current browser session.
6. **Transaction History & Etherscan Links:** Session-stored audit trail with pending/confirmed/rejected/cancelled states, optional on-chain `Transfer` event sync, and direct Sepolia Etherscan links on Chain ID `11155111`.

---

## Technology Stack & Versions

| Layer | Technology / Version |
|---|---|
| Smart Contract | Solidity `0.8.20`, OpenZeppelin Contracts `@openzeppelin/contracts@5.2.0` |
| Development & Testing | Hardhat `2.26.3`, `@nomicfoundation/hardhat-ethers@3.0.8`, Chai |
| Blockchain Client | Ethers.js `6.13.5`, MetaMask |
| Frontend & Build | HTML5, CSS3, ES Modules JavaScript, Vite |
| Environment Config | `dotenv` |
| Runtime | Node.js `22.x LTS` recommended *(verified working on Node `v24.15.0`)* |
| Testnet / Hosting | Ethereum Sepolia (`11155111`), Etherscan, GitHub, Vercel |

---

## Project Structure

```text
CAMPUS REWARD SYSTEM(CRS) [ blockchain ]/
├── contracts/
│   └── CampusRewardToken.sol        # Fixed-supply OpenZeppelin ERC-20 contract
├── scripts/
│   ├── deploy.js                    # Deploys & updates frontend/contract-config.json
│   └── verify-local.js              # Runs 3-wallet + achievement check, saves evidence
├── test/
│   └── CampusRewardToken.test.js    # 13 automated Hardhat/Chai tests
├── frontend/
│   ├── index.html                   # Bright academic dashboard markup
│   ├── style.css                    # Responsive violet/indigo design system
│   ├── app.js                       # Ethers.js v6 + MetaMask + UI logic
│   └── contract-config.json         # Public (non-secret) ABI & deployed addresses
├── docs/
│   ├── TEST_OUTPUT.txt              # Captured Hardhat test output
│   ├── LOCAL_EVIDENCE.md            # Captured local tx hashes, gas & validation table
│   └── PROJECT_REPORT.md            # Full academic project report
├── hardhat.config.js
├── vite.config.js
├── vercel.json
├── package.json
├── package-lock.json
├── .env.example
├── .gitignore
└── README.md
```

---

## Clean-PC Setup (Step-by-Step)

### Prerequisites
- Node.js (`22.x LTS` recommended; npm included)
- Git
- Google Chrome + MetaMask browser extension
- Visual Studio Code (recommended)

### 1. Clone and Restore Dependencies

```bash
git clone https://github.com/<YOUR_USERNAME>/Campus-Reward-System.git
cd Campus-Reward-System
npm install
```

*(On Windows PowerShell if script execution blocks `npm`, use `npm.cmd` and `npx.cmd`.)*

### 2. Configure Safe Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

For **local testing only**, you do **not** need to fill `.env`.  
For **Sepolia deployment**, add your own private credentials to `.env`:

```env
SEPOLIA_RPC_URL=https://eth-sepolia.g.alchemy.com/v2/YOUR_KEY
PRIVATE_KEY=YOUR_DEDICATED_TEST_WALLET_PRIVATE_KEY
```

### 3. Compile the Smart Contract

```bash
npx hardhat compile
```

### 4. Run Automated Tests (13 Tests)

```bash
npx hardhat test
```

Expected: `13 passing` (covers metadata, fixed supply, deployer balance, transfer, insufficient balance revert, approve, `transferFrom`, exceeded allowance revert, revocation, zero-address revert, and the complete A/B/C three-wallet acceptance scenario).

### 5. Run Local Blockchain & Deploy

Open **Terminal 1** and keep it running:

```bash
npx hardhat node
```

Open **Terminal 2**:

```bash
npx hardhat run scripts/deploy.js --network localhost
```

`deploy.js` automatically regenerates the public contract configuration at `frontend/contract-config.json` (ABI, deployed address, chain ID, tx hash, block, and gas metrics).

To run the full automated 3-wallet + achievement verification and regenerate `docs/LOCAL_EVIDENCE.md`:

```bash
npx hardhat run scripts/verify-local.js --network localhost
```

### 6. Configure MetaMask for Localhost (`31337`)

Add a custom network in MetaMask:
- **Network Name:** `Hardhat Localhost`
- **New RPC URL:** `http://127.0.0.1:8545`
- **Chain ID:** `31337`
- **Currency Symbol:** `ETH`

Import 3–4 test accounts shown in **Terminal 1** (`npx hardhat node`) using their local test private keys. **Never send real ETH or reuse Hardhat test keys on any public network.**

### 7. Launch the Frontend

```bash
npm run dev
```

Open `http://localhost:5173/` in Chrome, click **Connect Wallet**, and confirm on MetaMask.

To build the production bundle:

```bash
npm run build
```

---

## Deploying to Ethereum Sepolia (`11155111`)

1. Ensure your dedicated MetaMask test wallet is on **Sepolia** and holds test ETH from a Sepolia faucet.
2. Put your HTTPS `SEPOLIA_RPC_URL` (e.g., Alchemy/Infura) and test wallet `PRIVATE_KEY` in `.env` (never commit `.env`).
3. Deploy:
   ```bash
   npx hardhat run scripts/deploy.js --network sepolia
   ```
4. `scripts/deploy.js` automatically records the Sepolia address, deployer, block, tx hash, and gas metrics in `frontend/contract-config.json` and sets `defaultChainId` to `11155111`.
5. Rebuild (`npm run build`), verify locally with MetaMask on Sepolia, and record your live contract link at:
   - `https://sepolia.etherscan.io/address/<SEPOLIA_CONTRACT_ADDRESS>`
6. Commit the updated **public** `frontend/contract-config.json` (never `.env`) and push to GitHub.

### Current Deployment Status
- **Ethereum Sepolia (`11155111`):** **LIVE & DEPLOYED!** — see [docs/SEPOLIA_EVIDENCE.md](docs/SEPOLIA_EVIDENCE.md).
  - Contract Address: `0xbF9a143985900679CE66967F1649eBFC3650EA13`
  - Deployer Address: `0x1BFDAf3c43c569A20862Fc08F67E20dfE05b2C06`
  - Deployment Tx Hash: `0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d` (Block `12437118`)
  - Etherscan Contract: https://sepolia.etherscan.io/address/0xbF9a143985900679CE66967F1649eBFC3650EA13
  - Etherscan Deploy Tx: https://sepolia.etherscan.io/tx/0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d
- **Hardhat Localhost (`31337`):** Deployed and verified — see [docs/LOCAL_EVIDENCE.md](docs/LOCAL_EVIDENCE.md).
  - Contract Address: `0x5FbDB2315678afecb367f032d93F642f64180aa3`
  - Deployment Tx Hash: `0xc89236e959b39697bb05eb0489e9f0d84ed7b5997ad89ae67d83aef1c643040c`
- **Public Vercel URL:** https://campus-reward-system-blockchain.vercel.app
- **GitHub Repository:** https://github.com/shourry/Campus-Reward-System-Blockchain-

---

## Hosting on Vercel

1. Push this repository to GitHub as `Campus-Reward-System`.
2. Log into [Vercel](https://vercel.com), click **Add New → Project**, and import `Campus-Reward-System`.
3. `vercel.json` configures Vite automatically:
   - **Install Command:** `npm install`
   - **Build Command:** `npm run build`
   - **Output Directory:** `frontend/dist`
4. Click **Deploy**. Confirm your live URL connects to Sepolia (`11155111`), not localhost.

---

## Usage Walkthrough (Demo Sequence)

1. **Connect:** Open the site → click **Connect Wallet** → verify address, chain name, `Campus Reward System`, `1,000,000 CRS` supply, and balance.
2. **Distribute (Account A):** Go to **Wallet & Balance** → transfer `100 CRS` to Account B → verify `A = 999,900`, `B = 100`.
3. **Approve (Account A):** Go to **Mentor Allowance** → approve Account B for `50 CRS`.
4. **Delegated Transfer (Account B):** Switch MetaMask to Account B → **Transfer From** `30 CRS` from A to C → verify `A = 999,870`, `B = 100`, `C = 30`, allowance `= 20`.
5. **Rejected Operations:** Attempt `21 CRS` more from B (exceeds remaining allowance) and `31 CRS` from C (exceeds balance) → verify both fail and state stays unchanged.
6. **Revoke (Account A):** Switch back to A → revoke B's allowance (`approve(B, 0)`) → confirm allowance is `0`.
7. **Achievement Award (Coordinator):** Go to **Issue Reward** → select **Volunteering** → enter student address & `10 CRS` → **Preview Award** → **Confirm Reward** → inspect category-tagged receipt. Next select **Academic Participation** → preview → **Cancel** → confirm zero tx sent and no balance change.

---

## Verification Results Summary

- **Automated Hardhat Tests:** `13 passing (2s)` — full output in [docs/TEST_OUTPUT.txt](docs/TEST_OUTPUT.txt).
- **Local End-to-End Evidence:** All confirmed transactions, expected reverts, block numbers, and gas usage recorded in [docs/LOCAL_EVIDENCE.md](docs/LOCAL_EVIDENCE.md).

---

## Known Limitations

- Achievement categories are **interface-only session tags**; the ERC-20 contract does not validate offline eligibility, attendance, or certificates.
- Browser `sessionStorage` clears when the tab closes (on-chain events remain verifiable via **Sync On-Chain Events** or Etherscan).
- Fixed initial supply resides in a single coordinator deployer wallet; production deployments would need multi-sig treasury governance and on-chain credential attestation.

---

## Troubleshooting

| Issue | Resolution |
|---|---|
| **Stale Contract Configuration** error after restarting `hardhat node` | Local chain state resets on restart. Run `npx hardhat run scripts/deploy.js --network localhost` to redeploy and refresh `frontend/contract-config.json`. |
| **MetaMask Nonce Too High** after restarting local node | In MetaMask → Settings → Advanced → **Clear activity tab data** (resets cached local nonces only). |
| **Unsupported Network** warning | Click **Switch to Sepolia** or **Local (31337)** inside the dashboard header strip. |
| PowerShell blocks `npx` / `npm` scripts | Use `npx.cmd` and `npm.cmd` in Windows PowerShell. |
| Node.js version note | Brief specifies Node `22.x LTS`; Hardhat may print a version warning on Node `24.x` though compilation, tests, and local node all pass here. Use `nvm` with Node 22 LTS if your lab machine requires exact parity. |
| `SEPOLIA_RPC_URL` / `PRIVATE_KEY` missing | Ensure `.env` exists in the project root with real values before running `deploy:sepolia`. |

---

## License

MIT License — Educational Project Prototype.
