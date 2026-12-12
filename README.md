# NSG Precious Metals Exchange: clickable concept prototype

A single-page, responsive concept prototype for NSG (New Orleans Silver & Gold) at the Old Federal Reserve, 147 Carondelet Street. It demonstrates the full customer journey:

browse → product → secure checkout → custody choice → appointment → confirmation

This is a sales demonstration, not a production trading platform.

Live demo (GitHub Pages): https://alanaoldham-eng.github.io/NSG/

## Screens
Everything lives in `index.html` and routes on the URL hash:

| Hash | Screen |
|---|---|
| `#home` | Homepage with Buy / Sell / Trade / Store, illustrative live spot prices, featured products, journey and heritage story |
| `#exchange` | Marketplace: gold, silver, coins, bars, numismatics, with filters and sorting |
| `#product-<id>` | Product detail with specs, quantity and custody choice |
| `#checkout` | Cart, customer details, payment method, custody, 10-minute price lock |
| `#appointment` | Calendar, time slots, purpose of visit, contact details |
| `#confirmation` | Reference number, appointment, transaction and arrival steps |
| `#sell`, `#trade` | Indicative buyback offer and trade-in credit against the cart |
| `#store` | Private safe deposit boxes (available now) and the insured depository (planned 2027) |

## Run locally
Open `index.html` in any browser. It is fully self-contained (images are inlined) and only fetches Google Fonts when online.

## Editing
- Edit `src/template.html` (images are placeholders `__SIGN__`, `__METALS__`, `__STATUE__`).
- Images live in `src/img/`.
- Run `python build.py` to regenerate `index.html`.

## Publish with GitHub Pages
Settings → Pages → Deploy from a branch → `main`, folder `/ (root)`.

## Demo behaviour and limitations
- Spot prices, premiums, stock, fees and appointment availability are illustrative and simulated in the browser. There is no live price feed.
- No payment, personal data or appointment is sent anywhere. The sample customer is fictional.
- Safe deposit boxes are shown as available now; the fully insured depository is shown only as planned for 2027, matching NSG's public material.
- Arrival steps on the confirmation screen are a proposed process for NSG to confirm.

## Visual assets
- `src/img/sign.jpg` (hero) and `src/img/statue.jpg` (lobby statue) are photographs taken on site by Alana Oldham.
- `src/img/metals.jpg` (bars and coins strip) is a generated concept image; replace with approved product photography before production.
- The logo is recreated in type from NSG's business card (gold N, silver S, gold G in an open frame).

## Image credits
- Coin photos (American Gold Eagle, American Silver Eagle, 1921 Morgan dollar, Saint-Gaudens double eagle): public domain, via Wikimedia Commons (U.S. Mint and contributors).
- Bar and bullion photos: Pexels (free Pexels license), photos 318820, 321452, 29336321, 8442328, 4607597, 20979923, 20979925.
- Product images live in `src/img/products/<product-id>.jpg`; `build.py` inlines them.
