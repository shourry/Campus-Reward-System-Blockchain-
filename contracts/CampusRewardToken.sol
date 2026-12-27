// SPDX-License-Identifier: MIT
pragma solidity 0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";

/**
 * @title CampusRewardToken
 * @notice Fixed-supply ERC-20 token used by the Campus Reward System (CRS)
 *         educational prototype. The entire 1,000,000 CRS supply is minted
 *         once to the deploying coordinator wallet at deployment time.
 */
contract CampusRewardToken is ERC20 {
    constructor() ERC20("Campus Reward System", "CRS") {
        _mint(msg.sender, 1_000_000 * 10 ** decimals());
    }
}
