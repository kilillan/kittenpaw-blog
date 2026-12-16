// Tells Bing, Yandex, Naver and Seznam (IndexNow) which blog pages are new or changed, so they get crawled quickly.
// Compares docs/sitemap.xml with indexnow.json (what was last sent) and submits only the differences.
import fs from "node:fs";
const KEY = "c1d552efd6b7a286ec3587f1c509ced3", HOST = "kittenpawtutorials.com";
const read = (f, d) => { try { return JSON.parse(fs.readFileSync(f, "utf8")); } catch { return d; } };
const now = Object.fromEntries([...fs.readFileSync("docs/sitemap.xml", "utf8").matchAll(/<loc>([^<]+)<\/loc>\s*<lastmod>([^<]+)<\/lastmod>/g)].map(m => [m[1], m[2]]));
const sent = read("indexnow.json", {});
const list = [...Object.keys(now).filter(u => sent[u] !== now[u]), ...Object.keys(sent).filter(u => !(u in now))].slice(0, 9000);
if (!list.length) { console.log("IndexNow: nothing changed."); process.exit(0); }
const r = await fetch("https://api.indexnow.org/indexnow", { method: "POST", headers: { "Content-Type": "application/json; charset=utf-8" },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList: list }) });
console.log(`IndexNow: sent ${list.length} URLs, status ${r.status} ${await r.text()}`);
if (r.ok) fs.writeFileSync("indexnow.json", JSON.stringify(now));
