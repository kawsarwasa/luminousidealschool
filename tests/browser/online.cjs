// Exercise a fresh demo only. PostgreSQL must accept local connections from demo.py.
const assert = require("node:assert/strict");
const { spawn } = require("node:child_process");
const { once } = require("node:events");
const { createInterface } = require("node:readline");
const { setTimeout: delay } = require("node:timers/promises");

async function checkAdmission(browser) {
  const port = 8879;
  const root = "http://127.0.0.1:" + port;
  const server = spawn("python", ["-u", "demo.py", "--port", String(port)], {
    stdio: ["ignore", "pipe", "inherit"],
  });
  const exited = once(server, "exit");
  const lines = createInterface({ input: server.stdout });
  let ready = false;
  let password;
  lines.on("line", line => {
    if (line.startsWith("demo   ")) password = line.slice(7).trim();
    if (line.startsWith("DEMO ONLY | " + root + "/login/")) ready = true;
  });
  const context = await browser.newContext({viewport: {width:390,height:844}});
  try {
    const page = await context.newPage();
    page.setDefaultTimeout(10000);
    for (let attempt = 0; attempt < 120 && server.exitCode === null; attempt++) {
      if (ready) {
        try {
          const response = await page.goto(root + "/");
          if (response.ok()) break;
        } catch { /* The launcher reports the URL just before binding. */ }
      }
      await delay(500);
    }
    assert.ok(ready && server.exitCode === null && page.url() === root + "/", "Demo failed to start");
    assert.ok(password, "Temporary password missing");
    await page.locator(".login-link").click();
    await page.fill("[name=username]", "demo");
    await page.fill("[name=password]", password);
    password = undefined;
    await page.click("form button");
    await page.waitForURL(root + "/dashboard/");
    await page.click(".logout button");
    await page.waitForURL(root + "/login/");
    await page.goto(root + "/");
    await page.locator("#admissions a.btn").click();
    await page.locator("a[href*='/admission/apply/']").click();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth),false);
    for (const [key,value] of Object.entries({
      name_bn:"নমুনা আবেদন", name_en:"Browser Fixture", date_of_birth:"2015-03-02",
      present_address:"নমুনা", guardian_name:"নমুনা অভিভাবক", guardian_phone:"000000000"
    })) await page.locator('[name="'+key+'"]').fill(value);
    await page.selectOption("[name=place]",{index:1});
    await page.check("[name=accept]");
    await page.click("form button");
    const reference = await page.locator("section strong").textContent();
    const secret = await page.locator("code").textContent();
    assert.match(reference,/^ADM-[0-9]+$/);
    assert.ok(secret.length >= 32);
    await page.goto(root + "/admission/track/");
    await page.fill("[name=reference]",reference);
    await page.fill("[name=secret]",secret);
    await page.click("form button");
    await page.locator("[role=status]").waitFor();
    assert.ok(!page.url().includes(secret) && !(await page.content()).includes(secret));
    console.log("Mobile application submission and private status lookup passed.");
  } finally {
    await context.close();
    lines.close();
    if (server.exitCode === null) server.kill("SIGINT");
    await exited;
  }
}

module.exports = {checkAdmission};
