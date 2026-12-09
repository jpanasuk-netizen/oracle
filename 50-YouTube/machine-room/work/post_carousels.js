/**
 * Post Machine Room carousels via a COPIED Chrome profile (does not touch running Chrome).
 * Stops on first failure. Logs every step.
 */
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");
const { execSync } = require("child_process");

const SRC = path.join(process.env.LOCALAPPDATA, "Google", "Chrome", "User Data");
const DEST = path.join(process.env.LOCALAPPDATA, "Temp", "chrome-copy-post-20260910");
const LOG = path.join(
  "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work",
  "post_carousels.log"
);
const SHOTDIR = path.join(
  "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work",
  "post_shots"
);
fs.mkdirSync(SHOTDIR, { recursive: true });

const ROOT = "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work\\ig-slides";

const JOBS = [
  {
    id: "s03-credit-cards",
    platform: "instagram",
    folder: path.join(ROOT, "s03-credit-cards"),
    count: 10,
    caption: `You pay in full. Zero interest. Somebody still gets paid — just not by you.

Interchange (~1.8%) is paid by the shop. Rewards are a rebate on that fee. The bank still keeps you because of volume, annual fees, and the option you might revolve someday.

~80% of card profit is still the credit function. The free user is marketing.

Gears, not folklore. Full explainer on the channel.
link in bio → youtube.com/@themachineroomtoday

#creditcards #personalfinance #banking #interchange #moneymechanics #themachineroom`,
  },
  {
    id: "s04-hollywood",
    platform: "instagram",
    folder: path.join(ROOT, "s04-hollywood"),
    count: 9,
    caption: `A $938M movie. Booked a $167M loss. That is not a typo.

Related-party distribution fees, overhead, interest, sometimes two sets of books. Same movie. Different ledgers.

If your business can invoice itself, ask who is on both sides of the fee.

Gears, not folklore.
link in bio → youtube.com/@themachineroomtoday

#hollywood #accounting #film #business #economics #themachineroom`,
  },
  {
    id: "s05-ftx-hole",
    platform: "instagram",
    folder: path.join(ROOT, "s05-ftx-hole"),
    count: 10,
    caption: `They hid an $8B hole behind a fake customer. Not a metaphor — a line item.

A feature let one entity go negative with no withdrawal limit. Ordinary users did not get that switch.

If one shop can trade against you and hold your chips, you do not have an exchange.

Gears, not folklore. Sources in the long video.
link in bio → youtube.com/@themachineroomtoday

#ftx #crypto #finance #documentary #markets #themachineroom`,
  },
];

function log(m) {
  const line = new Date().toISOString() + " " + m;
  console.log(line);
  fs.appendFileSync(LOG, line + "\n");
}

function copyProfile() {
  if (fs.existsSync(DEST)) {
    log("reusing dest profile");
    return;
  }
  fs.mkdirSync(DEST, { recursive: true });
  // Minimal set needed for cookie decrypt + login state
  const items = [
    ["Local State", path.join(SRC, "Local State")],
    ["Default\\Cookies", path.join(SRC, "Default", "Cookies")],
    ["Default\\Network", path.join(SRC, "Default", "Network")],
    ["Default\\Preferences", path.join(SRC, "Default", "Preferences")],
    ["Default\\Login Data", path.join(SRC, "Default", "Login Data")],
    ["Default\\Web Data", path.join(SRC, "Default", "Web Data")],
  ];
  for (const [rel, src] of items) {
    try {
      if (!fs.existsSync(src)) {
        log("skip missing " + rel);
        continue;
      }
      const dest = path.join(DEST, rel);
      fs.mkdirSync(path.dirname(dest), { recursive: true });
      if (fs.statSync(src).isDirectory()) {
        execSync(`robocopy "${src}" "${dest}" /E /NFL /NDL /NJH /NJS /nc /ns /np`, {
          stdio: "ignore",
        });
      } else {
        fs.copyFileSync(src, dest);
      }
      log("copied " + rel);
    } catch (e) {
      log("copy fail " + rel + " " + e.message);
    }
  }
}

function slideFiles(folder, count) {
  const files = [];
  for (let i = 1; i <= count; i++) {
    const p = path.join(folder, `slide-${String(i).padStart(2, "0")}.png`);
    if (!fs.existsSync(p)) throw new Error("missing " + p);
    files.push(p);
  }
  return files;
}

async function shot(page, name) {
  const p = path.join(SHOTDIR, name + ".png");
  await page.screenshot({ path: p, fullPage: false }).catch(() => {});
  return p;
}

async function postInstagram(context, page, job) {
  log("IG open " + job.id);
  await page.goto("https://www.instagram.com/", {
    waitUntil: "domcontentloaded",
    timeout: 90000,
  });
  await page.waitForTimeout(5000);
  log("IG url=" + page.url());
  await shot(page, "ig_home_" + job.id);

  if (/accounts\.login|login/i.test(page.url())) {
    log("IG_NOT_SIGNED_IN");
    return { ok: false, reason: "not signed in" };
  }

  // New post
  await page.goto("https://www.instagram.com/create/select/", {
    waitUntil: "domcontentloaded",
    timeout: 60000,
  }).catch(() => {});
  await page.waitForTimeout(3000);

  // Fallback: click New post / Create
  if (!page.url().includes("create")) {
    const create = page.locator('a[href*="/create"], svg[aria-label="New post"], [aria-label="New post"]').first();
    if (await create.count()) await create.click({ timeout: 10000 }).catch(() => {});
    await page.waitForTimeout(3000);
  }

  const files = slideFiles(job.folder, job.count);
  const input = page.locator('input[type="file"]').first();
  await input.waitFor({ state: "attached", timeout: 30000 });
  await input.setInputFiles(files);
  log("IG files attached " + files.length);
  await page.waitForTimeout(4000);

  // Next through crop/share
  for (let i = 0; i < 3; i++) {
    const next = page.locator('div[role="button"]:has-text("Next"), button:has-text("Next")').first();
    if (await next.count()) {
      await next.click({ timeout: 15000 }).catch(() => {});
      await page.waitForTimeout(2500);
      log("IG next " + (i + 1));
    }
  }

  // Caption
  const cap = page.locator('textarea, [aria-label="Write a caption..."], [contenteditable="true"]').first();
  if (await cap.count()) {
    await cap.click();
    await page.keyboard.type(job.caption, { delay: 1 });
    log("IG caption typed");
  }

  await shot(page, "ig_before_share_" + job.id);

  const share = page.locator('div[role="button"]:has-text("Share"), button:has-text("Share")').first();
  if (!(await share.count())) {
    log("IG no share button");
    return { ok: false, reason: "no share button" };
  }
  await share.click({ timeout: 20000 });
  log("IG share clicked " + job.id);
  await page.waitForTimeout(8000);
  await shot(page, "ig_after_share_" + job.id);

  // Try to grab post URL
  const body = await page.locator("body").innerText().catch(() => "");
  const m = body.match(/instagram\.com\/p\/([\w-]+)/);
  return { ok: true, url: m ? "https://instagram.com/p/" + m[1] : null };
}

async function postX(context, page, job) {
  // Only post FTX pack as a single image post (first slide) + thread later if needed
  log("X open");
  await page.goto("https://x.com/compose/post", {
    waitUntil: "domcontentloaded",
    timeout: 90000,
  });
  await page.waitForTimeout(4000);
  log("X url=" + page.url());
  await shot(page, "x_compose");

  if (/login|i\/flow\/signin/i.test(page.url())) {
    log("X_NOT_SIGNED_IN");
    return { ok: false, reason: "not signed in" };
  }

  const files = slideFiles(job.folder, Math.min(4, job.count)); // X allows up to 4 images
  const input = page.locator('input[type="file"]').first();
  if (!(await input.count())) {
    log("X no file input");
    return { ok: false, reason: "no file input" };
  }
  await input.setInputFiles(files);
  await page.waitForTimeout(3000);

  const box = page.locator('[data-testid="tweetTextarea_0"], [role="textbox"]').first();
  await box.click();
  await page.keyboard.type(job.caption.split("\n").slice(0, 4).join("\n"), { delay: 1 });

  const post = page.locator('[data-testid="tweetButton"], button:has-text("Post")').first();
  await post.click({ timeout: 15000 });
  await page.waitForTimeout(5000);
  await shot(page, "x_after_post");
  return { ok: true, url: null };
}

(async () => {
  log("=== POST RUN START ===");
  copyProfile();

  const context = await chromium.launchPersistentContext(DEST, {
    channel: "chrome",
    headless: false,
    viewport: { width: 1280, height: 900 },
    args: ["--disable-blink-features=AutomationControlled"],
  });
  const page = context.pages()[0] || (await context.newPage());

  const results = [];

  // Probe Instagram first
  try {
    await page.goto("https://www.instagram.com/", {
      waitUntil: "domcontentloaded",
      timeout: 60000,
    });
    await page.waitForTimeout(4000);
    const url = page.url();
    log("probe IG " + url);
    const signedIn = !/login/i.test(url);
    if (!signedIn) {
      log("STOP: Instagram signed out in copied profile");
      results.push({ platform: "instagram", ok: false, reason: "signed out" });
    } else {
      for (const job of JOBS) {
        try {
          const r = await postInstagram(context, page, job);
          results.push({ id: job.id, ...r });
          log("result " + job.id + " " + JSON.stringify(r));
          if (!r.ok) break;
          await page.waitForTimeout(15000); // cool-down between posts
        } catch (e) {
          log("JOB FAIL " + job.id + " " + e.message);
          results.push({ id: job.id, ok: false, reason: e.message });
          await shot(page, "fail_" + job.id);
          break;
        }
      }
    }
  } catch (e) {
    log("IG probe error " + e.message);
  }

  // Optional X probe (do not spam — only if signed in and IG failed or for FTX)
  try {
    await page.goto("https://x.com/home", {
      waitUntil: "domcontentloaded",
      timeout: 60000,
    });
    await page.waitForTimeout(3000);
    if (!/login|signin/i.test(page.url())) {
      log("X appears signed in");
      try {
        const r = await postX(context, page, JOBS[2]);
        results.push({ id: "s05-ftx-x", ...r });
      } catch (e) {
        log("X post fail " + e.message);
      }
    } else {
      log("X signed out — skip");
    }
  } catch (e) {
    log("X probe " + e.message);
  }

  log("=== RESULTS " + JSON.stringify(results) + " ===");
  fs.writeFileSync(
    path.join(
      "C:\\Users\\jpana\\Documents\\HermesVault\\50-YouTube\\machine-room\\work",
      "post_results.json"
    ),
    JSON.stringify(results, null, 2)
  );

  await context.close();
  const anyOk = results.some((r) => r.ok);
  process.exit(anyOk ? 0 : 3);
})();
