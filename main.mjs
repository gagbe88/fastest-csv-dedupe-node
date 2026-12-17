import fs from 'node:fs';
const id = process.argv[2];
const files = id ? [id + '.in'] : fs.readdirSync('/input').filter(f => f.endsWith('.in'));
fs.mkdirSync('/output', {recursive: true});
for (const f of files) {
  const lines = fs.readFileSync('/input/' + f, 'latin1').split('\n');
  if (lines[lines.length - 1] === '') lines.pop();
  const seen = new Set();
  let k = Math.min(1, lines.length);
  // add() returns the set and its size only grows on a first occurrence, which equals k
  for (let i = 1; i < lines.length; i++) {
    const line = lines[i];
    if (seen.add(line).size === k) lines[k++] = line;
  }
  lines.length = k;
  fs.writeFileSync('/output/' + f.slice(0, -3) + '.out', k ? lines.join('\n') + '\n' : '');
}
