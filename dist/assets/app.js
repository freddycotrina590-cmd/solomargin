window.SOLOMARGIN_CATALOG = {
  "freelance-pricing-os": {
    "name": "Freelance Pricing OS",
    "price_usd": 19.0,
    "paypal_checkout_url": "https://payhip.com/b/KJnE1",
    "crypto_checkout_url": "REPLACE_WITH_YOUR_CRYPTO_LINK",
    "configured": true
  },
  "retainer-profit-kit": {
    "name": "Retainer Profit Kit",
    "price_usd": 15.0,
    "paypal_checkout_url": "https://payhip.com/b/RFXfk",
    "crypto_checkout_url": "REPLACE_WITH_YOUR_CRYPTO_LINK",
    "configured": true
  },
  "solopreneur-tax-runway": {
    "name": "Solopreneur Tax & Runway Tracker",
    "price_usd": 12.0,
    "paypal_checkout_url": "https://payhip.com/b/mpGRx",
    "crypto_checkout_url": "REPLACE_WITH_YOUR_CRYPTO_LINK",
    "configured": true
  }
};

function isValidExternalUrl(url) {
  if (!url) return false;
  if (url.includes("REPLACE_WITH_YOUR_")) return false;
  return url.startsWith("https://") || url.startsWith("http://");
}

function openCheckout(slug, channel) {
  const product = (window.SOLOMARGIN_CATALOG || {})[slug];
  if (!product) return;
  const targetUrl = channel === "crypto" ? product.crypto_checkout_url : product.paypal_checkout_url;
  if (isValidExternalUrl(targetUrl)) {
    window.open(targetUrl, "_blank", "noopener,noreferrer");
    return;
  }
  const modal = document.getElementById("checkout-modal");
  if (!modal) return;
  document.getElementById("modal-product-title").textContent = product.name + " ($" + product.price_usd + ")";
  document.getElementById("modal-channel-label").textContent =
    channel === "crypto" ? "Cryptocurrency (USDT / BTC / ETH)" : "PayPal / Card (via Payhip)";
  modal.classList.add("open");
}

function closeCheckoutModal() {
  const modal = document.getElementById("checkout-modal");
  if (modal) modal.classList.remove("open");
}

function copyTextById(elementId, btnEl) {
  const el = document.getElementById(elementId);
  if (!el) return;
  const text = el.innerText || el.textContent || "";
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(() => {
      if (btnEl) {
        const prev = btnEl.textContent;
        btnEl.textContent = "Copied!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }
    });
  }
}

function fmtUSD(num) {
  if (!isFinite(num)) return "$0.00";
  return "$" + num.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

function copyCurrentUrl(btnEl) {
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(window.location.href).then(() => {
      if (btnEl) {
        const prev = btnEl.textContent;
        btnEl.textContent = "Link Copied!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }
    });
  }
}
