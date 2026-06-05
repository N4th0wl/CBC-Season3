const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch({args: ['--no-sandbox', '--ignore-certificate-errors']});
  const page = await browser.newPage();
  page.on('request', request => {
    if (request.headers()['next-action']) {
      console.log('Found Action ID:', request.headers()['next-action']);
    }
  });
  // Navigate to the challenge application
  console.log('Navigating to http://northstar-mirror.cbd2026.cloud...');
  await page.goto('https://northstar-mirror.cbd2026.cloud/', { waitUntil: 'networkidle0' });
  await page.type('#name', 'test');
  await page.type('#workEmail', 'test@test.com');
  await page.type('#company', 'test');
  await page.type('#notes', 'test');
  await page.click('button[type="submit"]');
  await new Promise(r => setTimeout(r, 2000));
  await browser.close();
})();
