/** Zero-dependency Node.js 18+ ESM SDK for 1688, Goofish (Xianyu), AliExpress & Lazada (Apify). */
export class ChinaSourcingClient {
  constructor(apifyToken = process.env.APIFY_TOKEN || "") {
    if (!apifyToken) throw new Error("Provide apifyToken or set APIFY_TOKEN.");
    this.token = apifyToken;
  }

  async _runActor(actorId, runInput) {
    const url = `https://api.apify.com/v2/acts/${actorId}/run-sync-get-dataset-items?token=${encodeURIComponent(this.token)}`;
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(runInput),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
    return res.json();
  }

  search1688({ keyword, maxItems = 10 }) { return this._runActor("jistudio~1688-wholesale-scraper", { mode: "search", keyword, maxItems }); }
  searchGoofish({ keyword, maxItems = 10 }) { return this._runActor("jistudio~goofish-xianyu-scraper", { mode: "search", keyword, maxItems }); }
  searchAliExpress({ keyword, maxItems = 10, shipToCountry = "US", currency = "USD" }) { return this._runActor("jistudio~aliexpress-scraper", { mode: "search", keyword, maxItems, shipToCountry, currency }); }
  searchLazada({ keyword, country = "vn", maxItems = 10 }) { return this._runActor("jistudio~lazada-scraper", { mode: "search", keyword, country, maxItems }); }
}
