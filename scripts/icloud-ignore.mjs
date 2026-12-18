// Tells iCloud Drive not to sync big generated folders (installed packages, build output).
// npm replaces a symlinked node_modules with a real folder, so instead we tag the real
// folders with macOS's "ignore" attribute. Runs automatically after `npm install`.
// Does nothing on non-Mac computers (for example, Cloudflare's and GitHub's build servers).
import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';

if (process.platform === 'darwin') {
  for (const folder of ['node_modules', '.astro', 'dist', 'test-results', 'playwright-report', '.wrangler']) {
    if (!existsSync(folder)) continue;
    try {
      execFileSync('xattr', ['-w', 'com.apple.fileprovider.ignore#P', '1', folder]);
    } catch {
      console.warn(`Could not tag ${folder} for iCloud to skip. It may sync to iCloud.`);
    }
  }
}
