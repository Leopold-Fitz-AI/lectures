import { chromium } from 'playwright';
import { mkdir, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const base = 'http://127.0.0.1:7100';
const shots = '/Users/leopoldfitz/Documents/GitHub/lectures/.screenshots/l4';
await mkdir(shots, { recursive: true });
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--disable-dev-shm-usage'] });
const context = await browser.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 1 });
const page = await context.newPage();
const errors = []; const results = [];
const pages = ['index.html', ...Array.from({length:12},(_,i)=>`module_${String(i+1).padStart(2,'0')}.html`)];
function watch(p, label) {
  p.on('pageerror', e => errors.push(`${label} pageerror: ${e.message}`));
  p.on('console', m => { if (m.type() === 'error') errors.push(`${label} console: ${m.text()}`); });
  p.on('response', r => { if (r.status() >= 400) errors.push(`${label} HTTP ${r.status()}: ${r.url()}`); });
}
watch(page, 'desktop');
async function load(p, file) {
  await p.goto(`${base}/${file}`, { waitUntil: 'networkidle' });
  await p.evaluate(async () => { if (window.MathJax?.startup?.promise) await window.MathJax.startup.promise; });
  await p.waitForTimeout(80);
}
for (const file of pages) {
  await load(page, file);
  const data = await page.evaluate(() => ({
    title: document.title,
    formulas: document.querySelectorAll('mjx-container').length,
    mathErrors: document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
    overflow: document.documentElement.scrollWidth - innerWidth,
    h1: document.querySelector('h1')?.textContent.trim(),
    labs: [...document.querySelectorAll('[data-lab]')].map(x => x.dataset.lab),
    navCloseDisplay: getComputedStyle(document.querySelector('.nav-close')).display,
    menuButtonDisplay: getComputedStyle(document.querySelector('.menu-button')).display,
  }));
  if (data.navCloseDisplay !== 'none' || data.menuButtonDisplay !== 'none') errors.push(`${file}: desktop navigation controls should be hidden`);
  if (data.mathErrors) errors.push(`${file}: ${data.mathErrors} MathJax errors`);
  if (data.overflow > 1) errors.push(`${file}: desktop horizontal overflow ${data.overflow}`);
  if (file !== 'index.html' && data.formulas < 5) errors.push(`${file}: suspicious formula count ${data.formulas}`);
  await page.screenshot({ path: join(shots, `desktop-${file.replace('.html','')}.jpg`), type: 'jpeg', quality: 72 });
  results.push({ viewport: 'desktop', file, ...data });
}
// Main CTA and in-page anchor.
await load(page, 'index.html');
await page.locator('.hero-actions .primary').click(); await page.waitForLoadState('networkidle');
if (!page.url().endsWith('module_01.html')) errors.push('Main CTA did not open module 01');
await load(page, 'index.html'); await page.locator('a[href="#roadmap"]').first().click();
if (!page.url().endsWith('#roadmap')) errors.push('Roadmap anchor did not navigate');
// Quiz controls and persistent completion.
await load(page, 'module_01.html');
await page.locator('[data-quiz-expand]').click();
if (await page.locator('.quiz details:not([open])').count()) errors.push('Quiz expand failed');
await page.locator('[data-quiz-collapse]').click();
if (await page.locator('.quiz details[open]').count()) errors.push('Quiz collapse failed');
await page.locator('[data-complete="01"]').click();
await load(page, 'index.html');
const progress = await page.locator('[data-progress-count]').first().textContent();
if (!progress.includes('1 / 12')) errors.push(`Progress persistence failed: ${progress}`);
page.once('dialog', d => d.accept()); await page.locator('[data-reset-progress]').click();
if (!(await page.locator('[data-progress-count]').first().textContent()).includes('0 / 12')) errors.push('Progress reset failed');
// Every interactive lab: change first input and reset.
const labExpect = {
  'attention-cost': ['module_01.html','4,294,967,296'],
  'hybrid-cost': ['module_02.html','15.23%'],
  'moe-budget': ['module_04.html','544'],
  'routing': ['module_05.html','E1, E3'],
  'balance': ['module_07.html','1.15'],
  'capacity': ['module_08.html','1'],
  'cache': ['module_11.html','68.625 KiB']
};
for (const [lab, [file, expected]] of Object.entries(labExpect)) {
  await load(page, file);
  const node = page.locator(`[data-lab="${lab}"]`);
  const text = await node.textContent();
  if (!text.includes(expected)) errors.push(`${lab}: default output missing ${expected}; got ${text.slice(0,400)}`);
  const first = node.locator('input').first();
  const old = await node.locator('.lab-output').textContent();
  await first.evaluate(el => { el.value = el.type === 'range' ? String(Math.min(Number(el.max), Number(el.value) + 2 * Number(el.step || 1))) : String(Number(el.value) + 1); el.dispatchEvent(new Event('input',{bubbles:true})); });
  const changed = await node.locator('.lab-output').textContent();
  if (old === changed) errors.push(`${lab}: input did not change output`);
  await node.locator('button').filter({hasText:'恢复默认值'}).click();
  const restored = await node.locator('.lab-output').textContent();
  if (old !== restored) errors.push(`${lab}: reset did not restore output`);
  if (['attention-cost','routing','balance','cache'].includes(lab)) {
    await node.scrollIntoViewIfNeeded(); await page.screenshot({path:join(shots,`lab-${lab}.jpg`),type:'jpeg',quality:75});
  }
  results.push({ lab, file, expected, interaction: 'changed and reset' });
}
// Previous/next navigation chain spot check.
await load(page,'module_01.html'); await page.locator('.nav-footer a.next').click(); await page.waitForLoadState('networkidle');
if (!page.url().endsWith('module_02.html')) errors.push('Next navigation failed');
await page.locator('.nav-footer a').first().click(); await page.waitForLoadState('networkidle');
if (!page.url().endsWith('module_01.html')) errors.push('Previous navigation failed');
// Mobile: all routes, menu, no document overflow.
await page.setViewportSize({width:375,height:812});
for (const file of pages) {
  await load(page,file);
  const mobileState = await page.evaluate(() => ({
    overflow: document.documentElement.scrollWidth - innerWidth,
    navCloseDisplay: getComputedStyle(document.querySelector('.nav-close')).display,
    menuButtonDisplay: getComputedStyle(document.querySelector('.menu-button')).display,
  }));
  const { overflow } = mobileState;
  if (overflow > 1) errors.push(`${file}: mobile horizontal overflow ${overflow}`);
  if (!['inline-flex', 'flex'].includes(mobileState.navCloseDisplay) || !['inline-flex', 'flex'].includes(mobileState.menuButtonDisplay)) errors.push(`${file}: mobile navigation controls should be visible`);
  await page.screenshot({path:join(shots,`mobile-${file.replace('.html','')}.jpg`),type:'jpeg',quality:70});
  results.push({viewport:'mobile',file,overflow});
}
await load(page,'index.html');
await page.locator('.menu-button').click();
if (await page.locator('.sidebar.open').count() !== 1) errors.push('Mobile menu did not open');
await page.keyboard.press('Escape');
if (await page.locator('.sidebar.open').count()) errors.push('Mobile menu Escape did not close');
await page.locator('.menu-button').click(); await page.locator('.nav-backdrop').click({position:{x:370,y:400}}).catch(async()=>{await page.locator('.nav-close').click();});
if (await page.locator('.sidebar.open').count()) errors.push('Mobile menu backdrop did not close');
// Intermediate widths.
for (const width of [768,1024]) {
  await page.setViewportSize({width,height:900}); await load(page,'module_05.html');
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth-innerWidth);
  if (overflow > 1) errors.push(`module_05: ${width}px horizontal overflow ${overflow}`);
  await page.screenshot({path:join(shots,`width-${width}.jpg`),type:'jpeg',quality:72});
}
await writeFile(join(shots,'results.json'),JSON.stringify({results,errors},null,2));
await browser.close();
console.log(JSON.stringify({checkedPages:pages.length*2,labs:Object.keys(labExpect).length,errors},null,2));
if (errors.length) process.exit(1);
