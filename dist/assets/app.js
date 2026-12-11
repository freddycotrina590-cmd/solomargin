window.MARGENCHEF_CATALOG = {
  "sistema-costeo-recetas-pro": {
    "name": "Sistema de Costeo de Recetas PRO",
    "price_usd": 15.0,
    "paypal_checkout_url": "https://payhip.com/b/KJnE1",
    "crypto_checkout_url": "REPLACE_WITH_YOUR_CRYPTO_LINK",
    "configured": true
  },
  "kit-rentabilidad-reposteria": {
    "name": "Kit de Rentabilidad para Repostería",
    "price_usd": 12.0,
    "paypal_checkout_url": "https://payhip.com/b/RFXfk",
    "crypto_checkout_url": "REPLACE_WITH_YOUR_CRYPTO_LINK",
    "configured": true
  },
  "control-financiero-restaurante": {
    "name": "Control Financiero Gastronómico PRO",
    "price_usd": 17.0,
    "paypal_checkout_url": "https://payhip.com/b/mpGRx",
    "crypto_checkout_url": "REPLACE_WITH_YOUR_CRYPTO_LINK",
    "configured": true
  }
};

function getCurrencySymbol() {
  try {
    return localStorage.getItem("margenchef_currency") || "$";
  } catch (e) {
    return "$";
  }
}

function setCurrencySymbol(sym) {
  try {
    localStorage.setItem("margenchef_currency", sym);
  } catch (e) {}
  document.querySelectorAll(".currency-sym").forEach(el => (el.textContent = sym));
  if (typeof window.recalcActiveTool === "function") {
    window.recalcActiveTool();
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const sym = getCurrencySymbol();
  const sel = document.getElementById("global-currency");
  if (sel) sel.value = sym;
  document.querySelectorAll(".currency-sym").forEach(el => (el.textContent = sym));
});

function isValidExternalUrl(url) {
  if (!url) return false;
  if (url.includes("REPLACE_WITH_YOUR_")) return false;
  return url.startsWith("https://") || url.startsWith("http://");
}

function openCheckout(slug, channel) {
  const product = (window.MARGENCHEF_CATALOG || {})[slug];
  if (!product) return;
  const targetUrl = channel === "crypto" ? product.crypto_checkout_url : product.paypal_checkout_url;
  if (isValidExternalUrl(targetUrl)) {
    window.open(targetUrl, "_blank", "noopener,noreferrer");
    return;
  }
  const modal = document.getElementById("checkout-modal");
  if (!modal) return;
  document.getElementById("modal-product-title").textContent = product.name + " ($" + product.price_usd + " USD)";
  document.getElementById("modal-channel-label").textContent =
    channel === "crypto" ? "Criptomonedas (USDT / BTC / ETH)" : "PayPal o Tarjeta (vía Payhip)";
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
        btnEl.textContent = "¡Copiado!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }
    });
  }
}

function copyCurrentUrl(btnEl) {
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(window.location.href).then(() => {
      if (btnEl) {
        const prev = btnEl.textContent;
        btnEl.textContent = "¡Enlace copiado!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }
    });
  }
}

function fmtMoney(num) {
  const sym = getCurrencySymbol();
  if (!isFinite(num)) return sym + "0.00";
  return sym + num.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
