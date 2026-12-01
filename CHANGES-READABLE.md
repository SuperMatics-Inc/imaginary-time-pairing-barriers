# Readable revision evidence

- **Review items 1 and 2:** Restored the hypotheses and qualifiers of all fifteen statements and the open target in the results tables. Moved the model conventions ahead of those tables; the abstract defines the reference energy on first use and the text consistently calls `Ω` the phonon energy. The dashed line in the conditional-insertion plot is a reference for the certified spot, not a bound on the curve.
- **Review item 3:** Split the results into five short tables with explanatory prose in the main text. The natural-amplitude slab theorem remains in the main text. Appendix A holds the positive estimates and proofs, Appendix B the eight method-specific barriers and proofs, and Appendix C the atomic sideband result and open targets.
- **Review item 4:** `paper/figures/route-map.tex` maps Theorem 1 and Appendices A through C; the exporter takes an explicit compiled PDF or defaults to `paper/main.pdf`. It uses all five vector frames rather than estimating their positions from a caption line. `paper/figures/conditional-gluing-curve.tex` plots the exact conditional insertion from Eq. (28) of `paper/main.tex`, with `V=16`, `N_up=N_down=4`, `a=beta*Omega`, `r=rho*sqrt(U*Omega)`, and `rho^2 >= 128a`. The insertion is not a measured or annealed lattice correlation.
- **Review item 5:** Replaced en-dash ligatures in editable prose, removed the revision-oriented README paragraph, and handled the two protected proposition text cases at typesetting time without editing the statement source bytes.
- **Review item 6:** Compared complete statement environments with no normalization. Whitespace, optional titles, labels, and reference commands and targets are all retained. Order alone is ignored.

Command (run from the repository root):

```sh
python - <<'PY'
from collections import Counter
from pathlib import Path
import re
import subprocess

root = Path.cwd()
old = subprocess.check_output(['git', '-C', str(root), 'show', 'origin/main:paper/main.tex'])
new = (root / 'paper/main.tex').read_bytes()
names = rb'theorem|lemma|proposition|corollary|conjecture|definition'
environment = re.compile(rb'\\begin\{(' + names + rb')\}.*?\\end\{\1\}', re.S)

def extract(source):
    matches = list(environment.finditer(source))
    assert len(matches) == len(re.findall(rb'\\begin\{(?:' + names + rb')\}', source))
    return Counter(match[0] for match in matches)

a, b = extract(old), extract(new)
print(f'Complete environments: {sum(a.values())} original, {sum(b.values())} revised; '
      f'{sum((a & b).values())} byte-identical')
assert a == b and sum(a.values()) == 15
disclosure = rb'\\section\*\{Data availability and certification scope\}.*?(?=\\bibliographystyle)'
assert re.search(disclosure, old, re.S)[0] == re.search(disclosure, new, re.S)[0]
print('Data availability and AI assistance: byte-identical')
PY
```

Output:

```text
Complete environments: 15 original, 15 revised; 15 byte-identical
Data availability and AI assistance: byte-identical
```

The original source contains one theorem and fourteen propositions, no standalone definition environments, and no separate funding, acknowledgments, or competing-interest text.

## Statement corrections

None. No protected statement was edited.

## Artifact closure

- `paper/main.pdf`: 21 pages (14 at `origin/main`, 19 at the reviewed revision), 223,083 bytes, SHA-256 `09576dcdf9f448eece4e451c5ac272b3588ff037a1849a573555a0d7d31b157c`.
- The different SHAs reported for the unpinned builds did not reflect page-rendering differences. The new build recipe fixes `SOURCE_DATE_EPOCH=1795132800` and uses Tectonic 0.17.0 with `-Z deterministic-mode`. The repository carries both TikZ sources and the bibliography, and `BUILD.md` gives the clean-archive byte comparison.
- The README schematic is 1400 by 843 pixels, exported from the full vector diagram without the caption. The conditional insertion chart is rendered from its tracked TikZ source.
