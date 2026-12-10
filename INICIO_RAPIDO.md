# Inicio Rápido — Sistema SoloMargin (\$0 -> PayPal y Cripto)

Todo el sistema ya está construido y verificado. Como empezaste con **\$0**, aquí tienes los únicos pasos que debes completar una sola vez (~10–15 minutos) para empezar a recibir cobros reales en automático:

---

## 1. Prueba tu sitio y panel en local (1 minuto)
Ejecuta en PowerShell dentro de esta carpeta:
```powershell
.\.venv\Scripts\python dashboard_server.py
```
Luego abre en tu navegador:
- **Panel de control y tesorería:** `http://127.0.0.1:8787/dashboard/`
- **Sitio público (5 calculadoras + tienda):** `http://127.0.0.1:8787/`

---

## 2. Configura cobros gratis en PayPal y Cripto (~8 minutos)

### Opción PayPal (\$0/mes): Payhip o Gumroad
1. Crea una cuenta gratuita en **Payhip** (plan Free Forever) o **Gumroad** y conecta tu **PayPal**.
2. Crea los 3 productos y sube el archivo `.zip` que ya generaron los agentes en la carpeta `products/`:
   - `products/freelance-pricing-os.zip` — Precio sugerido: **\$19**
   - `products/retainer-profit-kit.zip` — Precio sugerido: **\$15**
   - `products/solopreneur-tax-runway.zip` — Precio sugerido: **\$12**
3. Copia los textos listos de `distribution/gumroad_payhip_listings.md`.

### Opción Criptomonedas (\$0/mes): NOWPayments o Cryptomus
1. Crea cuenta gratuita en **NOWPayments** o **Cryptomus** y conecta tu wallet (por ejemplo USDT TRC20/BEP20 o BTC).
2. Genera 3 links de pago (*Payment Links*) con los mismos precios (\$19, \$15, \$12) y redirige tras el pago a la descarga o entrega automática.

### Conecta los links al sitio
1. Abre `config/monetization.json`.
2. Reemplaza `REPLACE_WITH_YOUR_PAYPAL_LINK` y `REPLACE_WITH_YOUR_CRYPTO_LINK` por tus URLs reales en cada uno de los 3 productos.
3. Reconstruye el sitio y pasa QA automático con:
   ```powershell
   .\.venv\Scripts\python orchestrator.py --mode build
   ```

---

## 3. Publica gratis en Internet 24/7 (GitHub Pages — \$0)
1. Crea un repositorio en GitHub (por ejemplo `solomargin`) y sube toda esta carpeta (puedes usar GitHub Desktop o `git push` a la rama `main`).
2. En tu repositorio de GitHub ve a **Settings -> Pages -> Source** y selecciona **GitHub Actions**.
3. El workflow `.github/workflows/deploy-pages.yml` construirá y publicará automáticamente tu carpeta `dist/` cada vez que actualices el repositorio.
4. Actualiza `site_base_url` en `config/settings.json` con tu URL pública real de GitHub Pages y corre `--mode build` de nuevo para regenerar `sitemap.xml` y `robots.txt`.

---

## 4. Atrae tráfico gratis desde el día 1
Los agentes ya redactaron material listo para publicar sin spam en `distribution/`:
- `distribution/organic_articles/*.md` — Publícalos en **Dev.to**, **Hashnode** y **Medium** (ya incluyen `canonical_url` hacia tu web).
- `distribution/social_threads.md` — Hilos listos para compartir en **X (Twitter)** y **LinkedIn** aportando valor real y enlazando a tus calculadoras gratis.

---

## 5. IA gratuita y reinversión automática
- **IA gratis (opcional):** Copia `.env.example` a `.env`, cambia `LLM_PROVIDER=gemini` y pega una `GEMINI_API_KEY` gratuita de Google AI Studio. Así el Agente Investigador ampliará automáticamente tu backlog cada semana.
- **Automatización local en Windows:** Ejecuta `powershell -ExecutionPolicy Bypass -File scripts\register_windows_task.ps1` si quieres correr el ciclo semanal también en tu PC.
- **Escalera de reinversión:** El Agente de Tesorería separa el 70% neto para reinversión y te avisará en el panel al llegar a **\$15** (dominio `.com` propio), **\$50** (APIs/automatización) y **\$200** (evolución a Micro-SaaS), siempre pidiendo tu confirmación final antes de gastar dinero.
