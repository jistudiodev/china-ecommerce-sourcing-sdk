import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from china_sourcing_sdk import ChinaSourcingClient

client = ChinaSourcingClient()
items = client.search_1688(keyword="usb c hub", max_items=5)
print(f"1688 suppliers returned: {len(items)}")
for it in items[:3]:
    print(" -", str(it.get("title") or it.get("subject") or "")[:60], "| Price:", it.get("price"))
