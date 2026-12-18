import { defineConfig, devices } from '@playwright/test';

// Browser tests. `npm run test` builds nothing itself: it starts the site's preview server
// from the last `npm run build`, then opens pages in a real browser and checks them.
export default defineConfig({
  testDir: './tests',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,
  reporter: 'list',
  use: { baseURL: 'http://localhost:4322' },
  projects: [
    { name: 'desktop', use: { ...devices['Desktop Chrome'] } },
    { name: 'phone', use: { ...devices['Pixel 7'] } },
  ],
  webServer: {
    // --ignore-lock keeps Astro 7 in the foreground even when an AI assistant runs the tests.
    command: 'npx astro preview --port 4322 --ignore-lock',
    url: 'http://localhost:4322',
    reuseExistingServer: !process.env.CI,
  },
});
