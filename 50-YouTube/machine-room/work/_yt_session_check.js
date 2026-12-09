const { chromium } = require("C:/Users/jpana/Documents/HermesTools/autosocial/node_modules/playwright");
(async () => {
  const browser = await chromium.connectOverCDP("http://127.0.0.1:9223");
  const context = browser.contexts()[0];
  const page = context.pages()[0] || await context.newPage();
  await page.goto("https://www.youtube.com", { waitUntil: "domcontentloaded", timeout: 60000 });
  await page.waitForTimeout(4000);
  const url = page.url();
  const signed = await page.locator("#avatar-btn, img#img, ytd-topbar-menu-button-renderer").count();
  const signIn = await page.getByRole("link", { name: /sign in/i }).count();
  const text = (await page.locator("body").innerText()).slice(0, 400).replace(/\s+/g, " ");
  console.log(JSON.stringify({ url, signed, signIn, text }));
})().catch((e) => { console.error("ERR", e.message); process.exit(1); });
