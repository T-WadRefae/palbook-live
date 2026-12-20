// HTML → A4 PDF for the unit review sheets, with an overflow check on every page.
// Usage: node export_unit_reviews.mjs [g9-u1-review ...]   (no args = every sheet in public/worksheets/unit-reviews)
// Needs Playwright with Chromium (NODE_PATH=$(npm root -g) if it is installed globally).
import { readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const DIR = join(dirname(fileURLToPath(import.meta.url)), '..', 'public', 'worksheets', 'unit-reviews');
const names = process.argv.slice(2).length
  ? process.argv.slice(2)
  : readdirSync(DIR).filter((f) => f.endsWith('.html')).map((f) => f.replace(/\.html$/, ''));

const browser = await chromium.launch();
const page = await browser.newPage();
let bad = 0;
for (const name of names) {
  await page.goto('file://' + join(DIR, name + '.html'), { waitUntil: 'networkidle' });
  await page.waitForFunction(() => document.body.dataset.paginated === '1');
  const report = await page.evaluate(() =>
    [...document.querySelectorAll('.page')].map((pg, i) => {
      const c = pg.querySelector('.content');
      const foot = c.querySelector('.foot');
      const kids = [...c.children].filter((k) => k !== foot);
      const lastBottom = Math.max(...kids.map((k) => k.getBoundingClientRect().bottom));
      const free = Math.round(foot.getBoundingClientRect().top - lastBottom);
      return { page: i + 1, free, over: c.scrollHeight > c.clientHeight + 1 || free < 0 };
    })
  );
  const over = report.filter((r) => r.over);
  bad += over.length;
  await page.pdf({ path: join(DIR, name + '.pdf'), preferCSSPageSize: true, printBackground: true });
  console.log(name, over.length ? 'OVERFLOW on page ' + over.map((r) => r.page).join(',') : 'ok',
    '| free px per page:', report.map((r) => r.free).join(' '));
}
await browser.close();
process.exit(bad ? 1 : 0);
