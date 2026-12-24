/** Node verification of the production loader against isolated preview files.
 * Simulated fetch transport, real UTF-8 decoding and Web Crypto; not browser QA.
 */
import { readFile, writeFile } from 'node:fs/promises';
import { resolve, dirname, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '../..');
const base = resolve(root, '../reference_packages/validation/DEV07_08_20261221/fe-preview');
const run = resolve(process.argv[2] || '');
assert.equal(dirname(run), base, 'Use an isolated preview run directory');
const source = await readFile(resolve(root, 'frontend/js/data-loader.js'));
const { loadSynthetic, validateManifest, validatePayload } = await import('data:text/javascript;base64,' + source.toString('base64'));
const origin = 'http://127.0.0.1:8080';
globalThis.window = { isSecureContext: true };
let requests = [];
globalThis.fetch = async (url, options) => {
  assert.equal(url.origin, origin);
  assert.equal(options.cache, 'no-store');
  assert.equal(options.redirect, 'error');
  requests.push(url.pathname);
  const site = resolve(run, 'site');
  const path = resolve(site, '.' + decodeURIComponent(url.pathname));
  const rel = relative(site, path);
  assert.ok(rel && !rel.startsWith('..' + sep) && rel !== '..');
  try {
    const bytes = await readFile(path);
    return { ok: true, status: 200, url: url.href, arrayBuffer: async () => bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength) };
  } catch (err) {
    if (err.code !== 'ENOENT') throw err;
    return { ok: false, status: 404, url: url.href };
  }
};
const scenario = (name = '') => {
  globalThis.location = new URL(origin + '/' + (name ? 'test-scenarios/' + name + '/' : ''));
  requests = [];
};
const results = [];
const check = async (name, fn) => {
  try { await fn(); results.push({ name, status: 'PASS' }); }
  catch (err) { results.push({ name, status: 'FAIL', detail: String(err) }); }
};
scenario();
const manifest = JSON.parse(await readFile(resolve(run, 'site/data/manifest.json'), 'utf8'));
const fixture = JSON.parse(await readFile(resolve(run, 'site/data', manifest.chart_data_path), 'utf8'));
const modelSource = await readFile(resolve(root, 'frontend/js/chart-model.js'));
const { DEFAULT_RANGE, filterChartRows, pointLabel } = await import('data:text/javascript;base64,' + modelSource.toString('base64'));
await check('Valid manifest, exact bytes SHA256 and 10 rows, zero retained, 2026 partial', async () => {
  const result = await loadSynthetic();
  assert.equal(result.digest, manifest.chart_data_sha256);
  assert.equal(result.rows.length, 10);
  assert.equal(result.rows.find(r => r.year === 2019).candidate_count, 0);
  assert.equal(result.rows.find(r => r.year === 2026).partial_year, true);
  assert.equal(requests.length, 2);
});
await check('Chart model: full range 10 rows and filter/reset, zero day, reversed empty range', () => {
  const rows = validatePayload(fixture, manifest);
  assert.equal(filterChartRows(rows, DEFAULT_RANGE).length,10);
  const zero = filterChartRows(rows, {start:2019,end:2019});
  assert.equal(zero.length,1);
  assert.equal(zero[0].candidate_count,0);
  assert.match(pointLabel(zero[0]), /0건/);
  const partial = filterChartRows(rows, {start:2026,end:2026});
  assert.equal(partial.length,1);
  assert.match(pointLabel(partial[0]), /부분연도/);
  assert.equal(filterChartRows(rows, {start:2026,end:2019}).length,0);
  assert.equal(filterChartRows(rows, DEFAULT_RANGE).length,10);
});
await check('Successful browser-loader model consumes the exact preview values', async () => {
  scenario();
  const loaded = await loadSynthetic();
  assert.deepEqual(loaded.rows, validatePayload(fixture,manifest));
});
for (const name of ['hash', 'missing', 'path', 'scope', 'schema', 'malformed']) {
  await check('Negative preview: ' + name, async () => {
    scenario(name);
    await assert.rejects(loadSynthetic());
    if (name === 'path' || name === 'scope') assert.equal(requests.length, 1);
  });
}
for (const value of [null, false, '0', -1, 1.5]) {
  await check('Reject invalid count ' + String(value), () => {
    const p = structuredClone(fixture); p.charts.release_candidates[2].candidate_count = value;
    assert.throws(() => validatePayload(p, manifest));
  });
}
await check('Reject duplicate year', () => {
  const p = structuredClone(fixture); p.charts.release_candidates[2].year = 2017;
  assert.throws(() => validatePayload(p, manifest));
});
await check('Reject full-year label on 2026', () => {
  const p = structuredClone(fixture); p.charts.release_candidates[9].partial_year = false;
  assert.throws(() => validatePayload(p, manifest));
});
await check('Reject publication approval on synthetic manifest', () => {
  assert.throws(() => validateManifest({...manifest, publication_approved: true}));
});
const report = {type: 'Node production-loader regression; simulated filesystem transport, real SHA-256; NOT browser QA', passed: results.filter(r=>r.status==='PASS').length, failed: results.filter(r=>r.status==='FAIL').length, results};
await writeFile(resolve(run, 'evidence/contract-results.json'), JSON.stringify(report, null, 2), { flag: 'wx' });
console.log(JSON.stringify(report, null, 2));
if (report.failed) process.exitCode = 1;
