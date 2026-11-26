const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'Plugin_Navigator_Full.html'), 'utf8');
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => errors.push(e.message));
vc.on('error', e => errors.push(String(e)));
const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  url: 'http://pn-update.local/',
  pretendToBeVisual: true,
  virtualConsole: vc,
  beforeParse(w) { w.scrollTo = () => {}; }
});
const w = dom.window, d = w.document;
const wait = (n = 0) => new Promise(r => setTimeout(r, n));
function ok(v, m) { if (!v) throw new Error(m); }

function bump(version) {
  const parts = version.split('.').map(Number);
  parts[parts.length - 1] += 1;
  return parts.join('.');
}

async function run() {
  await wait(200);
  const installed = w.PN_CURRENT_VERSION();
  ok(/^\d+\.\d+\.\d+$/.test(installed), 'installed version shape: ' + installed);
  ok(typeof w.PN_UPDATE_STATUS === 'function', 'PN_UPDATE_STATUS exposed');
  ok(typeof w.PN_COMPARE_VERSIONS === 'function', 'PN_COMPARE_VERSIONS exposed');

  // The exact defect: equal versions were reported as "no update" while the
  // shipped manifest still carried the old number. A newer manifest must win.
  ok(w.PN_COMPARE_VERSIONS('3.28.0', '3.28.1') === -1, '3.28.0 < 3.28.1');
  ok(w.PN_UPDATE_STATUS('3.28.1', '3.28.0') === 'available', 'newer manifest is offered');
  ok(w.PN_UPDATE_STATUS('3.28.0', '3.28.1') === 'none', 'older manifest ignored');
  ok(w.PN_UPDATE_STATUS('3.28.1', '3.28.1') === 'none', 'same version is up to date');
  ok(w.PN_UPDATE_STATUS(bump(installed), installed) === 'available', 'next build is offered');
  ok(w.PN_COMPARE_VERSIONS('3.28.10', '3.28.9') === 1, 'numeric, not lexical, comparison');
  ok(w.PN_UPDATE_STATUS('', installed) === 'error', 'empty manifest is an error');

  // Same helper drives the real check, so the About card must agree with it.
  w.eval("state.view='about';render()");
  await wait(60);
  const about = d.querySelector('#content').textContent;
  ok(about.includes('Версия и обновления'), 'about shows version panel');
  ok(about.includes(installed), 'about shows installed version ' + installed);
  ok(d.querySelector('#updateCheck') || d.querySelector('#updateOpenPage'), 'update action present');

  ok(!errors.length, errors.join(' | '));
  console.log(JSON.stringify({ status: 'PASS', version: installed, checks: 10 }));
}

run().catch(e => {
  console.error('FAIL', e.stack || e);
  if (errors.length) console.error(errors);
  process.exitCode = 1;
}).finally(() => setTimeout(() => dom.window.close(), 20));
