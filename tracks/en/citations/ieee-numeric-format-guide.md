# IEEE / Springer / Nature / ACM Numeric Citation Guide

Use this guide when `lang: "en"` and `citation_style: "ieee_numeric"` (the default for STEM, CS, Engineering, Earth Science, and numeric biomedical/physics venues).

## 1. Core In-Text Citation Rules
- **Sequential numbering by first appearance**: Citations are numbered `[1]`, `[2]`, `[3]` in exact order of first appearance in the main text (excluding abstract unless the target venue permits citations in abstract). Repeated citations reuse their original number.
- **Drafting with stable keys**: During drafting in Markdown, write stable keys `[@key]` and resolve them deterministically with `scripts/cite_number.py --style ieee`; in LaTeX, use `\cite{key}` with BibTeX/biblatex (`IEEEtran`, `splncs04`, `ACM-Reference-Format`, `sn-mathphys-num`).
- **Grouping & punctuation**:
  - IEEE standard: `[1], [2]` or `[1]–[3]` (ranges with en-dash). Place citations **before** sentence punctuation: `...as demonstrated in recent benchmarks [1], [2].`
  - Springer / Nature / ACM numeric: `[1, 2]` or `[1–3]` (Nature superscript `1–3` in final template). Keep one bracket style consistently throughout the draft.
- **Grammatical role**: Treat bracketed numbers as parenthetical tags, not nouns where avoidable (`Prior studies [4] showed...` rather than `[4] showed...`; IEEE permits `As shown in [4], ...`).

## 2. Reference List Formatting Patterns (IEEE Default)
List entries in numerical order `[1]`, `[2]`, ... matching first appearance in text. Use author initials before surname (`A. B. Author`).

### Journal Article
```text
[1] J. Smith, M. Chen, and K. Patel, "Periodic background modeling for sensor anomaly detection," IEEE Trans. Geosci. Remote Sens., vol. 62, no. 4, pp. 1–14, Apr. 2024, doi: 10.1109/TGRS.2024.0000001.
```

### Conference Paper
```text
[2] A. Vaswani et al., "Attention is all you need," in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), Long Beach, CA, USA, Dec. 2017, pp. 5998–6008.
```

### Book / Monograph
```text
[3] I. Goodfellow, Y. Bengio, and A. Courville, Deep Learning. Cambridge, MA, USA: MIT Press, 2016.
```

### Preprint (arXiv)
```text
[4] L. Wang and R. Zhang, "Frequency-aware time series decomposition," arXiv:2403.01234, Mar. 2024.
```
> Cite the peer-reviewed published venue instead of an arXiv preprint whenever a published version exists.

### Dataset / Software Repository
```text
[5] National Seismological Data Center, "Continuous borehole tilt dataset (v2.1)," Zenodo, 2023. [Online]. Available: https://doi.org/10.5281/zenodo.0000000
```

## 3. Venue Quick Overrides
- **ACM (`ACM-Reference-Format`)**: Full first names preferred (`Jane Smith and Ming Chen`), year after authors or at end depending on `.bst`; use BibTeX directly in LaTeX.
- **Springer LNCS (`splncs04`)**: `Surname, I.: Title. Venue Vol(No), pp–pp (Year). https://doi.org/...`
- **Nature Portfolio**: No quotation marks around article titles, bold volume number, abbreviated journal title (`Nature`, `Sci. Rep.`, `Nat. Commun.`), DOI included.

## 4. Hard Checks Before Submission
- Every in-text `[n]` / `\cite{k}` appears in References, and every entry in References is cited at least once.
- First-appearance numbers strictly increase `1, 2, 3, ...` with no skipped or out-of-order first introductions (verified by `scripts/thesis_scan.py --lang en --citation-style ieee_numeric` and `scripts/cite_number.py --check`).
- Never mix `(Author, 2024)` parenthetical author-year citations inside an `ieee_numeric` manuscript; when naming an author in prose, write `Smith et al. [1] proposed...` (not `Smith et al. (2024) [1]` unless the target venue specifically requires it).
- Verify DOI / title / first author against Crossref/OpenAlex/Semantic Scholar via `scripts/verify_literature.py` before final delivery.
