// From the repo root: node --test tests/site-ux.test.mjs
// Needs the pinned brand submodule and Playwright with Chromium (npx playwright install chromium).
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { after, before, test } from 'node:test';

const { chromium } = createRequire(import.meta.url)('playwright');
const origin = 'https://voltaria.test';
let browser, output;

before(async () => {
  output = mkdtempSync(join(tmpdir(), 'voltaria-test-'));
  execFileSync('python3', ['-B', 'scripts/build-site.py', '--out', output], { timeout: 10_000 });
  browser = await chromium.launch({ channel: 'chromium', timeout: 10_000 });
});

after(async () => {
  try {
    await browser?.close();
  } finally {
    if (output) rmSync(output, { recursive: true, force: true });
  }
});

async function pageFor(t, options = {}) {
  const context = await browser.newContext(options);
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  t.after(async () => {
    await context.close();
    assert.deepEqual(errors, [], 'the generated page should run without script errors');
  });
  page.setDefaultTimeout(3_000);
  page.setDefaultNavigationTimeout(5_000);
  // Serve the actual generated pages in memory without a server or external requests.
  await context.route('**/*', async route => {
    const url = new URL(route.request().url());
    if (url.origin !== origin) return route.abort();
    const path = url.pathname.endsWith('/') ? url.pathname + 'index.html' : url.pathname;
    await route.fulfill({ path: join(output, path) });
  });
  return page;
}

const skill = page => page.locator('.skill-card[data-skill="sub-cpe"]');
const hash = page => new URL(page.url()).hash;
const state = page => Object.fromEntries(new URLSearchParams(hash(page).slice(1)));

test('a shared search restores its selected area and dialog; closing removes only the skill', async t => {
  const page = await pageFor(t);
  const params = new URLSearchParams({ q: 'código de ponto', area: 'carregamento', skill: 'sub-cpe' });
  await page.goto(origin + '/en/?ref=shared#' + params);
  await page.locator('#skillDialog[open]').waitFor();
  assert.equal(await page.locator('#skillQuery').inputValue(), 'código de ponto');
  assert.equal(await page.locator('#catalogChips [data-cat="carregamento"]').getAttribute('aria-pressed'), 'true');
  assert.equal(await page.locator('#dlgSlug').textContent(), 'sub-cpe');
  assert.ok(await skill(page).isVisible());

  await page.locator('#dlgClose').click();
  await page.waitForFunction(() => !new URLSearchParams(location.hash.slice(1)).has('skill'));
  assert.deepEqual(state(page), { q: 'código de ponto', area: 'carregamento' });
  assert.equal(new URL(page.url()).search, '?ref=shared');
});

test('opening during the search debounce preserves the query through Back and Forward', async t => {
  const page = await pageFor(t);
  await page.clock.install({ time: new Date('2026-07-27T12:00:00Z') });
  await page.goto(origin);
  // Freeze scheduled search writes until after opening the dialog.
  await page.clock.pauseAt(new Date('2026-07-27T12:00:05Z'));
  await page.locator('#skillQuery').fill('sub-cpe');
  assert.equal(hash(page), '');
  await skill(page).locator('.js-skill-open').evaluate(button => button.click());
  assert.deepEqual(state(page), { q: 'sub-cpe', skill: 'sub-cpe' });
  await page.clock.resume();
  await page.goBack();
  await page.locator('#skillDialog[open]').waitFor({ state: 'detached' });
  assert.deepEqual(state(page), { q: 'sub-cpe' });
  assert.equal(await page.locator('#skillQuery').inputValue(), 'sub-cpe');
  await page.goForward();
  await page.locator('#skillDialog[open]').waitFor();
  assert.equal(await page.locator('#dlgSlug').textContent(), 'sub-cpe');
});

test('invalid URL values are harmless, and plain anchors preserve the live catalog filters', async t => {
  const page = await pageFor(t);
  await page.goto(origin + '/#area=unknown&skill=constructor');
  assert.equal(await page.locator('#catalogChips [data-cat="all"]').getAttribute('aria-pressed'), 'true');
  assert.equal(await page.locator('#skillDialog[open]').count(), 0);

  await page.locator('#catalogChips [data-cat="carregamento"]').click();
  await page.locator('#skillQuery').fill('sub-cpe');
  await page.waitForURL('**/#q=sub-cpe&area=carregamento');
  await page.evaluate(() => { location.hash = 'usar'; });
  await page.waitForURL('**/#usar');
  assert.equal(await page.locator('#skillQuery').inputValue(), 'sub-cpe');
  assert.equal(await page.locator('#catalogChips [data-cat="carregamento"]').getAttribute('aria-pressed'), 'true');
  assert.ok(await skill(page).isVisible());

  await page.locator('.back-top a').click();
  await page.waitForURL('**/#conteudo');
  assert.equal(await page.locator('#skillQuery').inputValue(), 'sub-cpe');
  assert.ok(await page.locator('#conteudo').isVisible());
  await page.locator('#catalogReset').click();
  assert.equal(hash(page), '');
  assert.equal(await page.locator('#catalogChips [data-cat="all"]').getAttribute('aria-pressed'), 'true');
});

test('search highlights original spellings and explains clipped, section-only and source-only matches', async t => {
  const page = await pageFor(t, { viewport: { width: 360, height: 760 } });
  await page.goto(origin + '/en/');
  const query = page.locator('#skillQuery');
  const card = skill(page);
  await page.evaluate(() => document.fonts.ready);
  const description = await card.locator('.skill-desc').textContent();

  await query.fill('CODIGO');
  assert.deepEqual(await card.locator('.skill-desc mark').allTextContents(), ['Código']);
  assert.equal(await card.locator('.skill-desc').textContent(), description);

  for (const [text, explanation, mark] of [
    ['telecomandavel', 'In the description:', 'telecomandável'],
    ['confusoes a corrigir', 'In the section:', 'Confusões a corrigir'],
    ['numeracao interna', 'In a source:', 'numeração interna'],
  ]) {
    await query.fill(text);
    assert.ok(await card.isVisible(), text);
    const why = card.locator('.skill-why');
    assert.equal((await why.locator('b').textContent()).trim(), explanation);
    assert.equal(await why.locator('mark').textContent(), mark);
  }

  await query.fill('<mark>no such skill</mark>');
  assert.ok(await page.locator('#catalogEmpty').isVisible());
  assert.equal(await page.locator('#skillsGrid mark, #skillsGrid .skill-why').count(), 0);
  await query.fill('');
  assert.equal(await card.locator('.skill-desc').textContent(), description);
});

test('facts use the reader’s local validity date and filter, count and reveal matching rows', async t => {
  const page = await pageFor(t, { timezoneId: 'America/Los_Angeles' });
  // July 28 in UTC, but still July 27 (the final valid day) for this reader.
  await page.clock.setFixedTime(new Date('2026-07-28T01:00:00Z'));
  await page.goto(origin + '/en/');
  const rows = page.locator('#factList .fact');
  const expiry = page.locator('#factList .fact[data-to="2026-07-27"] .fact-state');
  assert.ok(await expiry.count() > 0);
  assert.ok((await expiry.allTextContents()).every(value => value === 'In force'));
  assert.ok(await rows.first().locator('.is-announced').count());
  assert.equal(await page.locator('#factList [data-from="2026-09-09"] .fact-state').textContent(), 'Not yet in force');
  assert.ok(await page.locator('#factList [data-kind="fiscal"][data-from=""][data-to=""] .fact-state[hidden]').count() > 0);

  const grants = page.locator('#factTools [data-kind="apoio"]');
  await grants.click();
  assert.equal(await grants.getAttribute('aria-pressed'), 'true');
  const visible = page.locator('#factList .fact:not([hidden])');
  const grantRows = page.locator('#factList .fact[data-kind="apoio"]');
  const total = await grantRows.count();
  assert.equal(await visible.count(), 5);
  assert.equal(await page.locator('#factCount').textContent(), `Showing 5 of ${total} facts`);
  assert.equal(await visible.locator('.is-ended').count(), 0);

  const firstUnshown = grantRows.nth(5);
  await page.locator('#factMore').click();
  assert.equal(await visible.count(), total);
  assert.ok(await firstUnshown.evaluate(row => row === document.activeElement));
  assert.ok(await page.locator('#factMore').isHidden());

  const ended = await grantRows.locator('.is-ended').count();
  assert.ok(ended > 0);
  await page.locator('#factHideEnded').check();
  assert.equal(await visible.locator('.is-ended').count(), 0);
  assert.equal(await page.locator('#factCount').textContent(), `Showing ${total - ended} of ${total - ended} facts`);

  await page.clock.setFixedTime(new Date('2026-07-28T08:00:00Z'));
  await page.reload();
  assert.ok((await expiry.allTextContents()).every(value => value === 'Ended'));
  // Newly ended facts must follow undated items even if the builder sorted them earlier.
  const states = await rows.locator('.fact-state').evaluateAll(badges => badges.map(badge => badge.classList.contains('is-ended')));
  assert.deepEqual(states, [...states].sort((a, b) => Number(a) - Number(b)));
});

test('a glossary fragment reveals a hidden term and its link navigates even if copy fails', async t => {
  const page = await pageFor(t);
  await page.addInitScript(() => {
    Object.defineProperty(navigator, 'clipboard', { value: {
      writeText(text) {
        window.copiedText = text;
        return window.rejectCopy ? Promise.reject(new Error('clipboard unavailable')) : Promise.resolve();
      },
    } });
  });
  await page.goto(origin + '/en/glossary/#termo-distico');
  const query = page.locator('#glossQuery');
  const term = page.locator('#termo-distico');
  assert.ok(await term.isVisible());
  await query.fill('no matching glossary term');
  assert.ok(await term.isHidden());
  await page.evaluate(() => { location.hash = 'termo-mobi-e'; });
  await page.locator('#termo-mobi-e').waitFor({ state: 'visible' });
  assert.equal(await query.inputValue(), '');

  const link = term.locator('.g-link');
  const target = 'https://voltaria.ocarroeletrico.com/en/glossary/#termo-distico';
  await link.click();
  await page.waitForURL('**/#termo-distico');
  await page.getByText('Link copied', { exact: true }).waitFor();
  assert.equal(await page.evaluate(() => window.copiedText), target);

  await page.evaluate(() => { window.rejectCopy = true; location.hash = 'termo-mobi-e'; });
  await page.waitForURL('**/#termo-mobi-e');
  await link.click();
  await page.waitForURL('**/#termo-distico');
  await term.locator('.status-msg').filter({ hasText: target }).waitFor();
});
