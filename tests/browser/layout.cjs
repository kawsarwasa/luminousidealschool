const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const { chromium } = require("playwright");

const base = new URL(process.env.LAYOUT_TEST_URL || "http://127.0.0.1:8765");
if (!["localhost", "127.0.0.1"].includes(base.hostname)) throw new Error("Use a loopback fixture server");
const out = process.argv[2];

async function load(page, pathname) {
  const response = await page.goto(new URL(pathname, base).href, {waitUntil: "networkidle"});
  assert.equal(response.status(), 200, pathname);
  await page.evaluate(() => document.fonts.ready);
  assert.equal(await page.locator("img").evaluateAll(images => images.every(i => i.naturalWidth > 0)), true);
}

async function compare(reference, live, selector, name) {
  const a = reference.locator(selector).first();
  const b = live.locator(selector).first();
  const boxA = await a.boundingBox();
  const boxB = await b.boundingBox();
  assert.ok(boxA && boxB, selector);
  const dimensions = box => [box.width, box.height];
  assert.deepEqual(dimensions(boxA), dimensions(boxB), selector + " dimensions");
  const first = await a.screenshot({animations: "disabled"});
  const second = await b.screenshot({animations: "disabled"});
  await fs.writeFile(path.join(out, name + "-reference.png"), first);
  await fs.writeFile(path.join(out, name + "-application.png"), second);
  // The sidebar gradient can round colors differently across page heights.
  const maxDelta = await live.evaluate(async buffers => {
    async function pixels(base64) {
      const bytes = Uint8Array.from(atob(base64), value => value.charCodeAt(0));
      const image = await createImageBitmap(new Blob([bytes], {type: "image/png"}));
      const context = new OffscreenCanvas(image.width, image.height).getContext("2d");
      context.drawImage(image, 0, 0);
      return context.getImageData(0, 0, image.width, image.height).data;
    }
    const [before, after] = await Promise.all(buffers.map(pixels));
    if (before.length !== after.length) return 255;
    let maximum = 0;
    for (let i = 0; i < before.length; i++) maximum = Math.max(maximum, Math.abs(before[i] - after[i]));
    return maximum;
  }, [first.toString("base64"), second.toString("base64")]);
  assert.ok(maxDelta <= 3, selector + " maximum channel difference: " + maxDelta);
}

async function verify(browser, width, height) {
  const context = await browser.newContext({viewport: {width, height}, deviceScaleFactor: 1, reducedMotion: "reduce"});
  const reference = await context.newPage();
  const live = await context.newPage();
  const errors = [];
  live.on("pageerror", error => errors.push(error.message));
  live.on("response", response => { if (response.status() >= 400) errors.push(response.url()); });
  await load(reference, "/_reference/index.html");
  await load(live, "/en/");
  await compare(reference, live, "header .crest", "home-" + width);
  for (const selector of [".hero-photo", ".hero p", ".stats", ".program", ".portrait", ".steps > div",
      ".facility", ".notice", ".event-photo", ".review", ".faq details", ".footer-grid > div"]) {
    const count = await reference.locator(selector).count();
    assert.ok(count > 0, selector);
    assert.equal(await live.locator(selector).count(), count, selector);
  }
  for (const selector of [".hero-photo", ".campus", ".portrait", ".event-photo"]) {
    const original = await reference.locator(selector).first().boundingBox();
    const current = await live.locator(selector).first().boundingBox();
    assert.ok(current && original && Math.abs(current.width - original.width) < 2, selector + " width");
  }
  assert.ok(await live.locator(".login-link").isVisible());
  await live.screenshot({path: path.join(out, "homepage-" + width + ".png"), fullPage: true});
  if (width < 700) {
    const menu = live.locator(".menu-toggle");
    await menu.click();
    assert.equal(await menu.getAttribute("aria-expanded"), "true");
    await live.locator("#nav-links a[href$='#academics']").click();
    assert.equal(await menu.getAttribute("aria-expanded"), "false");
    assert.equal(new URL(live.url()).hash, "#academics");
  }
  await live.locator("a[hreflang=bn]").click();
  assert.equal(await live.locator("html").getAttribute("lang"), "bn");
  assert.equal(await live.getByRole("heading", {name: "নোটিশ বোর্ড"}).count(), 1);
  await load(reference, "/_reference/dashboard.html");
  await load(live, "/_fixture/backoffice/");
  if (width < 700) {
    await reference.locator(".hamb").click();
    await live.locator(".hamb").click();
  }
  await compare(reference, live, ".identity .school-logo", "dashboard-logo-" + width);
  await compare(reference, live, ".identity strong", "dashboard-brand-" + width);
  await live.screenshot({path: path.join(out, "backoffice-" + width + ".png")});
  if (width < 700) {
    await live.keyboard.press("Escape");
  } else {
    await live.locator(".hamb").click();
  }
  assert.equal(await live.locator(".hamb").getAttribute("aria-expanded"), "false");
  await load(live, "/dashboard.html");
  assert.equal(new URL(live.url()).pathname, "/login/");
  for (const route of ["/login/", "/account/claim/", "/account/forgot/"]) {
    await load(live, route);
    const overflow = await live.evaluate(() => document.documentElement.scrollWidth > innerWidth);
    assert.equal(overflow, false, route + " horizontal overflow");
    assert.equal(await live.locator('form[method="post"] input[name="csrfmiddlewaretoken"]').count(), 1);
  }
  await load(live, "/login/");
  await live.screenshot({path: path.join(out, "login-" + width + ".png"), fullPage: true});
  await live.locator('[name="username"]').fill("synthetic-offline");
  await live.locator('[name="password"]').fill("synthetic-test-input-only");
  await live.locator('button[type="submit"]').click();
  await live.locator('[role="alert"]').waitFor();
  assert.equal(await live.locator('[name="password"]').inputValue(), "");
  assert.deepEqual(errors, []);
  await context.close();
}

(async () => {
  if (!out) throw new Error("Pass an evidence directory");
  await fs.mkdir(out, {recursive: true});
  const browser = await chromium.launch();
  try {
    await verify(browser, 1440, 900);
    await verify(browser, 390, 844);
    if (process.env.GITHUB_ACTIONS === "true" || process.env.TEST_LOCAL_DEMO === "1") await require("./online.cjs").checkAdmission(browser);
    console.log("Desktop and mobile layout, branding, navigation and language checks passed.");
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
