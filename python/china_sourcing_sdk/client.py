"""Zero-dependency Python SDK for 1688, Goofish (Xianyu), AliExpress & Lazada via Apify Cloud."""
import json
import os
import urllib.parse
import urllib.request


class ChinaSourcingClient:
    def __init__(self, apify_token: str | None = None, timeout: int = 90):
        self.token = apify_token or os.environ.get("APIFY_TOKEN", "")
        if not self.token:
            raise ValueError("Provide apify_token or set APIFY_TOKEN environment variable.")
        self.timeout = timeout

    def _run_actor(self, actor_id: str, run_input: dict) -> list[dict]:
        qs = urllib.parse.urlencode({"token": self.token})
        url = f"https://api.apify.com/v2/acts/{actor_id}/run-sync-get-dataset-items?{qs}"
        req = urllib.request.Request(
            url,
            data=json.dumps(run_input).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def search_1688(self, keyword: str, max_items: int = 10) -> list[dict]:
        return self._run_actor("jistudio~1688-wholesale-scraper", {"mode": "search", "keyword": keyword, "maxItems": max_items})

    def search_goofish(self, keyword: str, max_items: int = 10) -> list[dict]:
        return self._run_actor("jistudio~goofish-xianyu-scraper", {"mode": "search", "keyword": keyword, "maxItems": max_items})

    def search_aliexpress(self, keyword: str, max_items: int = 10, country: str = "US", currency: str = "USD") -> list[dict]:
        return self._run_actor("jistudio~aliexpress-scraper", {"mode": "search", "keyword": keyword, "maxItems": max_items, "shipToCountry": country, "currency": currency})

    def search_lazada(self, keyword: str, country: str = "vn", max_items: int = 10) -> list[dict]:
        return self._run_actor("jistudio~lazada-scraper", {"mode": "search", "keyword": keyword, "country": country, "maxItems": max_items})
