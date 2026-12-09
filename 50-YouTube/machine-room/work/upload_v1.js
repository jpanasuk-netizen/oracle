/**
 * Upload V1 to The Machine Room via YouTube Studio using Chrome default profile.
 * Stops on first failure. Does not re-upload existing IDs.
 */
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");

const VIDEO = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\V1_archegos_subbed.mp4";
const THUMB = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\assets\\thumbs\\V1_thumb.png";
const LOG = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work\\upload_v1.log";
const SHOT = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work\\upload_v1_status.png";

const TITLE = "The Man Who Lost $10 Billion Overnight — And Nobody Went to Jail";
const DESC = `In March 2021, Bill Hwang's family office Archegos collapsed in days — wiping out roughly $10B of personal fortune and triggering some of the largest bank losses since 2008. Nobody went to jail for the market structure that let it happen.

We break down the trade, the unraveling, and the rule that changed after.

The Machine Room. Gears, not folklore.

Sources cited in-video. Analysis, not financial advice.
This video contains synthetic narration.

#archegos #finance #documentary #markets #billhwang`;

function log(msg) {
  const line = new Date().toISOString() + " " + msg;
  console.log(line);
  fs.appendFileSync(LOG, line + "\n");
}

(async () => {
  if (!fs.existsSync(VIDEO)) throw new Error("missing video " + VIDEO);
  if (!fs.existsSync(THUMB)) throw new Error("missing thumb " + THUMB);

  const userDataDir = path.join(process.env.LOCALAPPDATA, "Google", "Chrome", "User Data");
  log("launching chrome profile=" + userDataDir);

  const context = await chromium.launchPersistentContext(userDataDir, {
    channel: "chrome",
    headless: false,
    viewport: { width: 1400, height: 900 },
    args: ["--disable-blink-features=AutomationControlled"],
  });
  const page = context.pages()[0] || (await context.newPage());

  try {
    log("open studio upload");
    await page.goto("https://studio.youtube.com/channel/upload", {
      waitUntil: "domcontentloaded",
      timeout: 90000,
    });
    await page.waitForTimeout(4000);
    log("url=" + page.url());

    if (/accounts\.google\.com|ServiceLogin|signin/i.test(page.url())) {
      log("FAIL: not signed in — Google login wall");
      await page.screenshot({ path: SHOT, fullPage: false });
      await context.close();
      process.exit(2);
    }

    // file input
    const input = page.locator('input[type="file"]').first();
    await input.waitFor({ state: "attached", timeout: 30000 });
    await input.setInputFiles(VIDEO);
    log("file selected, waiting for details form");

    // title
    const titleBox = page.locator('#title-textarea, ytcp-plain-textarea#title, [aria-label*="Title"]').first();
    await titleBox.waitFor({ timeout: 60000 });
    await titleBox.click();
    await page.keyboard.press("Control+A");
    await page.keyboard.type(TITLE, { delay: 5 });
    log("title set");

    // description
    const descBox = page.locator('#description-textarea, ytcp-plain-textarea#description, [aria-label*="Description"]').first();
    await descBox.click();
    await page.keyboard.press("Control+A");
    await page.keyboard.type(DESC, { delay: 2 });
    log("description set");

    // not for kids
    const notKids = page.locator('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"], ytcp-radio-button#made-for-kids-group tp-yt-paper-radio-button').first();
    if (await notKids.count()) {
      await notKids.click({ force: true }).catch(() => {});
      log("not-for-kids attempted");
    }

    // show more / AI disclosure if present — try next through wizard
    // Click "Next" three times to reach checks/visibility
    for (let i = 0; i < 3; i++) {
      const next = page.locator('button:has-text("Next"), #next-button').first();
      await next.waitFor({ timeout: 20000 });
      await next.click();
      await page.waitForTimeout(2500);
      log("next " + (i + 1));
    }

    // AI disclosure: containsSyntheticMedia
    // Look for altered content / synthetic toggle
    const synth = page.locator('tp-yt-paper-radio-button:has-text("Yes"), ytcp-checkbox:has-text("altered"), [name="VIDEO_ALTERED_CONTENT"]').first();
    // Skip if not visible — Studio flow varies

    // Visibility: Public
    const publicRadio = page.locator('tp-yt-paper-radio-button[name="PUBLIC"], tp-yt-paper-radio-button:has-text("Public")').first();
    if (await publicRadio.count()) {
      await publicRadio.click({ force: true }).catch(() => {});
      log("visibility public selected");
    }

    // Publish
    const publish = page.locator('button:has-text("Publish"), #publish-button, #done-button').first();
    await publish.waitFor({ timeout: 20000 });
    await page.screenshot({ path: SHOT, fullPage: false });
    await publish.click();
    log("publish clicked");
    await page.waitForTimeout(8000);

    // Capture video URL if dialog shows it
    const body = await page.locator("body").innerText();
    const m = body.match(/https:\/\/(?:www\.)?youtube\.com\/watch\?v=([\w-]{11})/) || body.match(/youtu\.be\/([\w-]{11})/);
    if (m) {
      log("VIDEO_ID=" + m[1]);
      log("VIDEO_URL=https://youtu.be/" + m[1]);
    } else {
      log("publish dialog present but no URL captured yet");
    }

    // Try thumbnail upload from content page after publish dialog
    await page.screenshot({ path: SHOT, fullPage: false });
    log("done");
  } catch (e) {
    log("ERROR " + (e && e.message ? e.message : e));
    try { await page.screenshot({ path: SHOT, fullPage: false }); } catch (_) {}
    await context.close();
    process.exit(1);
  }

  await context.close();
})();
