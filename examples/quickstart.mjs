import { ChinaSourcingClient } from "../node/index.mjs";

const client = new ChinaSourcingClient();
const items = await client.searchGoofish({ keyword: "iPhone 15", maxItems: 5 });
console.log("Goofish listings:", items.length);
