# Local Hardhat Blockchain Verification Evidence

- **Generated at:** 2026-12-27T14:25:02.228Z
- **Network:** Hardhat Localhost (Chain ID: `31337`)
- **Contract Address:** `0x5FbDB2315678afecb367f032d93F642f64180aa3`
- **Deployer (Account A / Treasury):** `0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266`
- **Account B (Recipient / Delegate):** `0x70997970C51812dc3A010C7d01b50e0d17dc79C8`
- **Account C (Second Recipient):** `0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC`
- **Account D (Achievement Student):** `0x90F79bf6EB2c4f870365E785982E1f101E93b906`
- **Deployment Tx Hash:** `0xc89236e959b39697bb05eb0489e9f0d84ed7b5997ad89ae67d83aef1c643040c`
- **Deployment Block:** `1`
- **Estimated Gas (Deploy):** `973217`
- **Actual Gas Used (Deploy):** `973217`
- **Effective Gas Price:** `1.107421875 gwei`
- **Actual Fee Paid:** `0.001077761794921875 ETH`
- **Total Supply (After All Steps):** `1000000.0 CRS`

## Expected vs. Actual Validation Table

| Operation | Status | Tx Hash | Block | Gas Used | Fee (ETH) | Expected | Actual |
|---|---|---|---:|---:|---:|---|---|
| Initial deployment | DEPLOYED | `0xc89236e959b39697bb05eb0489e9f0d84ed7b5997ad89ae67d83aef1c643040c` | 1 | 973217 | 0.001077761794921875 | A=1000000.0, B=0.0, C=0.0, Allow=0.0 | A=1000000.0, B=0.0, C=0.0, Allow(A→B)=0.0 |
| A transfers 100 CRS to B | CONFIRMED | `0xbdadac3ac73d00b9adf54dd48fcd71e2bd619bb14b17f5a8de41d7a8af811768` | 2 | 52222 | 0.000051071835934336 | A=999900.0, B=100.0, C=0.0 | A=999900.0, B=100.0, C=0.0, Allow(A→B)=0.0, D=0.0 |
| A approves B for 50 CRS | CONFIRMED | `0xfc3d2899d59dcc1e535c3e474d6edaae9f53ba08431022ba8f9b138fb1540ec5` | 3 | 46964 | 0.000040208423547564 | Balances unchanged; Allow(A→B)=50.0 | A=999900.0, B=100.0, C=0.0, Allow(A→B)=50.0, D=0.0 |
| B sends 30 CRS from A to C (transferFrom) | CONFIRMED | `0xfaee46e125edc26b166e5876d9e33be9e2beac55c2c60b7d74520bf0c2716836` | 4 | 58464 | 0.000043817011390656 | A=999870.0, B=100.0, C=30.0, Allow=20.0 | A=999870.0, B=100.0, C=30.0, Allow(A→B)=20.0, D=0.0 |
| B attempts 21 CRS more from A | REJECTED (EXPECTED) | `N/A (reverted)` | - | - | - | Rejected; state unchanged | A=999870.0, B=100.0, C=30.0, Allow(A→B)=20.0 | Error: VM Exception while processing transaction: reverted with custom error 'ERC20InsufficientAllowance("0x70997970C51812dc3A010C7d01b50e0d17dc79C8", 20000000000000000000, 21000000000000000000)' |
| C attempts to send 31 CRS to B | REJECTED (EXPECTED) | `N/A (reverted)` | - | - | - | Rejected; state unchanged | A=999870.0, B=100.0, C=30.0, Allow(A→B)=20.0 | Error: VM Exception while processing transaction: reverted with custom error 'ERC20InsufficientBalance("0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC", 30000000000000000000, 31000000000000000000)' |
| A revokes B allowance (approve 0) | CONFIRMED | `0x8408db2416a4e8e5af878aadf08e4677c0f6cc269ae978c245f598b6088403d7` | 7 | 24980 | 0.00001255519834956 | Allow(A→B)=0.0; supply=1000000.0 | A=999870.0, B=100.0, C=30.0, Allow(A→B)=0.0, D=0.0 |
| Achievement Reward: Volunteering (10 CRS to D) | CONFIRMED | `0x381b3d18333ed3e7f4565b0b3564645bed096946c16226f7c1f0d6807a5109f7` | 8 | 52210 | 0.00002296657310295 | D=10.0 CRS; A=999860.0 CRS | A=999860.0, B=100.0, C=30.0, Allow(A→B)=0.0, D=10.0 |

## Achievement Cancel Test

- **Category:** Academic Participation (20 CRS) — Previewed and Cancelled in UI.
- **Expected:** No blockchain transaction sent, Account D remains at `10.0 CRS`.
- **Actual (On-Chain Balance Check):** Account D balance = `10.0 CRS` (verified unchanged).
