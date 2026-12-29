# Ethereum Sepolia Deployment & Live Transaction Evidence

- **Network:** Ethereum Sepolia Testnet (`Chain ID: 11155111`)
- **Contract Name:** `CampusRewardToken`
- **Token Name / Symbol:** `Campus Reward System` (`CRS`)
- **Decimals:** `18`
- **Total Supply:** `1,000,000.0 CRS` (fixed; minted once to deployer)
- **Contract Address:** `0xbF9a143985900679CE66967F1649eBFC3650EA13`
- **Deployer Wallet (Account A):** `0x1BFDAf3c43c569A20862Fc08F67E20dfE05b2C06`
- **Account B (Delegate):** `0xE80c3f2d8a6f62b35212543CfF7F29656fD400E4`
- **Account C (Student Recipient):** `0xE0FC681832550f8a376dB05F7e63ED4c2513d33C`
- **Deployment Tx Hash:** `0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d`
- **Deployment Block:** `12437118`
- **Estimated Gas:** `6413344`
- **Actual Gas Used:** `6361687`
- **Effective Gas Price:** `0.999995601 gwei`
- **Actual Fee Paid:** `0.006361659014938887 ETH`

## Etherscan & Live Project Links

- **Live Website (Vercel):** https://campus-reward-system-blockchain.vercel.app
- **GitHub Repository:** https://github.com/shourry/Campus-Reward-System-Blockchain-
- **Contract Page:** https://sepolia.etherscan.io/address/0xbF9a143985900679CE66967F1649eBFC3650EA13
- **Deployment Transaction:** https://sepolia.etherscan.io/tx/0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d
- **ERC-20 Token Transfers:** https://sepolia.etherscan.io/token/0xbF9a143985900679CE66967F1649eBFC3650EA13
- **Deployer Wallet History:** https://sepolia.etherscan.io/address/0x1BFDAf3c43c569A20862Fc08F67E20dfE05b2C06

## Verified Live Sepolia Transactions (Captured on Vercel + Etherscan)

| Operation | Block | Tx Hash | Fee (ETH) | Status |
|---|---:|---|---:|---|
| Faucet Funding (`0.05 SepoliaETH`) | `12436948` | `0x98ee25faa86...` | `0.00000005` | Confirmed |
| Contract Deployment (Mint `1,000,000 CRS`) | `12437118` | `0x0e354c3f17a015c83d46f2c80d636fab91fb79ba89261f4164947017b99c6a4d` | `0.00636165` | Confirmed |
| Transfer `100 CRS` (A → B) | `12437868` | `0x4c3b74b599...95b1` | `0.00075968` | Confirmed |
| Approve `50 CRS` (A → B) | `12437901` | `0x6972a832dd19f644bb9bdff43e07ef968564a760232b6ac5b69ab300aed42ba1` | `0.00019339` | Confirmed |
| Delegated Transfer Attempt (`30 CRS`, insufficient allowance) | — | N/A (blocked by pre-check) | `0` | Rejected (Expected) |
| Revoke Allowance (A → B = `0`) | `12437953` | `0xba3fd8bdfa4e0f2060a6f7e946ac676a7bcbe4a8786c2d5e082d78a3c56aaeff` | `0.00003706` | Confirmed |
| Achievement Award: Volunteering (`10 CRS`, A → C) | `12437977` | `0xa63cb4c6889ba3f9a0eda28b9094d9fd748fc9af59e2edf726d8c5fd01896a29` | `0.00069525` | Confirmed |
| Achievement Award: Academic (`20 CRS`, Cancel) | — | N/A (cancelled before sign) | `0` | Cancelled |
