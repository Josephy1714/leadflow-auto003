const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const out = path.join(process.cwd(), 'evidence', 'screenshots');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  const html = fs.readFileSync(path.join(process.cwd(), 'index.html'), 'utf8');
  await page.setContent(html, { waitUntil: 'load' });
  await page.evaluate(() => { state = { leads: [], logs: [], seen: [], quarantine: [] }; seed.forEach((event) => processEvent(event)); render(); console.log('Seeded synthetic leads:', state.leads.length); });

  const shots = [
    ['overview', 'overview.png'],
    ['queue', 'review-queue.png'],
    ['rules', 'business-rules.png'],
    ['logs', 'execution-logs.png']
  ];
  await page.screenshot({ path: path.join(out, shots[0][1]), fullPage: true });
  for (const [view, file] of shots.slice(1)) {
    await page.click('[data-view="' + view + '"]');
    await page.screenshot({ path: path.join(out, file), fullPage: true });
  }

  await page.click('[data-view="tests"]');
  await page.click('#tests .heading button');
  await page.waitForTimeout(200);
  const status = (await page.locator('#teststatus').innerText()).trim();
  const results = (await page.locator('#testresults').innerText()).trim();
  console.log('Acceptance suite: ' + status);
  console.log(results);
  if (status !== '7/7 passed') throw new Error('Acceptance suite did not pass: ' + status);
  await page.screenshot({ path: path.join(out, 'test-lab-7-of-7.png'), fullPage: true });
  await browser.close();
})().catch(error => { console.error(error); process.exit(1); });
