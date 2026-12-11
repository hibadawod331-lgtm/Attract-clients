// node shot.js  -> slide_N.png (1080x1350) from carousel.html in this folder
const {chromium} = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1350}});
  await p.goto('file://' + path.resolve(__dirname, 'carousel.html')); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => 0))));
  const s = await p.$$('section.slide');
  for (let i = 0; i < s.length; i++) await s[i].screenshot({path: path.resolve(__dirname, `slide_${i + 1}.png`)});
  console.log(s.length); await b.close();
})();
