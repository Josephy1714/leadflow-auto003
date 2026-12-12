const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const http = require('http');

(async () => {
  const out = path.join(process.cwd(), 'evidence', 'screenshots');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  const html = fs.readFileSync(path.join(process.cwd(), 'index.html'), 'utf8');
  const server = http.createServer((req, res) => {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    res.end(html);
  });
  await new Promise(resolve => server.listen(4173, '127.0.0.1', resolve));
  await page.goto('http://127.0.0.1:4173/index.html', { waitUntil: 'load' });
  const seeded = await page.evaluate(() => state.leads.length);
  console.log('Seeded synthetic leads:', seeded);
  if (seeded !== 4) throw new Error('Expected 4 synthetic demo leads; got ' + seeded);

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
  await new Promise(resolve => server.close(resolve));
})().catch(error => { console.error(error); process.exit(1); });
