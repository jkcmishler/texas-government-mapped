import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import config from '../site.config.json' with { type: 'json' };

test('home page loads and shows the site name', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(config.site_name);
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(config.site_name);
});

test('home page has no automatically detectable accessibility problems', async ({ page }) => {
  await page.goto('/');
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  expect(results.violations).toEqual([]);
});
