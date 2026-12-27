const fs = require("fs");
const path = require("path");
const { ethers, network, artifacts } = require("hardhat");

async function main() {
  console.log("Deploying CRS token...");
  console.log("Target Network:", network.name);

  const [deployer] = await ethers.getSigners();
  const netInfo = await ethers.provider.getNetwork();
  const chainId = Number(netInfo.chainId);

  const Token = await ethers.getContractFactory("CampusRewardToken");
  const deployTx = await Token.getDeployTransaction();
  const estimatedGas = await ethers.provider.estimateGas({
    ...deployTx,
    from: deployer.address
  });

  const token = await Token.deploy();
  await token.waitForDeployment();

  const address = await token.getAddress();
  const deploymentTx = token.deploymentTransaction();
  const receipt = await deploymentTx.wait();

  const tokenName = await token.name();
  const tokenSymbol = await token.symbol();
  const decimals = Number(await token.decimals());
  const supply = await token.totalSupply();
  const formattedSupply = ethers.formatUnits(supply, decimals);

  const gasUsed = receipt.gasUsed;
  const gasPrice = receipt.gasPrice ?? deploymentTx.gasPrice ?? 0n;
  const actualFee = gasUsed * gasPrice;

  console.log("--------------------------------------------------");
  console.log("Contract Address:   ", address);
  console.log("Deployer Address:   ", deployer.address);
  console.log("Network Name:       ", network.name);
  console.log("Chain ID:           ", chainId);
  console.log("Deployment Tx Hash: ", receipt.hash);
  console.log("Block Number:       ", receipt.blockNumber);
  console.log("Estimated Gas:      ", estimatedGas.toString());
  console.log("Actual Gas Used:    ", gasUsed.toString());
  console.log("Effective Gas Price:", ethers.formatUnits(gasPrice, "gwei"), "gwei");
  console.log("Actual Fee Paid:    ", ethers.formatEther(actualFee), "ETH");
  console.log("Token Name:         ", tokenName);
  console.log("Token Symbol:       ", tokenSymbol);
  console.log("Decimals:           ", decimals);
  console.log("Total Supply:       ", formattedSupply, tokenSymbol);
  console.log("--------------------------------------------------");

  // Save public (non-secret) ABI and address configuration for the frontend
  const artifact = await artifacts.readArtifact("CampusRewardToken");
  const configPath = path.join(__dirname, "..", "frontend", "contract-config.json");

  let existing = {
    contractName: "CampusRewardToken",
    tokenName,
    tokenSymbol,
    decimals,
    defaultChainId: chainId,
    networks: {},
    abi: artifact.abi
  };

  if (fs.existsSync(configPath)) {
    try {
      const parsed = JSON.parse(fs.readFileSync(configPath, "utf8"));
      existing = {
        ...existing,
        ...parsed,
        tokenName,
        tokenSymbol,
        decimals,
        abi: artifact.abi,
        networks: parsed.networks || {}
      };
    } catch {
      // Overwrite corrupted file cleanly
    }
  }

  existing.networks[String(chainId)] = {
    address,
    chainId,
    networkName: chainId === 11155111 ? "Ethereum Sepolia" : "Hardhat Localhost",
    deployer: deployer.address,
    deploymentTxHash: receipt.hash,
    blockNumber: receipt.blockNumber,
    estimatedGas: estimatedGas.toString(),
    gasUsed: gasUsed.toString(),
    gasPriceGwei: ethers.formatUnits(gasPrice, "gwei"),
    actualFeeEth: ethers.formatEther(actualFee),
    totalSupply: formattedSupply,
    deployedAt: new Date().toISOString()
  };

  // Prefer Sepolia as default when deployed there, otherwise keep latest chain
  if (chainId === 11155111 || !existing.networks["11155111"]) {
    existing.defaultChainId = chainId;
  }

  fs.mkdirSync(path.dirname(configPath), { recursive: true });
  fs.writeFileSync(configPath, JSON.stringify(existing, null, 2));
  console.log("Updated frontend public config:", configPath);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
