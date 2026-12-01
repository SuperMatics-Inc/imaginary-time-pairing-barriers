# Readable revision evidence

- **Overview and scope:** The opening now states the finite-system imaginary-time estimates and eight method-specific barriers in plain language. It says these are failures of named proof routes, not physical counterexamples, and that the linear or fixed-log-power pairing ceiling remains open. The results-at-a-glance table retains the paper's status words and points to the detailed results.
- **Organization:** The natural-amplitude slab theorem remains a headline result in the main text. Detailed positive estimates and proofs are grouped in Appendix A; the eight method-specific barriers and proofs in Appendix B; the atomic sideband result and remaining open targets in Appendix C. The route map separates positive inputs, route-specific barriers, and the unresolved step.
- **Figures:** `paper/figures/route-map.tex` is the schematic source; `paper/figures/export-route-map.py` creates the README PNG `paper/figures/route-map.png` (1400 × 731 px). Its claims are sourced to Theorem 1 and Appendices A–C. `paper/figures/conditional-gluing-curve.tex` plots the exact conditional insertion from Eq. (28), with `V=16`, `N_up=N_down=4`, `a=beta*Omega`, `r=rho*sqrt(U*Omega)`, and `rho^2 >= 128a`; the caption identifies the certified `eta=4` spot and explicitly says the curve is not an annealed lattice correlation or measurement. This is a route-specific insertion, not a pairing-ceiling bound.
- **Verbatim check:** Extracted every theorem, lemma, proposition, corollary, and conjecture environment from `origin/main:paper/main.tex` and the readable source; normalized whitespace and `\\label`/reference commands, then compared multisets.

Command (run from the repository root):

```sh
D:/dev/.cache/venvs/paperpipe/Scripts/python.exe - <<'PY'
from pathlib import Path
import re, subprocess, collections
repo=Path('.')
old=subprocess.check_output(['git','show','origin/main:paper/main.tex'],cwd=repo,text=True,encoding='utf-8')
new=(repo/'paper/main.tex').read_text(encoding='utf-8')
envs='theorem|lemma|proposition|corollary|conjecture'
pat=re.compile(r'\\begin\{('+envs+r')\}(?:\[[^\]]*\])?(.*?)\\end\{\1\}',re.S)
def extract(s):
 out=[]
 for env,body in pat.findall(s):
  body=re.sub(r'\\(?:label|ref|eqref|autoref|pageref)\{[^}]*\}','',body)
  body=re.sub(r'\\s+',' ',body).strip()
  out.append((env,body))
 return collections.Counter(out)
a,b=extract(old),extract(new)
print(f'verbatim theorem-like original={sum(a.values())} readable={sum(b.values())} unchanged={sum((a&b).values())} removed={sum((a-b).values())} added={sum((b-a).values())}')
PY
```

Output:

```text
verbatim theorem-like original=15 readable=15 unchanged=15 removed=0 added=0
```

The manuscript's Data availability and certification-scope paragraph and AI-assistance disclosure also compare verbatim against `origin/main`. The original source has no separate funding/acknowledgment or competing-interests sentence.

- **PDF:** 14 pages before; 19 pages after. Local artifact: `_readable/main.pdf`, 216,664 bytes; SHA-256 `8f0bc487fb89063fb269d24838c1dd19e50c06fda0e1f12257cdc2ec97ef5980`.
