const { chromium } = require('playwright');
(async () => {
  const [,, html, out, isoFlag] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2196 }, deviceScaleFactor: 1 });
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: 1200, height: 2196 } });
  if (isoFlag) {
    for (const id of ['strip','l1','l2','s1','s2','code','date']) {
      await p.evaluate((id) => { document.querySelectorAll('#bg,.t,#badge').forEach(e => e.style.visibility = (e.id === id) ? 'visible' : 'hidden'); }, id);
      await p.screenshot({ path: out.replace('.png', '_' + id + '.png'), omitBackground: true, clip: { x: 0, y: 0, width: 1200, height: 2196 } });
    }
  }
  await b.close();
})();
