#!/usr/bin/env python3
"""Write this contest entry to /output/entry.txt, falling back to output/entry.txt.

The entry is the Node program itself, so the text below is byte for byte main.mjs.
"""

import os

CODE = r'''import fs from 'node:fs';
const id = process.argv[2];
const files = id ? [id + '.in'] : fs.readdirSync('/input').filter(f => f.endsWith('.in'));
fs.mkdirSync('/output', {recursive: true});
for (const f of files) {
  const lines = fs.readFileSync('/input/' + f, 'latin1').split('\n');
  const n = lines.at(-1) === '' ? lines.length - 1 : lines.length;
  const seen = new Set();
  let k = n ? 1 : 0;
  for (let i = 1; i < n; i++) {
    const line = lines[i];
    // add() returns the set: size grows only on a first sight, and that equals k
    if (seen.add(line).size === k) lines[k++] = line;
  }
  lines.length = k;
  if (k) lines[k - 1] += '\n';
  fs.writeFileSync('/output/' + f.slice(0, -3) + '.out', lines.join('\n'));
}
'''


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(CODE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
