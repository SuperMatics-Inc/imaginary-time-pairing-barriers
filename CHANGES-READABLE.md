# Readable revision evidence

- **Round-three review, item 1:** Table 4, the prose immediately before Proposition 13, and the README state that $a=\beta\Omega$, $\rho$, and $U$ are fixed and positive as $\Omega\downarrow0$. The slab condition $\rho^2\ge128a$ alone does not imply the growth asserted in that limit.
- **Round-three review, item 2:** The gluing, palindromic Wick, and instantaneous tracking examples state $\mu=0$ (unit fugacity) where their exact grand-canonical weights, contractions, or occupations use it. The balanced-sector formula, both figure sources, and the certified spot are unchanged.
- **Round-two review, item 1:** The abstract identifies the square-root scale as a temperature threshold above which algebraic electronic pair correlations are excluded. It states the source-free excursion cutoff and slab width at fixed relaxation energy, not a bound on the size of a pair correlation.
- **Round-two review, item 2:** The results tables now specify fixed `ρ` and `βΩ` in the mirrored growth limit, the balanced canonical sector for spatial reflection, the centered oscillator Hamiltonian and distinct-orbital covariance for Wick averaging, and the uniform number-coupled coordinate and projected site observable for the absolute moment. The open-target row spells out both `CΩ` and `CΩ log^p(1/Ω)` for fixed `p ≥ 0`.
- **Round-two review, item 3:** The abstract defines the pairing temperature, oscillator coupling, stiffness, and mass; the prose defines the oscillator count before the slab theorem. `paper/figures/conditional-gluing-curve.tex` plots the exact conditional transfer of an onsite pair between the driven bond's two sites at times `0` and `β/2`, from Eq. (28) of `paper/main.tex`. The setup remains `V=16`, `N_up=N_down=4`, `a=beta*Omega`, `r=rho*sqrt(U*Omega)`, and `rho^2 >= 128a`. The curve and conservative certified spot label `>100` are unchanged. The insertion is not a measured or annealed lattice correlation.
- **Round-two review, item 4:** The amended campaign contract requires the PDF to stay tracked at `paper/main.pdf`, so the request to untrack it does not apply. The README links both the tracked PDF and the CI workflow for fresh builds. The route-map exporter defaults to the local build under `_readable/build/` and still accepts an explicit PDF. `BUILD.md` documents the clean-archive byte comparison.
- The main text retains the natural-amplitude slab theorem and five results tables. Appendix A holds the positive estimates and proofs, Appendix B the eight method-specific barriers and proofs, and Appendix C the atomic sideband result and open targets. `paper/figures/route-map.tex` maps Theorem 1 and Appendices A through C; it plots no data.
- The verbatim check compares complete statement environments with no normalization. Whitespace, optional titles, labels, and reference commands and targets are retained. Order alone is ignored.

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

- `paper/main.pdf`: 21 pages (14 at `origin/main`, 21 at the round-three review), 224,954 bytes, SHA-256 `a60cb1547096979664fb1b1f501ddcb94fc6d12968c779e40f0e0a68b735a39a`.
- The build uses Tectonic 0.17.0 with `SOURCE_DATE_EPOCH=1795132800` and `-Z deterministic-mode`. The repository carries both TikZ sources and the bibliography.
- All 21 pages were rendered at 2x and visually checked. Only pages 7, 8, 16, and 19 changed relative to the round-three review. The figures on pages 2 and 9 are pixel-identical to that build; the exhibits stay in the main text with their introductions.
- The README schematic is 1400 by 844 pixels, exported from the full vector diagram without the caption. The conditional insertion chart is rendered from its tracked TikZ source.
