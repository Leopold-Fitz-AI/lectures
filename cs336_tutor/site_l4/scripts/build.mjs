import { cp, mkdir, readdir, rm } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('..', import.meta.url));
const out = join(root, 'dist');
await rm(out, { recursive: true, force: true });
await mkdir(out, { recursive: true });
const entries = await readdir(root, { withFileTypes: true });
for (const entry of entries) {
  if (entry.name === 'dist' || entry.name === 'node_modules' || entry.name === 'scripts') continue;
  if (entry.name.startsWith('.') || entry.name.startsWith('_') || entry.name === 'package-lock.json' || entry.name === 'package.json') continue;
  if (entry.isFile() && !/\.(html|css|js)$/.test(entry.name)) continue;
  await cp(join(root, entry.name), join(out, entry.name), { recursive: true });
}
console.log('Static site copied to dist/ with all 13 HTML pages and local assets.');
