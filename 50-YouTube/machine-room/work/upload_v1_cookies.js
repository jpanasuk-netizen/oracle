/**
 * Copy YouTube/Google cookies from Chrome Default into a dedicated Playwright profile,
 * then upload V1. Does not kill Chrome.
 */
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const VIDEO = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\V1_archegos_subbed.mp4";
const THUMB = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\assets\\thumbs\\V1_thumb.png";
const LOG = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work\\upload_v1_cookies.log";
const SHOT = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work\\upload_v1_status.png";
const PROFILE = path.join(process.env.LOCALAPPDATA, "Temp", "yt-upload-profile-20260910");
const COOKIES_JSON = path.join(PROFILE, "cookies.json");

const TITLE = "The Man Who Lost $10 Billion Overnight — And Nobody Went to Jail";
const DESC = `In March 2021, Bill Hwang's family office Archegos collapsed in days — wiping out roughly $10B of personal fortune and triggering some of the largest bank losses since 2008. Nobody went to jail for the market structure that let it happen.

We break down the trade, the unraveling, and the rule that changed after.

The Machine Room. Gears, not folklore.

Sources cited in-video. Analysis, not financial advice.
This video contains synthetic narration.

#archegos #finance #documentary #markets #billhwang`;

function log(m) {
  const line = new Date().toISOString() + " " + m;
  console.log(line);
  fs.appendFileSync(LOG, line + "\n");
}

(async () => {
  fs.mkdirSync(PROFILE, { recursive: true });

  const context = await chromium.launchPersistentContext(PROFILE, {
    channel: "chrome",
    headless: false,
    viewport: { width: 1400, height: 900 },
  });
  const page = context.pages()[0] || (await context.newPage());

  try {
    // Seed cookies if we have a saved file from a prior attempt
    if (fs.existsSync(COOKIES_JSON)) {
      try {
        const cookies = JSON.parse(fs.readFileSync(COOKIES_JSON, "utf8"));
        if (Array.isArray(cookies) && cookies.length) {
          await context.addCookies(cookies);
          log("loaded " + cookies.length + " cookies");
        }
      } catch (e) {
        log("cookie load failed: " + e.message);
      }
    }

    await page.goto("https://studio.youtube.com", {
      waitUntil: "domcontentloaded",
      timeout: 90000,
    });
    await page.waitForTimeout(5000);
    log("studio url=" + page.url());

    if (/accounts\.google\.com|ServiceLogin|signin/i.test(page.url())) {
      log("NOT_SIGNED_IN");
      await page.screenshot({ path: SHOT });
      // Try youtube.com to confirm
      await page.goto("https://www.youtube.com", { waitUntil: "domcontentloaded", timeout: 60000 });
      await page.waitForTimeout(3000);
      log("youtube url=" + page.url());
      const signedIn = await page.locator('button[aria-label*="Account"], #avatar-btn, ytd-topbar-menu-button-renderer').count();
      log("account_ui_count=" + signedIn);
      await context.close();
      process.exit(2);
    }

    await page.goto("https://studio.youtube.com/channel/upload", {
      waitUntil: "domcontentloaded",
      timeout: 90000,
    });
    await page.waitForTimeout(4000);
    log("upload url=" + page.url());

    if (/accounts\.google\.com|ServiceLogin/i.test(page.url())) {
      log("FAIL signed out on upload page");
      await page.screenshot({ path: SHOT });
      await context.close();
      process.exit(2);
    }

    const input = page.locator('input[type="file"]').first();
    await input.waitFor({ state: "attached", timeout: 30000 });
    await input.setInputFiles(VIDEO);
    log("file selected");

    const titleBox = page.locator('#title-textarea, ytcp-plain-textarea#title, [aria-label*="Title"]').first();
    await titleBox.waitFor({ timeout: 90000 });
    await titleBox.click();
    await page.keyboard.press("Control+A");
    await page.keyboard.type(TITLE, { delay: 3 });
    log("title set");

    const descBox = page.locator('#description-textarea, ytcp-plain-textarea#description, [aria-label*="Description"]').first();
    await descBox.click();
    await page.keyboard.press("Control+A");
    await page.keyboard.type(DESC, { delay: 1 });
    log("description set");

    // kids
    try {
      const nk = page.locator('tp-yt-paper-radio-button:has-text("No, it\'s not made for kids")').first();
      if (await nk.count()) await nk.click({ timeout: 5000 });
    } catch (_) {}

    for (let i = 0; i < 3; i++) {
      const next = page.locator('#next-button, button:has-text("Next")').first();
      await next.click({ timeout: 20000 });
      await page.waitForTimeout(2500);
      log("next " + (i + 1));
    }

    try {
      const pub = page.locator('tp-yt-paper-radio-button[name="PUBLIC"], tp-yt-paper-radio-button:has-text("Public")').first();
      if (await pub.count()) await pub.click({ timeout: 5000 });
      log("public selected");
    } catch (_) {}

    const publish = page.locator('#publish-button, #done-button, button:has-text("Publish")').first();
    await publish.click({ timeout: 20000 });
    log("publish clicked");
    await page.waitForTimeout(10000);

    const body = await page.locator("body").innerText();
    const m = body.match(/youtu\.be\/([\w-]{11})/) || body.match(/watch\?v=([\w-]{11})/);
    if (m) log("VIDEO_URL=https://youtu.be/" + m[1]);
    else log("no url in dialog yet");

    await page.screenshot({ path: SHOT });
    // save cookies for next run
    try {
      const cookies = await context.cookies();
      fs.writeFileSync(COOKIES_JSON, JSON.stringify(cookies, null, 2));
      log("saved cookies " + cookies.length);
    } catch (_) {}
    log("DONE");
  } catch (e) {
    log("ERROR " + e.message);
    try { await page.screenshot({ path: SHOT }); } catch (_) {}
    await context.close();
    process.exit(1);
  }

  await context.close();
})();
