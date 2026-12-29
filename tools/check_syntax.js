// Extracts the inline script from index.html and syntax-checks it with node --check.
const fs = require('fs');
const path = require('path');
const os = require('os');
const { execFileSync } = require('child_process');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const m = html.match(/<script>([\s\S]*?)<\/script>/);
if (!m) { console.error('no inline script found'); process.exit(1); }
const out = path.join(os.tmpdir(), 'fm_check.js');
fs.writeFileSync(out, m[1]);
execFileSync(process.execPath, ['--check', out], { stdio: 'inherit' });
console.log('index.html inline script: syntax OK (' + m[1].split('\n').length + ' lines)');
