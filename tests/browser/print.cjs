const assert = require("node:assert/strict");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright");

(async () => {
  const dir = path.resolve(process.argv[2]);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(path.join(dir, "proof.html")).href);
    await page.evaluate(() => document.fonts.ready);
    assert.equal(await page.locator("html").getAttribute("lang"), "bn");
    const box = selector => page.locator(selector).boundingBox();
    const numerator = await box("mfrac mn:first-child");
    const denominator = await box("mfrac mn:last-child");
    assert.ok(numerator.y + numerator.height <= denominator.y, "stacked fraction");
    assert.ok((await box("msup mn")).y < (await box("msup mi")).y, "raised exponent");
    await page.pdf({path: path.join(dir, "browser-proof.pdf"), preferCSSPageSize: true, printBackground: true});
    await page.screenshot({path: path.join(dir, "browser-proof.png")});
    console.log("Bengali page and native equation rendered to PDF.");
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
