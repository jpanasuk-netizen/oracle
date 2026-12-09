/**
 * Upload ONLY the shorts that 429'd. Never touch the two already live:
 *   V2_short_1_hook.mp4  -> uI2XCo5HXQI
 *   V2_short_3_payoff.mp4 -> o4af4agw6RU
 */
const path = require("path");
const fs = require("fs");
const { chromium } = require("C:/Users/jpana/Documents/HermesTools/autosocial/node_modules/playwright");

const SHORTS_DIR = "C:\\Users\\jpana\\Documents\\HermesVideosPull\\machine-room-renders\\shorts";
const ALREADY_LIVE = new Set(["V2_short_1_hook.mp4", "V2_short_3_payoff.mp4"]);
const LIVE_IDS = { "V2_short_1_hook.mp4": "uI2XCo5HXQI", "V2_short_3_payoff.mp4": "o4af4agw6RU" };

const JOBS = [
  {
    file: "V2_short_2_meat.mp4",
    title: "V2 Short 2: Meat – No Market Need Is What Actually Kills Startups",
    description:
      "The real killer of new businesses isn't funding. It's building something nobody asked for.\n\nThe Machine Room. Short 2 of 3 from Why 90% of New Businesses Fail in Year One.\n#Shorts #business #startups",
  },
  {
    file: "V3_short_1_hook.mp4",
    title: "V3 Short 1: Hook – The $60 Video That Makes $700 While You Sleep",
    description:
      "A channel started 30 days ago made $3,300 from videos people fall asleep to. Here's the honest math.\n\nThe Machine Room. Short 1 of 3 from The $60 Video That Makes $700 While You Sleep.\n#Shorts #youtube #faceless",
  },
  {
    file: "V3_short_2_meat.mp4",
    title: "V3 Short 2: Meat – The Real Cost Math Behind Faceless YouTube",
    description:
      "Break-even is 12,000 views at $5 RPM. The winner pays for the month. That's the model.\n\nThe Machine Room. Short 2 of 3 from The $60 Video That Makes $700 While You Sleep.\n#Shorts #youtube #faceless",
  },
  {
    file: "V3_short_3_payoff.mp4",
    title: "V3 Short 3: Payoff – Three Failure Modes That Kill New Channels",
    description:
      "Spam trap. Week-four quit. Low-effort lane. Avoid those three and the math works.\n\nThe Machine Room. Short 3 of 3 from The $60 Video That Makes $700 While You Sleep.\n#Shorts #youtube #faceless",
  },
];

const USER_DATA = path.join(process.env.LOCALAPPDATA, "Temp", "yt-upload-profile");
const OUT = path.join(__dirname, "MISSING_SHORTS_UPLOAD.json");
const LOG = path.join(__dirname, "upload_missing_shorts.log");

function log(...args) {
  const line = args.map((a) => (typeof a === "string" ? a : JSON.stringify(a))).join(" ");
  fs.appendFileSync(LOG, line + "\n");
  console.log(line);
}

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

async function clickFirst(page, locators, timeout = 4000) {
  for (const loc of locators) {
    const n = await loc.count().catch(() => 0);
    for (let i = 0; i < n; i += 1) {
      const el = loc.nth(i);
      if (!(await el.isVisible().catch(() => false))) continue;
      if (await el.isDisabled().catch(() => false)) continue;
      try {
        await el.click({ timeout });
        return true;
      } catch {
        try {
          await el.click({ timeout, force: true });
          return true;
        } catch {
          /* next */
        }
      }
    }
  }
  return false;
}

async function fillEditable(page, locators, value) {
  for (const loc of locators) {
    if ((await loc.count()) === 0) continue;
    const el = loc.first();
    try {
      await el.click({ timeout: 5000 });
      await page.keyboard.press("Control+A");
      await page.keyboard.press("Delete");
      await page.keyboard.type(value, { delay: 8 });
      await el.evaluate((node, next) => {
        node.textContent = next;
        node.dispatchEvent(new InputEvent("input", { bubbles: true, composed: true }));
        node.dispatchEvent(new Event("change", { bubbles: true, composed: true }));
      }, value);
      return true;
    } catch {
      /* next */
    }
  }
  return false;
}

async function extractVideoId(page) {
  const hrefs = await page.evaluate(() =>
    [...document.querySelectorAll("a[href]")].map((a) => a.getAttribute("href") || "")
  );
  const text = (await page.locator("body").innerText().catch(() => "")) || "";
  const blob = hrefs.join("\n") + "\n" + text;
  const m =
    blob.match(/youtu\.be\/([a-zA-Z0-9_-]{11})/) ||
    blob.match(/watch\?v=([a-zA-Z0-9_-]{11})/) ||
    blob.match(/\/video\/([a-zA-Z0-9_-]{11})/) ||
    blob.match(/\/shorts\/([a-zA-Z0-9_-]{11})/);
  return m ? m[1] : null;
}

async function uploadOne(page, job) {
  const videoPath = path.join(SHORTS_DIR, job.file);
  if (!fs.existsSync(videoPath)) throw new Error("missing file " + videoPath);
  if (ALREADY_LIVE.has(job.file)) throw new Error("refusing to re-upload live file " + job.file);

  await page.goto("https://studio.youtube.com", { waitUntil: "domcontentloaded", timeout: 90000 });
  await sleep(2500);
  if (/accounts\.google\.com/.test(page.url())) {
    throw new Error("YouTube Studio hit a Google sign-in wall; not entering credentials.");
  }

  const createClicked = await clickFirst(page, [
    page.locator('ytcp-button.ytcpAppHeaderCreateIcon button'),
    page.getByRole("button", { name: /create/i }),
    page.locator('button[aria-label*="Create" i]'),
  ]);
  if (createClicked) await sleep(800);

  await clickFirst(page, [
    page.getByRole("menuitem", { name: /upload videos/i }),
    page.getByRole("button", { name: /upload videos/i }),
    page.locator('a[href*="/videos/upload"]'),
    page.locator('[role="menuitem"]').filter({ hasText: /upload/i }),
  ]);
  await sleep(1500);

  let fileInput = page.locator('input[type="file"]').first();
  if ((await fileInput.count()) === 0) {
    await page.goto("https://studio.youtube.com/channel/upload", { waitUntil: "domcontentloaded" });
    await sleep(2000);
    fileInput = page.locator('input[type="file"]').first();
  }
  if ((await fileInput.count()) === 0) {
    throw new Error("no file input on Studio upload page; url=" + page.url());
  }
  await fileInput.setInputFiles(videoPath);

  // Wait for title field (upload started).
  const titleBox = page.locator('#title-textarea #textbox[contenteditable="true"]').first();
  await titleBox.waitFor({ state: "visible", timeout: 180000 });

  const titleOk = await fillEditable(page, [
    page.locator('#title-textarea #textbox[contenteditable="true"]'),
    page.locator('#title-textarea [role="textbox"][contenteditable="true"]'),
    page.locator("#title-textarea textarea"),
  ], job.title.slice(0, 95));
  if (!titleOk) throw new Error("could not set title");

  await fillEditable(page, [
    page.locator('#description-textarea #textbox[contenteditable="true"]'),
    page.locator('#description-textarea [role="textbox"][contenteditable="true"]'),
    page.locator("#description-textarea textarea"),
  ], job.description);

  await clickFirst(page, [
    page.locator('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]'),
    page.getByRole("radio", { name: /not made for kids/i }),
  ]);

  // Next through checks / video elements / visibility.
  for (let i = 0; i < 6; i += 1) {
    const done = page.locator("ytcp-button#done-button button").first();
    if (await done.isVisible().catch(() => false)) break;
    const vis = page.getByRole("radio", { name: /unlisted/i });
    if ((await vis.count()) > 0 && (await vis.first().isVisible().catch(() => false))) break;
    const clicked = await clickFirst(page, [
      page.locator("ytcp-button#next-button button"),
      page.getByRole("button", { name: /^next$/i }),
    ]);
    if (!clicked) break;
    await sleep(1200);
  }

  await clickFirst(page, [
    page.getByRole("radio", { name: /unlisted/i }),
    page.locator("tp-yt-paper-radio-button").filter({ hasText: /unlisted/i }),
  ]);

  const published = await clickFirst(page, [
    page.locator("ytcp-button#done-button button"),
    page.getByRole("button", { name: /publish|save/i }),
  ]);
  if (!published) throw new Error("could not click publish/save");

  let id = null;
  for (let i = 0; i < 40; i += 1) {
    id = await extractVideoId(page);
    if (id && !Object.values(LIVE_IDS).includes(id)) break;
    await sleep(1500);
  }
  if (id && Object.values(LIVE_IDS).includes(id)) {
    throw new Error("extracted an already-live id; aborting to avoid overwrite: " + id);
  }
  return { ok: true, file: job.file, title: job.title, id, url: id ? "https://youtu.be/" + id : null };
}

async function main() {
  for (const job of JOBS) {
    if (ALREADY_LIVE.has(job.file)) {
      throw new Error("job list contains a live file: " + job.file);
    }
  }

  const browser = await chromium.connectOverCDP("http://127.0.0.1:9223");
  const context = browser.contexts()[0] || (await browser.newContext());
  const page = context.pages()[0] || (await context.newPage());
  const results = [];
  try {
    for (const job of JOBS) {
      log("UPLOADING", job.file);
      try {
        const rec = await uploadOne(page, job);
        log("OK", rec.file, rec.id || "(no id yet)");
        results.push(rec);
      } catch (err) {
        log("FAIL", job.file, err.message);
        const shot = path.join(__dirname, "upload-fail-" + job.file.replace(/\.mp4$/, "") + ".png");
        await page.screenshot({ path: shot, fullPage: true }).catch(() => {});
        results.push({ ok: false, file: job.file, title: job.title, error: err.message, screenshot: shot });
        break;
      }
    }
  } finally {
    fs.writeFileSync(OUT, JSON.stringify({ skippedLive: LIVE_IDS, results }, null, 2));
    // Leave Chrome open; do not close the user's browser.
  }
  log("WROTE", OUT);
}

main().catch((err) => {
  try { log("FATAL", err.message); } catch (_) { console.error("FATAL", err.message); }
  process.exit(1);
});
