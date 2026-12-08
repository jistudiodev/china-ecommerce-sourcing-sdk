# China & SEA E-Commerce Sourcing SDK — 1688 · Goofish (闲鱼) · AliExpress · Lazada

[![1688 Wholesale Factory Pricing & MOQ SDK](https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/1688-wholesale-hero-v1.png)](https://apify.com/jistudio/1688-wholesale-scraper)

Zero-dependency **Python** & **Node.js (ESM)** sourcing SDK + **n8n supplier monitor** unifying 4 high-demand Asian e-commerce data Actors on Apify Cloud:

- **1688 Wholesale (阿里巴巴 1688)**: Factory unit prices, MOQ tiers, supplier ratings, and SKU specs — [`jistudio/1688-wholesale-scraper`](https://apify.com/jistudio/1688-wholesale-scraper)
- **Goofish / Xianyu (闲鱼二手市场)**: Keyword search, item details, seller credit profiles & buyer comments — [`jistudio/goofish-xianyu-scraper`](https://apify.com/jistudio/goofish-xianyu-scraper)
- **AliExpress Global**: Multi-currency product details, shipping fees, store metrics & reviews — [`jistudio/aliexpress-scraper`](https://apify.com/jistudio/aliexpress-scraper)
- **Lazada SEA**: Multi-country Southeast Asia catalog & price monitoring — [`jistudio/lazada-scraper`](https://apify.com/jistudio/lazada-scraper)

> **中文简介 (Chinese Summary)**: 面向跨境电商选品、供应链比价与闲鱼行情监控的零依赖 Python / Node.js SDK，支持 **1688 批发价与起订量 (MOQ)**、**闲鱼 (Goofish/Xianyu) 搜索与商品详情**、**速卖通 (AliExpress)** 及 **Lazada** 实时结构化 JSON 数据，无需 Cookie 与登录账号。

---

## How It Works

<p align="center">
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/1688-wholesale-step1-v1.png" width="820" alt="Step 1: Search 1688 / Goofish / AliExpress keywords or URLs"/><br/>
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/step-arrow-down.svg" width="40" alt=""/><br/>
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/1688-wholesale-step2-v1.png" width="820" alt="Step 2: Clean JSON with factory pricing, MOQ & seller ratings"/>
</p>

---

## Quickstart

### 1. Python SDK (Zero Dependencies)

```bash
export APIFY_TOKEN="YOUR_APIFY_API_TOKEN"
python examples/compare_suppliers.py
```

```python
from python.china_sourcing_sdk import ChinaSourcingClient

client = ChinaSourcingClient(apify_token="YOUR_APIFY_API_TOKEN")

# 1. Search 1688 factory wholesale suppliers
items_1688 = client.search_1688(keyword="bluetooth earbuds", max_items=5)
print("1688 suppliers found:", len(items_1688))

# 2. Check Goofish (闲鱼) resale market comps
items_goofish = client.search_goofish(keyword="iPhone 15 Pro", max_items=5)
print("Goofish listings found:", len(items_goofish))

# 3. Search AliExpress global retail benchmark
items_ae = client.search_aliexpress(keyword="wireless earbuds", max_items=5)
print("AliExpress listings found:", len(items_ae))
```

### 2. Node.js 18+ (Zero Dependencies)

```javascript
import { ChinaSourcingClient } from "./node/index.mjs";

const client = new ChinaSourcingClient(process.env.APIFY_TOKEN);
const wholesale = await client.search1688({ keyword: "mechanical keyboard", maxItems: 5 });
console.log("1688 results:", wholesale.length);
```

---

## JiStudio Ecosystem

- **Apify Store**: [1688 Wholesale](https://apify.com/jistudio/1688-wholesale-scraper) · [Goofish / Xianyu](https://apify.com/jistudio/goofish-xianyu-scraper) · [AliExpress](https://apify.com/jistudio/aliexpress-scraper) · [Lazada](https://apify.com/jistudio/lazada-scraper)
- **GitHub Org**: [github.com/jistudiodev](https://github.com/jistudiodev)
- **License**: MIT — Independent market research & sourcing SDK.
