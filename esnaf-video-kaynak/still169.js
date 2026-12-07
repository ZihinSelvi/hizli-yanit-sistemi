const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const times = process.argv.slice(2).map(Number);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.join(__dirname, 'video169.html'));
  await p.evaluate(() => document.fonts.ready);
  for (const t of times) {
    await p.evaluate(t => window.seek(t), t);
    await p.screenshot({ path: path.join(__dirname, 'st', `t${String(t).padStart(5, '0')}.png`) });
  }
  console.log('errors:', errs.length ? errs : 'none');
  await b.close();
})();
