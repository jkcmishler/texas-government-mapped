import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

// The power map page. In a normal build (the live site) it has no unverified facts, so the
// map is replaced by a "no verified facts yet" message. In a draft build it shows the map.
test('power map page loads and passes the accessibility scan', async ({ page }) => {
  await page.goto('/power/');
  await expect(page.locator('h1')).toHaveText('Who runs Texas');
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  expect(results.violations).toEqual([]);
});

test('the map shows a card on hover and on keyboard focus', async ({ page }) => {
  await page.goto('/power/');
  const map = page.locator('.pm');
  test.skip((await map.count()) === 0, 'Normal build: no facts have passed all three checks yet.');

  const card = page.locator('.pm-card');
  await page.locator('.pm-node[data-id="governor"]').hover();
  await expect(card).toBeVisible();
  await expect(card.locator('h3')).toHaveText('Governor of Texas');
  // Every line in the card links to a source passage and an archived copy.
  await expect(card.getByRole('link', { name: 'Go to passage' }).first()).toHaveAttribute('href', /statutes\.capitol\.texas\.gov/);
  await expect(card.getByRole('link', { name: 'Archived copy' }).first()).toHaveAttribute('href', /web\.archive\.org/);

  await page.keyboard.press('Escape');
  await expect(card).toBeHidden();

  await page.locator('.pm-node[data-id="texas-senate"]').focus();
  await expect(card.locator('h3')).toHaveText('Texas Senate');

  // Agencies show their Sunset date, and the card never covers the box it describes.
  const agency = page.locator('.pm-node[data-id="texas-department-of-transportation"]');
  await agency.hover();
  await expect(card.locator('h3')).toHaveText('Texas Department of Transportation');
  await expect(card.getByRole('heading', { name: 'Sunset review' })).toBeVisible();
  const a = (await agency.locator('rect').first().boundingBox())!;
  const c = (await card.boundingBox())!;
  const overlaps = a.x < c.x + c.width && c.x < a.x + a.width && a.y < c.y + c.height && c.y < a.y + a.height;
  expect(overlaps).toBe(false);
});

test('the draft banner appears whenever unverified facts are shown', async ({ page }) => {
  await page.goto('/power/');
  const drafts = await page.getByText('Unverified draft', { exact: false }).count();
  const banner = await page.locator('.draft-banner').count();
  if (drafts > 0) expect(banner).toBe(1);
});
