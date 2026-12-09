/**
 * Upload V1 using the existing yt-upload-profile (cookies from prior Machine Room uploads).
 */
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");

const VIDEO = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\V1_archegos_subbed.mp4";
const LOG = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work\\upload_v1_existing.log";
const SHOT = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work\\upload_v1_status.png";
const PROFILE = path.join(process.env.LOCALAPPDATA, "Temp", "yt-upload-profile");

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
  log("profile=" + PROFILE + " exists=" + fs.existsSync(PROFILE));
  const context = await chromium.launchPersistentContext(PROFILE, {
    channel: "chrome",
    headless: false,
    viewport: { width: 1400, height: 900 },
  });
  const page = context.pages()[0] || (await context.newPage());

  try {
    await page.goto("https://www.youtube.com", { waitUntil: "domcontentloaded", timeout: 90000 });
    await page.waitForTimeout(4000);
    log("youtube url=" + page.url());

    // Check sign-in via avatar or sign-in button
    const signIn = await page.locator('a[href*="ServiceLogin"], button:has-text("Sign in")').count();
    const avatar = await page.locator('#avatar-btn, button[aria-label*="Account"]').count();
    log("signInUi=" + signIn + " avatarUi=" + avatar);

    if (signIn > 0 && avatar === 0) {
      log("NOT_SIGNED_IN in yt-upload-profile");
      await page.screenshot({ path: SHOT });
      await context.close();
      process.exit(2);
    }

    await page.goto("https://studio.youtube.com/channel/upload", {
      waitUntil: "domcontentloaded",
      timeout: 90000,
    });
    await page.waitForTimeout(5000);
    log("upload url=" + page.url());

    if (/accounts\.google\.com|ServiceLogin/i.test(page.url())) {
      log("FAIL login wall on studio");
      await page.screenshot({ path: SHOT });
      await context.close();
      process.exit(2);
    }

    // Ensure we're on Machine Room if multiple channels
    const pageText = await page.locator("body").innerText().catch(() => "");
    if (/Big J Ret|3jsa7/i.test(pageText) && !/Machine Room/i.test(pageText)) {
      log("WARN channel may not be Machine Room");
    }

    const input = page.locator('input[type="file"]').first();
    await input.waitFor({ state: "attached", timeout: 45000 });
    await input.setInputFiles(VIDEO);
    log("file selected, waiting for title");

    const titleBox = page.locator('#title-textarea, ytcp-plain-textarea#title, [aria-label*="Title"]').first();
    await titleBox.waitFor({ timeout: 120000 });
    await titleBox.click();
    await page.keyboard.press("Control+A");
    await page.keyboard.type(TITLE, { delay: 3 });
    log("title set");

    const descBox = page.locator('#description-textarea, ytcp-plain-textarea#description, [aria-label*="Description"]').first();
    await descBox.click();
    await page.keyboard.press("Control+A");
    await page.keyboard.type(DESC, { delay: 1 });
    log("description set");

    try {
      const nk = page.locator('tp-yt-paper-radio-button:has-text("No, it\'s not made for kids")').first();
      if (await nk.count()) await nk.click({ timeout: 8000 });
      log("kids radio clicked");
    } catch (e) { log("kids skip " + e.message); }

    for (let i = 0; i < 3; i++) {
      const next = page.locator("#next-button, button:has-text('Next')").first();
      await next.click({ timeout: 25000 });
      await page.waitForTimeout(3000);
      log("next " + (i + 1));
    }

    try {
      const pub = page.locator('tp-yt-paper-radio-button[name="PUBLIC"], tp-yt-paper-radio-button:has-text("Public")').first();
      if (await pub.count()) await pub.click({ timeout: 8000 });
      log("public selected");
    } catch (e) { log("public skip " + e.message); }

    const publish = page.locator("#publish-button, #done-button, button:has-text('Publish')").first();
    await publish.click({ timeout: 25000 });
    log("publish clicked");
    await page.waitForTimeout(12000);
    await page.screenshot({ path: SHOT });

    const body = await page.locator("body").innerText();
    const m = body.match(/youtu\.be\/([\w-]{11})/) || body.match(/watch\?v=([\w-]{11})/);
    if (m) {
      log("VIDEO_ID=" + m[1]);
      log("VIDEO_URL=https://youtu.be/" + m[1]);
    } else {
      log("no url captured — check screenshot");
      log("body snippet: " + body.slice(0, 500).replace(/\n/g, " | "));
    }
    log("DONE");
  } catch (e) {
    log("ERROR " + e.message);
    try { await page.screenshot({ path: SHOT }); } catch (_) {}
    await context.close();
    process.exit(1);
  }
  await context.close();
})();
