const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("CampusRewardToken (CRS)", function () {
  const EXPECTED_NAME = "Campus Reward System";
  const EXPECTED_SYMBOL = "CRS";
  const EXPECTED_DECIMALS = 18;
  const INITIAL_SUPPLY = ethers.parseUnits("1000000", EXPECTED_DECIMALS);

  async function deployFixture() {
    const [accountA, accountB, accountC] = await ethers.getSigners();
    const Token = await ethers.getContractFactory("CampusRewardToken");
    const token = await Token.deploy();
    await token.waitForDeployment();
    return { token, accountA, accountB, accountC };
  }

  // 1. Token name
  it("1. should have the name 'Campus Reward System'", async function () {
    const { token } = await deployFixture();
    expect(await token.name()).to.equal(EXPECTED_NAME);
  });

  // 2. Token symbol
  it("2. should have the symbol 'CRS'", async function () {
    const { token } = await deployFixture();
    expect(await token.symbol()).to.equal(EXPECTED_SYMBOL);
  });

  // 3. Decimals
  it("3. should use 18 decimals", async function () {
    const { token } = await deployFixture();
    expect(Number(await token.decimals())).to.equal(EXPECTED_DECIMALS);
  });

  // 4. Total supply
  it("4. should have a fixed total supply of 1,000,000 CRS", async function () {
    const { token } = await deployFixture();
    expect(await token.totalSupply()).to.equal(INITIAL_SUPPLY);
  });

  // 5. Initial supply assignment
  it("5. should assign the entire initial supply to the deployer", async function () {
    const { token, accountA } = await deployFixture();
    expect(await token.balanceOf(accountA.address)).to.equal(INITIAL_SUPPLY);
  });

  // 6. Standard transfer
  it("6. should transfer CRS tokens between wallets", async function () {
    const { token, accountA, accountB } = await deployFixture();
    const amount = ethers.parseUnits("100", EXPECTED_DECIMALS);

    await token.connect(accountA).transfer(accountB.address, amount);

    expect(await token.balanceOf(accountA.address)).to.equal(INITIAL_SUPPLY - amount);
    expect(await token.balanceOf(accountB.address)).to.equal(amount);
    expect(await token.totalSupply()).to.equal(INITIAL_SUPPLY);
  });

  // 7. Transfer exceeding balance rejected
  it("7. should reject transfers exceeding available balance", async function () {
    const { token, accountB, accountC } = await deployFixture();
    const tooMuch = ethers.parseUnits("10", EXPECTED_DECIMALS);

    let failed = false;
    try {
      await token.connect(accountB).transfer(accountC.address, tooMuch);
    } catch (err) {
      failed = true;
    }

    expect(failed).to.equal(true);
    expect(await token.balanceOf(accountB.address)).to.equal(0n);
    expect(await token.balanceOf(accountC.address)).to.equal(0n);
  });

  // 8. Token approval
  it("8. should approve a spender allowance without changing balances", async function () {
    const { token, accountA, accountB } = await deployFixture();
    const allowanceAmount = ethers.parseUnits("50", EXPECTED_DECIMALS);

    await token.connect(accountA).approve(accountB.address, allowanceAmount);

    expect(await token.allowance(accountA.address, accountB.address)).to.equal(allowanceAmount);
    expect(await token.balanceOf(accountA.address)).to.equal(INITIAL_SUPPLY);
    expect(await token.balanceOf(accountB.address)).to.equal(0n);
  });

  // 9. Delegated transfer (transferFrom)
  it("9. should allow an approved delegate to call transferFrom and reduce allowance", async function () {
    const { token, accountA, accountB, accountC } = await deployFixture();
    const approveAmount = ethers.parseUnits("50", EXPECTED_DECIMALS);
    const delegatedAmount = ethers.parseUnits("30", EXPECTED_DECIMALS);

    await token.connect(accountA).approve(accountB.address, approveAmount);
    await token.connect(accountB).transferFrom(accountA.address, accountC.address, delegatedAmount);

    expect(await token.balanceOf(accountA.address)).to.equal(INITIAL_SUPPLY - delegatedAmount);
    expect(await token.balanceOf(accountB.address)).to.equal(0n);
    expect(await token.balanceOf(accountC.address)).to.equal(delegatedAmount);
    expect(await token.allowance(accountA.address, accountB.address)).to.equal(
      approveAmount - delegatedAmount
    );
  });

  // 10. Transfer exceeding approved allowance rejected
  it("10. should reject delegated transfers exceeding remaining allowance", async function () {
    const { token, accountA, accountB, accountC } = await deployFixture();
    const approveAmount = ethers.parseUnits("50", EXPECTED_DECIMALS);
    const firstSpend = ethers.parseUnits("30", EXPECTED_DECIMALS);
    const overSpend = ethers.parseUnits("21", EXPECTED_DECIMALS);

    await token.connect(accountA).approve(accountB.address, approveAmount);
    await token.connect(accountB).transferFrom(accountA.address, accountC.address, firstSpend);

    let failed = false;
    try {
      await token.connect(accountB).transferFrom(accountA.address, accountC.address, overSpend);
    } catch (err) {
      failed = true;
    }

    expect(failed).to.equal(true);
    expect(await token.allowance(accountA.address, accountB.address)).to.equal(
      approveAmount - firstSpend
    );
    expect(await token.balanceOf(accountC.address)).to.equal(firstSpend);
  });

  // 11. Allowance revocation
  it("11. should allow the owner to revoke a spender allowance back to zero", async function () {
    const { token, accountA, accountB } = await deployFixture();
    const approveAmount = ethers.parseUnits("50", EXPECTED_DECIMALS);

    await token.connect(accountA).approve(accountB.address, approveAmount);
    expect(await token.allowance(accountA.address, accountB.address)).to.equal(approveAmount);

    await token.connect(accountA).approve(accountB.address, 0n);
    expect(await token.allowance(accountA.address, accountB.address)).to.equal(0n);
  });

  // 12. Invalid zero-address receiver rejected (per project brief section 8)
  it("12. should reject transfers to the zero address", async function () {
    const { token, accountA } = await deployFixture();
    const amount = ethers.parseUnits("10", EXPECTED_DECIMALS);

    let failed = false;
    try {
      await token.connect(accountA).transfer(ethers.ZeroAddress, amount);
    } catch (err) {
      failed = true;
    }

    expect(failed).to.equal(true);
    expect(await token.balanceOf(accountA.address)).to.equal(INITIAL_SUPPLY);
  });

  // 13. Full mandatory three-wallet acceptance scenario from the brief
  it("13. should satisfy the complete A/B/C mandatory three-wallet scenario", async function () {
    const { token, accountA, accountB, accountC } = await deployFixture();
    const fmt = (v) => ethers.formatUnits(v, EXPECTED_DECIMALS);
    const parse = (v) => ethers.parseUnits(String(v), EXPECTED_DECIMALS);

    // Initial deploy
    expect(fmt(await token.balanceOf(accountA.address))).to.equal("1000000.0");
    expect(fmt(await token.balanceOf(accountB.address))).to.equal("0.0");
    expect(fmt(await token.balanceOf(accountC.address))).to.equal("0.0");

    // A sends 100 to B
    await token.connect(accountA).transfer(accountB.address, parse(100));
    expect(fmt(await token.balanceOf(accountA.address))).to.equal("999900.0");
    expect(fmt(await token.balanceOf(accountB.address))).to.equal("100.0");

    // A approves B for 50
    await token.connect(accountA).approve(accountB.address, parse(50));
    expect(fmt(await token.allowance(accountA.address, accountB.address))).to.equal("50.0");

    // B sends 30 from A to C
    await token.connect(accountB).transferFrom(accountA.address, accountC.address, parse(30));
    expect(fmt(await token.balanceOf(accountA.address))).to.equal("999870.0");
    expect(fmt(await token.balanceOf(accountB.address))).to.equal("100.0");
    expect(fmt(await token.balanceOf(accountC.address))).to.equal("30.0");
    expect(fmt(await token.allowance(accountA.address, accountB.address))).to.equal("20.0");

    // B attempts 21 more -> rejected
    let bFailed = false;
    try {
      await token.connect(accountB).transferFrom(accountA.address, accountC.address, parse(21));
    } catch {
      bFailed = true;
    }
    expect(bFailed).to.equal(true);

    // C attempts to send 31 -> rejected (C only owns 30)
    let cFailed = false;
    try {
      await token.connect(accountC).transfer(accountB.address, parse(31));
    } catch {
      cFailed = true;
    }
    expect(cFailed).to.equal(true);

    // State unchanged after rejections
    expect(fmt(await token.balanceOf(accountA.address))).to.equal("999870.0");
    expect(fmt(await token.balanceOf(accountB.address))).to.equal("100.0");
    expect(fmt(await token.balanceOf(accountC.address))).to.equal("30.0");
    expect(fmt(await token.allowance(accountA.address, accountB.address))).to.equal("20.0");

    // A revokes B's remaining allowance
    await token.connect(accountA).approve(accountB.address, 0n);
    expect(fmt(await token.allowance(accountA.address, accountB.address))).to.equal("0.0");

    // Sum of balances stays 1,000,000
    const sum =
      (await token.balanceOf(accountA.address)) +
      (await token.balanceOf(accountB.address)) +
      (await token.balanceOf(accountC.address));
    expect(sum).to.equal(INITIAL_SUPPLY);
  });
});
