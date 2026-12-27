import { ethers } from "ethers";
import contractConfig from "./contract-config.json";

/* ==========================================================================
   Campus Reward System (CRS) — Frontend Application Logic
   Uses Ethers.js v6 + MetaMask + public ABI/address configuration generated
   automatically by scripts/deploy.js (frontend/contract-config.json).
   ========================================================================== */

const SUPPORTED_CHAINS = {
  31337: {
    name: "Hardhat Localhost",
    chainIdHex: "0x7a69",
    rpcUrls: ["http://127.0.0.1:8545"],
    nativeCurrency: { name: "Hardhat ETH", symbol: "ETH", decimals: 18 },
    explorerBase: null
  },
  11155111: {
    name: "Ethereum Sepolia",
    chainIdHex: "0xaa36a7",
    rpcUrls: ["https://rpc.sepolia.org"],
    nativeCurrency: { name: "Sepolia ETH", symbol: "ETH", decimals: 18 },
    explorerBase: "https://sepolia.etherscan.io"
  }
};

const STORAGE_KEYS = {
  history: "crs_session_history_v1",
  milestones: "crs_session_milestones_v1"
};

// Application state
let provider = null;
let signer = null;
let contract = null;
let currentAddress = null;
let currentChainId = null;
let activeContractAddress = null;
let tokenDecimals = Number(contractConfig.decimals || 18);
let tokenSymbol = contractConfig.tokenSymbol || "CRS";
let isTxPending = false;
let pendingRewardDraft = null;
let listenersBound = false;

let sessionHistory = loadJson(STORAGE_KEYS.history, []);
let milestones = loadJson(STORAGE_KEYS.milestones, {
  wallet: false,
  transfer: false,
  allowance: false,
  award: false
});

/* ---------- DOM Helpers ---------- */

const $ = (id) => document.getElementById(id);

function loadJson(key, fallback) {
  try {
    const raw = sessionStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function saveJson(key, value) {
  try {
    sessionStorage.setItem(key, JSON.stringify(value));
  } catch {
    // Ignore storage quota issues in restricted browsers
  }
}

function shortAddress(addr) {
  if (!addr || addr.length < 10) return addr || "—";
  return `${addr.slice(0, 6)}…${addr.slice(-4)}`;
}

function formatCrs(valueBigInt, decimals = tokenDecimals) {
  const num = Number(ethers.formatUnits(valueBigInt, decimals));
  if (!Number.isFinite(num)) {
    return ethers.formatUnits(valueBigInt, decimals);
  }
  return num.toLocaleString("en-US", { maximumFractionDigits: 4 });
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function explorerTxUrl(hash, chainId = currentChainId) {
  const meta = SUPPORTED_CHAINS[chainId];
  return meta && meta.explorerBase && hash ? `${meta.explorerBase}/tx/${hash}` : null;
}

function explorerAddressUrl(address, chainId = currentChainId) {
  const meta = SUPPORTED_CHAINS[chainId];
  return meta && meta.explorerBase && address ? `${meta.explorerBase}/address/${address}` : null;
}

function showStatus(type, title, message, extraHtml = "") {
  const banner = $("statusBanner");
  banner.className = `alert ${type}`;
  $("statusTitle").textContent = title;
  $("statusMessage").textContent = message;
  $("statusExtra").innerHTML = extraHtml;
}

function clearStatus() {
  $("statusBanner").className = "alert hidden";
}

function setInlineResult(id, ok, html) {
  const el = $(id);
  if (!el) return;
  el.className = `inline-result ${ok ? "ok" : "err"}`;
  el.innerHTML = html;
}

function setButtonsBusy(busy) {
  isTxPending = busy;
  const writeBtnIds = [
    "transferBtn",
    "approveBtn",
    "transferFromBtn",
    "revokeBtn",
    "confirmRewardBtn",
    "previewRewardBtn"
  ];
  writeBtnIds.forEach((id) => {
    const btn = $(id);
    if (btn) btn.disabled = busy;
  });
}

/* ---------- Navigation / Tabs ---------- */

function switchTab(tabName) {
  document.querySelectorAll(".tab-panel").forEach((panel) => {
    panel.classList.toggle("active", panel.id === `tab-${tabName}`);
  });
  document.querySelectorAll(".nav-link").forEach((link) => {
    link.classList.toggle("active", link.dataset.tab === tabName);
  });
  window.scrollTo({ top: 0, behavior: "smooth" });
}

/* ---------- Validation & Error Decoding ---------- */

function validateAddress(raw, label = "wallet address") {
  const trimmed = (raw || "").trim();
  if (!trimmed) {
    throw new Error(`Please enter a ${label}.`);
  }
  if (!ethers.isAddress(trimmed)) {
    throw new Error(`Invalid ${label}. Please enter a valid 0x Ethereum address.`);
  }
  const normalized = ethers.getAddress(trimmed);
  if (normalized === ethers.ZeroAddress) {
    throw new Error(`The zero address (0x000…000) is not a valid ${label}.`);
  }
  return normalized;
}

function validateAmount(raw) {
  const trimmed = (raw || "").trim();
  if (!trimmed) {
    throw new Error("Please enter a CRS token amount.");
  }
  if (!/^\d+(\.\d{1,18})?$/.test(trimmed)) {
    throw new Error("Amount must be a positive number with up to 18 decimal places.");
  }
  const parsed = ethers.parseUnits(trimmed, tokenDecimals);
  if (parsed <= 0n) {
    throw new Error("Token amount must be greater than zero.");
  }
  return { parsed, display: trimmed };
}

function ensureReadyForWrite() {
  if (isTxPending) {
    throw new Error("Another transaction is already pending. Please wait for it to finish.");
  }
  if (!window.ethereum) {
    throw new Error("MetaMask is not detected. Please install the MetaMask extension first.");
  }
  if (!currentAddress || !signer) {
    throw new Error("Wallet disconnected. Please click Connect Wallet first.");
  }
  if (!SUPPORTED_CHAINS[currentChainId]) {
    throw new Error(`Unsupported network (Chain ID ${currentChainId}). Please switch to Sepolia (11155111) or Hardhat Localhost (31337).`);
  }
  if (!contract || !activeContractAddress) {
    throw new Error(`No deployed CRS contract found in contract-config.json for Chain ID ${currentChainId}.`);
  }
}

function decodeError(err) {
  const code = err?.code ?? err?.info?.error?.code;
  const raw = String(err?.shortMessage || err?.reason || err?.message || "Transaction failed.");

  if (code === "ACTION_REJECTED" || code === 4001 || /user rejected|user denied/i.test(raw)) {
    return "MetaMask transaction request was rejected by the user.";
  }
  if (/ERC20InsufficientBalance|insufficient balance|transfer amount exceeds balance/i.test(raw)) {
    return "Insufficient CRS balance in the sending wallet for this transfer.";
  }
  if (/ERC20InsufficientAllowance|insufficient allowance/i.test(raw)) {
    return "Insufficient allowance. Ask the token owner to approve a higher CRS limit first.";
  }
  if (/insufficient funds for gas|insufficient funds/i.test(raw)) {
    return "Insufficient ETH in your connected wallet to pay network gas fees.";
  }
  if (/invalid address|zero address/i.test(raw)) {
    return raw;
  }
  return raw;
}

/* ---------- Network Configuration Helpers ---------- */

function getNetworkDeployment(chainId) {
  return contractConfig.networks?.[String(chainId)] || null;
}

function renderContractMetadata() {
  const preferredChain =
    (currentChainId && getNetworkDeployment(currentChainId) ? currentChainId : null) ||
    contractConfig.defaultChainId ||
    11155111;

  const deployment = getNetworkDeployment(preferredChain);
  $("tokenNameDisplay").textContent = contractConfig.tokenName || "Campus Reward System";
  $("tokenSymbolDisplay").textContent = contractConfig.tokenSymbol || "CRS";

  if (deployment) {
    $("contractBadge").textContent = `CRS (${preferredChain}): ${shortAddress(deployment.address)}`;
    const linkEl = $("contractExplorerLink");
    const addrUrl = explorerAddressUrl(deployment.address, preferredChain);
    linkEl.textContent = shortAddress(deployment.address);
    if (addrUrl) {
      linkEl.href = addrUrl;
      linkEl.title = `View ${deployment.address} on Sepolia Etherscan`;
      linkEl.style.pointerEvents = "auto";
    } else {
      linkEl.removeAttribute("href");
      linkEl.title = `Local Hardhat deployment: ${deployment.address}`;
      linkEl.style.pointerEvents = "none";
    }
    $("activeChainDisplay").textContent = SUPPORTED_CHAINS[preferredChain]?.name || `Chain ${preferredChain}`;
  } else {
    $("contractBadge").textContent = "Contract: Not configured";
    const linkEl = $("contractExplorerLink");
    linkEl.textContent = "Deploy contract to populate config";
    linkEl.removeAttribute("href");
    $("activeChainDisplay").textContent = "No deployment found";
  }
}

async function switchNetwork(targetChainId) {
  const meta = SUPPORTED_CHAINS[targetChainId];
  if (!window.ethereum || !meta) {
    showStatus("error", "MetaMask Required", "Install MetaMask in your browser to switch networks.");
    return;
  }

  try {
    await window.ethereum.request({
      method: "wallet_switchEthereumChain",
      params: [{ chainId: meta.chainIdHex }]
    });
    showStatus("info", "Network Switched", `Now on ${meta.name} (Chain ID ${targetChainId}).`);
    if (currentAddress) {
      await hydrateSession();
    }
  } catch (err) {
    // Error 4902: chain has not been added to MetaMask yet
    if (err?.code === 4902) {
      try {
        await window.ethereum.request({
          method: "wallet_addEthereumChain",
          params: [
            {
              chainId: meta.chainIdHex,
              chainName: meta.name,
              rpcUrls: meta.rpcUrls,
              nativeCurrency: meta.nativeCurrency,
              blockExplorerUrls: meta.explorerBase ? [meta.explorerBase] : undefined
            }
          ]
        });
        if (currentAddress) await hydrateSession();
      } catch (addErr) {
        showStatus("error", "Network Setup Cancelled", decodeError(addErr));
      }
    } else {
      showStatus("error", "Unable to Switch Network", decodeError(err));
    }
  }
}

/* ---------- Wallet Connection & Disconnection ---------- */

async function connectWallet() {
  if (!window.ethereum) {
    showStatus(
      "error",
      "MetaMask Not Found",
      "Please install the MetaMask browser extension, create a dedicated test wallet, and refresh this page."
    );
    return;
  }

  try {
    showStatus("info", "Connecting Wallet", "Please approve the account connection inside MetaMask…");
    const accounts = await window.ethereum.request({ method: "eth_requestAccounts" });
    if (!accounts || accounts.length === 0) {
      showStatus("error", "No Account Selected", "Please select at least one MetaMask account to continue.");
      return;
    }

    currentAddress = ethers.getAddress(accounts[0]);
    bindMetaMaskListeners();
    await hydrateSession();
  } catch (err) {
    showStatus("error", "Connection Failed", decodeError(err));
  }
}

async function hydrateSession() {
  if (!window.ethereum || !currentAddress) return;

  provider = new ethers.BrowserProvider(window.ethereum);
  const net = await provider.getNetwork();
  currentChainId = Number(net.chainId);

  $("connectBtn").classList.add("hidden");
  $("disconnectBtn").classList.remove("hidden");
  $("copyAddressBtn").classList.remove("hidden");
  $("refreshBtn").classList.remove("hidden");
  $("addTokenBtn").classList.remove("hidden");

  $("walletAddressDisplay").textContent = shortAddress(currentAddress);
  $("walletAddressDisplay").title = currentAddress;
  $("walletSubtext").textContent = currentAddress;

  const chainMeta = SUPPORTED_CHAINS[currentChainId];
  const badge = $("networkBadge");

  if (!chainMeta) {
    badge.className = "status-pill status-error";
    $("networkLabel").textContent = `Wrong Chain (${currentChainId})`;
    $("walletBalanceDisplay").textContent = "—";
    $("activeChainDisplay").textContent = `Unsupported (${currentChainId})`;
    contract = null;
    signer = null;
    activeContractAddress = null;
    showStatus(
      "error",
      "Unsupported Network",
      `Connected to Chain ID ${currentChainId}. Switch MetaMask to Ethereum Sepolia (11155111) or Hardhat Localhost (31337).`
    );
    return;
  }

  badge.className = currentChainId === 11155111 ? "status-pill status-success" : "status-pill status-warning";
  $("networkLabel").textContent = `${chainMeta.name} (${currentChainId})`;
  $("activeChainDisplay").textContent = chainMeta.name;

  const deployment = getNetworkDeployment(currentChainId);
  if (!deployment) {
    contract = null;
    signer = null;
    activeContractAddress = null;
    $("walletBalanceDisplay").textContent = "—";
    showStatus(
      "error",
      "Contract Not Deployed on This Network",
      `No CRS contract entry exists for ${chainMeta.name} (${currentChainId}) in frontend/contract-config.json. Deploy with Hardhat or switch networks.`
    );
    renderContractMetadata();
    return;
  }

  // Detect stale contract configuration (e.g., local Hardhat node was restarted)
  const bytecode = await provider.getCode(deployment.address);
  if (!bytecode || bytecode === "0x") {
    contract = null;
    signer = null;
    activeContractAddress = null;
    $("walletBalanceDisplay").textContent = "—";
    showStatus(
      "error",
      "Stale Contract Configuration",
      `No smart contract code found at ${shortAddress(deployment.address)} on ${chainMeta.name}. If you restarted your local Hardhat node, redeploy with: npx hardhat run scripts/deploy.js --network localhost`
    );
    renderContractMetadata();
    return;
  }

  signer = await provider.getSigner();
  activeContractAddress = deployment.address;
  contract = new ethers.Contract(activeContractAddress, contractConfig.abi, signer);

  markMilestone("wallet");
  renderContractMetadata();
  await loadTokenInfo();

  showStatus(
    "success",
    "Wallet Connected",
    `Connected ${shortAddress(currentAddress)} on ${chainMeta.name} (Chain ID ${currentChainId}).`
  );
}

function disconnectWallet() {
  provider = null;
  signer = null;
  contract = null;
  currentAddress = null;
  currentChainId = null;
  activeContractAddress = null;
  pendingRewardDraft = null;

  $("connectBtn").classList.remove("hidden");
  $("disconnectBtn").classList.add("hidden");
  $("copyAddressBtn").classList.add("hidden");
  $("refreshBtn").classList.add("hidden");
  $("addTokenBtn").classList.add("hidden");

  $("networkBadge").className = "status-pill status-neutral";
  $("networkLabel").textContent = "Not Connected";
  $("walletAddressDisplay").textContent = "Disconnected";
  $("walletAddressDisplay").removeAttribute("title");
  $("walletSubtext").textContent = "Connect MetaMask to view balance and sign actions.";
  $("walletBalanceDisplay").textContent = "—";
  $("rewardPreviewBody").classList.add("hidden");
  $("rewardPreviewEmpty").classList.remove("hidden");

  renderContractMetadata();
  showStatus(
    "info",
    "Disconnected",
    "Application session cleared. Note: MetaMask keeps site permission until revoked inside the extension."
  );
}

async function loadTokenInfo() {
  if (!contract || !currentAddress) return;
  try {
    const [name, symbol, decimals, totalSupply, balance] = await Promise.all([
      contract.name(),
      contract.symbol(),
      contract.decimals(),
      contract.totalSupply(),
      contract.balanceOf(currentAddress)
    ]);

    tokenDecimals = Number(decimals);
    tokenSymbol = symbol;

    $("tokenNameDisplay").textContent = name;
    $("tokenSymbolDisplay").textContent = symbol;
    $("tokenSupplyDisplay").textContent = formatCrs(totalSupply, tokenDecimals);
    $("walletBalanceDisplay").textContent = formatCrs(balance, tokenDecimals);
    $("tokenMetaSubtext").textContent = `${name} • Fixed • ${tokenDecimals} decimals`;
  } catch (err) {
    showStatus("error", "Failed to Read Token Data", decodeError(err));
  }
}

function bindMetaMaskListeners() {
  if (listenersBound || !window.ethereum) return;
  listenersBound = true;

  window.ethereum.on("accountsChanged", async (accounts) => {
    if (!currentAddress) return; // Ignore if disconnected inside app
    if (!accounts || accounts.length === 0) {
      disconnectWallet();
      return;
    }
    currentAddress = ethers.getAddress(accounts[0]);
    pendingRewardDraft = null;
    $("rewardPreviewBody").classList.add("hidden");
    $("rewardPreviewEmpty").classList.remove("hidden");
    await hydrateSession();
  });

  window.ethereum.on("chainChanged", async () => {
    if (!currentAddress) return;
    pendingRewardDraft = null;
    $("rewardPreviewBody").classList.add("hidden");
    $("rewardPreviewEmpty").classList.remove("hidden");
    await hydrateSession();
  });
}

/* ---------- History & Milestones ---------- */

function markMilestone(key) {
  if (!milestones[key]) {
    milestones[key] = true;
    saveJson(STORAGE_KEYS.milestones, milestones);
    renderMilestones();
  }
}

function renderMilestones() {
  document.querySelectorAll("#milestoneList .milestone-item").forEach((item) => {
    const key = item.dataset.milestone;
    const done = Boolean(milestones[key]);
    item.classList.toggle("done", done);
    const badge = item.querySelector(".milestone-check");
    if (done) {
      badge.textContent = "✓";
    } else {
      const order = { wallet: "1", transfer: "2", allowance: "3", award: "4" };
      badge.textContent = order[key] || "•";
    }
  });
}

function addHistoryRecord(entry) {
  sessionHistory.unshift({
    id: `${Date.now()}-${Math.random().toString(16).slice(2, 7)}`,
    timestamp: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" }),
    chainId: currentChainId,
    ...entry
  });
  if (sessionHistory.length > 50) sessionHistory.pop();
  saveJson(STORAGE_KEYS.history, sessionHistory);
  renderHistory();
}

function statusPillClass(status) {
  const s = String(status).toLowerCase();
  if (s.includes("confirm")) return "status-success";
  if (s.includes("pend")) return "status-warning";
  if (s.includes("cancel")) return "status-neutral";
  return "status-error";
}

function renderHistory() {
  // Full table
  const tbody = $("historyTableBody");
  if (!sessionHistory.length) {
    tbody.innerHTML = `<tr><td colspan="7" class="table-empty">No transactions recorded in this session yet.</td></tr>`;
  } else {
    tbody.innerHTML = sessionHistory
      .map((item) => {
        const txUrl = explorerTxUrl(item.txHash, item.chainId);
        const hashCell = item.txHash
          ? txUrl
            ? `<a href="${escapeHtml(txUrl)}" target="_blank" rel="noopener noreferrer" class="mono-text">${escapeHtml(shortAddress(item.txHash))} &nearr;</a>`
            : `<span class="mono-text" title="${escapeHtml(item.txHash)}">${escapeHtml(shortAddress(item.txHash))} (local)</span>`
          : `<span class="kpi-meta">—</span>`;

        const catCell = item.category
          ? `<span class="tag-violet">${escapeHtml(item.category)}</span>`
          : "—";

        return `
          <tr>
            <td><strong>${escapeHtml(item.type)}</strong></td>
            <td>${catCell}</td>
            <td class="mono-text" title="${escapeHtml(item.from || "")}">${escapeHtml(shortAddress(item.from))}</td>
            <td class="mono-text" title="${escapeHtml(item.to || "")}">${escapeHtml(shortAddress(item.to))}</td>
            <td><strong>${escapeHtml(item.amount)}</strong> CRS</td>
            <td>${hashCell}</td>
            <td><span class="status-pill ${statusPillClass(item.status)}">${escapeHtml(item.status)}</span></td>
          </tr>
        `;
      })
      .join("");
  }

  // Recent Activity panel on dashboard (latest 4)
  const recentEl = $("recentActivityList");
  if (!sessionHistory.length) {
    recentEl.innerHTML = `
      <div class="empty-state">
        <p>No session activity yet. Connect your wallet and perform a transfer or achievement award to see receipts here.</p>
      </div>
    `;
  } else {
    recentEl.innerHTML = sessionHistory
      .slice(0, 4)
      .map((item) => {
        const label = item.category ? `${item.type} • ${item.category}` : item.type;
        const txUrl = explorerTxUrl(item.txHash, item.chainId);
        const hashLink = txUrl
          ? ` • <a href="${escapeHtml(txUrl)}" target="_blank" rel="noopener noreferrer">Etherscan &nearr;</a>`
          : "";
        return `
          <div class="activity-row">
            <div class="activity-main">
              <strong>${escapeHtml(label)}</strong>
              <small>${escapeHtml(shortAddress(item.from))} &rarr; ${escapeHtml(shortAddress(item.to))} • ${escapeHtml(item.timestamp)}${hashLink}</small>
            </div>
            <div class="activity-side">
              <strong>${escapeHtml(item.amount)} CRS</strong>
              <span class="status-pill ${statusPillClass(item.status)}">${escapeHtml(item.status)}</span>
            </div>
          </div>
        `;
      })
      .join("");
  }
}

/* ---------- Core ERC-20 Actions ---------- */

async function executeWriteTx({ label, category = null, from, to, amountDisplay, txCall, resultBoxId, onConfirmed }) {
  setButtonsBusy(true);
  showStatus("pending", "Awaiting Confirmation", `Confirm the ${label} transaction in MetaMask…`);

  try {
    const tx = await txCall();
    const txUrl = explorerTxUrl(tx.hash);
    const pendingExtra = txUrl
      ? `<a href="${escapeHtml(txUrl)}" target="_blank" rel="noopener noreferrer">Track on Etherscan &nearr;</a>`
      : `<span class="mono-text">Tx: ${escapeHtml(shortAddress(tx.hash))}</span>`;

    showStatus("pending", "Transaction Pending", `${label} submitted to the network. Waiting for block confirmation…`, pendingExtra);
    const receipt = await tx.wait();

    await loadTokenInfo();

    const linkHtml = txUrl
      ? `<a href="${escapeHtml(txUrl)}" target="_blank" rel="noopener noreferrer">Verify on Etherscan &nearr;</a>`
      : `<span>Confirmed on local chain (block #${receipt.blockNumber})</span>`;

    showStatus(
      "success",
      `${label} Confirmed`,
      `${amountDisplay} ${tokenSymbol} processed in block #${receipt.blockNumber}.`,
      `<span class="mono-text">Hash: ${escapeHtml(shortAddress(receipt.hash))}</span> ${linkHtml}`
    );

    if (resultBoxId) {
      setInlineResult(
        resultBoxId,
        true,
        `<strong>Confirmed!</strong> Tx: <span class="mono-text">${escapeHtml(receipt.hash)}</span> • Block #${receipt.blockNumber} ${txUrl ? `• <a href="${escapeHtml(txUrl)}" target="_blank" rel="noopener noreferrer">Etherscan &nearr;</a>` : ""}`
      );
    }

    addHistoryRecord({
      type: label,
      category,
      from,
      to,
      amount: amountDisplay,
      txHash: receipt.hash,
      blockNumber: receipt.blockNumber,
      status: "Confirmed"
    });

    if (typeof onConfirmed === "function") onConfirmed(receipt);
  } catch (err) {
    const friendly = decodeError(err);
    const isRejected = /rejected/i.test(friendly);
    showStatus("error", `${label} Failed`, friendly);
    if (resultBoxId) {
      setInlineResult(resultBoxId, false, escapeHtml(friendly));
    }
    addHistoryRecord({
      type: label,
      category,
      from,
      to,
      amount: amountDisplay,
      txHash: null,
      status: isRejected ? "Rejected" : "Failed"
    });
  } finally {
    setButtonsBusy(false);
  }
}

// Step 21: Direct transfer
async function handleTransfer(e) {
  e.preventDefault();
  try {
    ensureReadyForWrite();
    const to = validateAddress($("transferTo").value, "receiver wallet address");
    const { parsed, display } = validateAmount($("transferAmount").value);
    const bal = await contract.balanceOf(currentAddress);
    if (parsed > bal) {
      throw new Error(`Insufficient CRS balance. Available: ${formatCrs(bal)} CRS.`);
    }

    await executeWriteTx({
      label: "Transfer CRS",
      from: currentAddress,
      to,
      amountDisplay: display,
      txCall: () => contract.transfer(to, parsed),
      resultBoxId: "transferResult",
      onConfirmed: () => {
        markMilestone("transfer");
        $("transferForm").reset();
      }
    });
  } catch (err) {
    const msg = decodeError(err);
    showStatus("error", "Cannot Transfer CRS", msg);
    setInlineResult("transferResult", false, escapeHtml(msg));
  }
}

// Step 22: Balance lookup
async function handleBalanceLookup(e) {
  e.preventDefault();
  try {
    const target = validateAddress($("lookupAddress").value, "wallet address");
    if (!contract) {
      throw new Error("Please connect MetaMask to a supported network with a deployed CRS contract first.");
    }
    const bal = await contract.balanceOf(target);
    $("lookedUpBalance").textContent = formatCrs(bal);
    $("lookedUpAddress").textContent = target;
    $("balanceLookupResult").classList.remove("hidden");
    showStatus("info", "Balance Retrieved", `${shortAddress(target)} holds ${formatCrs(bal)} ${tokenSymbol}.`);
  } catch (err) {
    showStatus("error", "Balance Lookup Failed", decodeError(err));
  }
}

// Step 23: Approve spender
async function handleApprove(e) {
  e.preventDefault();
  try {
    ensureReadyForWrite();
    const spender = validateAddress($("approveSpender").value, "spender address");
    const { parsed, display } = validateAmount($("approveAmount").value);

    await executeWriteTx({
      label: "Approve CRS",
      from: currentAddress,
      to: spender,
      amountDisplay: display,
      txCall: () => contract.approve(spender, parsed),
      resultBoxId: "approveResult",
      onConfirmed: () => {
        markMilestone("allowance");
        $("approveForm").reset();
      }
    });
  } catch (err) {
    const msg = decodeError(err);
    showStatus("error", "Approval Error", msg);
    setInlineResult("approveResult", false, escapeHtml(msg));
  }
}

// Step 24: Allowance lookup
async function handleAllowanceLookup(e) {
  e.preventDefault();
  try {
    const owner = validateAddress($("allowanceOwner").value, "owner address");
    const spender = validateAddress($("allowanceSpender").value, "spender address");
    if (!contract) {
      throw new Error("Please connect MetaMask to a supported network with a deployed CRS contract first.");
    }
    const remaining = await contract.allowance(owner, spender);
    $("lookedUpAllowance").textContent = formatCrs(remaining);
    $("allowanceMeta").textContent = `Owner ${shortAddress(owner)} → Spender ${shortAddress(spender)}`;
    $("allowanceLookupResult").classList.remove("hidden");
    showStatus("info", "Allowance Retrieved", `Remaining allowance is ${formatCrs(remaining)} ${tokenSymbol}.`);
  } catch (err) {
    showStatus("error", "Allowance Lookup Failed", decodeError(err));
  }
}

// Step 25: Delegated transfer (transferFrom)
async function handleTransferFrom(e) {
  e.preventDefault();
  try {
    ensureReadyForWrite();
    const owner = validateAddress($("tfOwner").value, "owner address");
    const recipient = validateAddress($("tfRecipient").value, "recipient address");
    const { parsed, display } = validateAmount($("tfAmount").value);

    const [ownerBal, remainingAllowance] = await Promise.all([
      contract.balanceOf(owner),
      contract.allowance(owner, currentAddress)
    ]);

    if (parsed > remainingAllowance) {
      throw new Error(`Insufficient allowance. Remaining limit for your wallet: ${formatCrs(remainingAllowance)} CRS.`);
    }
    if (parsed > ownerBal) {
      throw new Error(`Owner wallet has insufficient CRS balance (${formatCrs(ownerBal)} CRS).`);
    }

    await executeWriteTx({
      label: "Delegated Transfer",
      from: owner,
      to: recipient,
      amountDisplay: display,
      txCall: () => contract.transferFrom(owner, recipient, parsed),
      resultBoxId: "transferFromResult",
      onConfirmed: () => {
        markMilestone("allowance");
        $("transferFromForm").reset();
      }
    });
  } catch (err) {
    const msg = decodeError(err);
    showStatus("error", "Delegated Transfer Failed", msg);
    setInlineResult("transferFromResult", false, escapeHtml(msg));
  }
}

// Step 26: Revoke allowance
async function handleRevoke(e) {
  e.preventDefault();
  try {
    ensureReadyForWrite();
    const spender = validateAddress($("revokeSpender").value, "spender address");

    await executeWriteTx({
      label: "Revoke Allowance",
      from: currentAddress,
      to: spender,
      amountDisplay: "0",
      txCall: () => contract.approve(spender, 0n),
      resultBoxId: "revokeResult",
      onConfirmed: () => {
        markMilestone("allowance");
        $("revokeForm").reset();
      }
    });
  } catch (err) {
    const msg = decodeError(err);
    showStatus("error", "Revoke Failed", msg);
    setInlineResult("revokeResult", false, escapeHtml(msg));
  }
}

/* ---------- Step 27–28: Achievement Rewards Workflow ---------- */

function selectCategoryRadio(categoryName, defaultAmount) {
  document.querySelectorAll('input[name="rewardCategory"]').forEach((input) => {
    const match = input.value === categoryName;
    input.checked = match;
    input.closest(".cat-option").classList.toggle("selected", match);
  });
  if (defaultAmount) {
    $("rewardAmount").value = String(defaultAmount);
  }
}

function handlePreviewReward(e) {
  e.preventDefault();
  try {
    const recipient = validateAddress($("rewardStudentAddress").value, "student wallet address");
    const { parsed, display } = validateAmount($("rewardAmount").value);
    const checked = document.querySelector('input[name="rewardCategory"]:checked');
    const category = checked ? checked.value : "Volunteering";
    const note = ($("rewardNote").value || "").trim();

    pendingRewardDraft = {
      category,
      recipient,
      parsedAmount: parsed,
      displayAmount: display,
      note
    };

    $("prevCategory").textContent = category;
    $("prevSender").textContent = currentAddress ? shortAddress(currentAddress) : "Connect wallet to sign";
    $("prevRecipient").textContent = recipient;
    $("prevAmount").textContent = display;
    if (note) {
      $("prevNote").textContent = note;
      $("prevNoteRow").classList.remove("hidden");
    } else {
      $("prevNoteRow").classList.add("hidden");
    }

    $("rewardPreviewEmpty").classList.add("hidden");
    $("rewardPreviewBody").classList.remove("hidden");
    showStatus("info", "Award Ready for Review", `Previewing ${display} CRS for ${category}. Click Confirm Reward or Cancel.`);
  } catch (err) {
    showStatus("error", "Invalid Reward Details", decodeError(err));
  }
}

async function handleConfirmReward() {
  if (!pendingRewardDraft) {
    showStatus("error", "No Award Draft", "Please preview an achievement reward before confirming.");
    return;
  }

  try {
    ensureReadyForWrite();
    const draft = pendingRewardDraft;
    const bal = await contract.balanceOf(currentAddress);
    if (draft.parsedAmount > bal) {
      throw new Error(`Insufficient CRS balance. Available: ${formatCrs(bal)} CRS.`);
    }

    await executeWriteTx({
      label: "Achievement Reward",
      category: draft.category,
      from: currentAddress,
      to: draft.recipient,
      amountDisplay: draft.displayAmount,
      txCall: () => contract.transfer(draft.recipient, draft.parsedAmount),
      onConfirmed: (receipt) => {
        markMilestone("award");
        // Show category-tagged session receipt
        $("receiptCategory").textContent = draft.category;
        $("receiptRecipient").textContent = draft.recipient;
        $("receiptAmount").textContent = draft.displayAmount;
        $("receiptHash").textContent = receipt.hash;
        $("receiptBlock").textContent = `#${receipt.blockNumber}`;

        const txUrl = explorerTxUrl(receipt.hash);
        const linkEl = $("receiptExplorerLink");
        if (txUrl) {
          linkEl.href = txUrl;
          linkEl.classList.remove("hidden");
        } else {
          linkEl.classList.add("hidden");
        }

        $("rewardReceiptCard").classList.remove("hidden");
        pendingRewardDraft = null;
        $("rewardPreviewBody").classList.add("hidden");
        $("rewardPreviewEmpty").classList.remove("hidden");
        $("rewardNote").value = "";
      }
    });
  } catch (err) {
    showStatus("error", "Cannot Issue Reward", decodeError(err));
  }
}

function handleCancelReward() {
  if (pendingRewardDraft) {
    addHistoryRecord({
      type: "Achievement Reward",
      category: pendingRewardDraft.category,
      from: currentAddress || "—",
      to: pendingRewardDraft.recipient,
      amount: pendingRewardDraft.displayAmount,
      txHash: null,
      status: "Cancelled"
    });
  }
  pendingRewardDraft = null;
  $("rewardPreviewBody").classList.add("hidden");
  $("rewardPreviewEmpty").classList.remove("hidden");
  showStatus("info", "Reward Cancelled", "No blockchain transaction was sent and no token balances were changed.");
}

/* ---------- Bonus: Sync Recent On-Chain Transfer Events ---------- */

async function syncOnChainEvents() {
  if (!contract || !provider) {
    showStatus("error", "Wallet Required", "Connect your wallet on a supported network to query Transfer events.");
    return;
  }

  try {
    showStatus("info", "Syncing Events", "Fetching recent Transfer events from the connected network…");
    const latest = await provider.getBlockNumber();
    const fromBlock = Math.max(0, latest - 2000);
    const events = await contract.queryFilter(contract.filters.Transfer(), fromBlock, latest);

    let added = 0;
    const seen = new Set(sessionHistory.map((h) => h.txHash).filter(Boolean));
    for (const ev of events.slice(-20).reverse()) {
      if (seen.has(ev.transactionHash)) continue;
      const from = ev.args[0];
      const to = ev.args[1];
      const amount = formatCrs(ev.args[2]);
      sessionHistory.push({
        id: `ev-${ev.transactionHash}-${ev.index}`,
        timestamp: `Block #${ev.blockNumber}`,
        chainId: currentChainId,
        type: from === ethers.ZeroAddress ? "Initial Mint" : "On-Chain Transfer",
        category: null,
        from,
        to,
        amount,
        txHash: ev.transactionHash,
        blockNumber: ev.blockNumber,
        status: "Confirmed"
      });
      added++;
    }

    saveJson(STORAGE_KEYS.history, sessionHistory);
    renderHistory();
    showStatus("success", "Sync Complete", `Found ${events.length} recent Transfer event(s); added ${added} new record(s).`);
  } catch (err) {
    showStatus("error", "Event Sync Failed", decodeError(err));
  }
}

/* ---------- Bonus: Add Token to MetaMask ---------- */

async function addTokenToMetaMask() {
  if (!window.ethereum || !activeContractAddress) return;
  try {
    await window.ethereum.request({
      method: "wallet_watchAsset",
      params: {
        type: "ERC20",
        options: {
          address: activeContractAddress,
          symbol: tokenSymbol,
          decimals: tokenDecimals
        }
      }
    });
  } catch (err) {
    showStatus("error", "MetaMask Asset Prompt", decodeError(err));
  }
}

/* ---------- Event Wiring ---------- */

function init() {
  renderContractMetadata();
  renderMilestones();
  renderHistory();

  // Navigation buttons
  document.querySelectorAll("[data-tab]").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });
  document.querySelectorAll("[data-jump]").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.jump));
  });
  document.querySelector(".brand").addEventListener("click", (e) => {
    e.preventDefault();
    switchTab("dashboard");
  });

  // Achievement tiles jump into Issue Reward with pre-filled category & amount
  document.querySelectorAll(".achievement-tile").forEach((tile) => {
    tile.addEventListener("click", () => {
      selectCategoryRadio(tile.dataset.selectCategory, tile.dataset.defaultAmount);
      switchTab("rewards");
    });
  });

  // Radio styling inside Issue Reward
  document.querySelectorAll('input[name="rewardCategory"]').forEach((input) => {
    input.addEventListener("change", () => {
      document.querySelectorAll(".cat-option").forEach((lbl) => {
        lbl.classList.toggle("selected", lbl.contains(input));
      });
      if (input.dataset.default) {
        $("rewardAmount").value = input.dataset.default;
      }
    });
  });

  // Wallet controls
  $("connectBtn").addEventListener("click", connectWallet);
  $("disconnectBtn").addEventListener("click", disconnectWallet);
  $("refreshBtn").addEventListener("click", () => loadTokenInfo());
  $("addTokenBtn").addEventListener("click", addTokenToMetaMask);
  $("switchSepoliaBtn").addEventListener("click", () => switchNetwork(11155111));
  $("switchLocalBtn").addEventListener("click", () => switchNetwork(31337));
  $("dismissAlertBtn").addEventListener("click", clearStatus);

  $("copyAddressBtn").addEventListener("click", async () => {
    if (!currentAddress) return;
    try {
      await navigator.clipboard.writeText(currentAddress);
      showStatus("info", "Copied", "Wallet address copied to clipboard.");
    } catch {
      showStatus("error", "Copy Failed", "Could not access clipboard. Select and copy the address manually.");
    }
  });

  // Forms
  $("rewardForm").addEventListener("submit", handlePreviewReward);
  $("confirmRewardBtn").addEventListener("click", handleConfirmReward);
  $("cancelRewardBtn").addEventListener("click", handleCancelReward);
  $("transferForm").addEventListener("submit", handleTransfer);
  $("balanceForm").addEventListener("submit", handleBalanceLookup);
  $("approveForm").addEventListener("submit", handleApprove);
  $("allowanceForm").addEventListener("submit", handleAllowanceLookup);
  $("transferFromForm").addEventListener("submit", handleTransferFrom);
  $("revokeForm").addEventListener("submit", handleRevoke);

  // History utilities
  $("syncEventsBtn").addEventListener("click", syncOnChainEvents);
  $("clearHistoryBtn").addEventListener("click", () => {
    sessionHistory = [];
    saveJson(STORAGE_KEYS.history, sessionHistory);
    renderHistory();
    showStatus("info", "Session History Cleared", "Removed all session-only records from this browser tab.");
  });
}

init();
