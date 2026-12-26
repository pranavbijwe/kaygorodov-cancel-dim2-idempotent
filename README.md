# Idempotent Direct-Summand Cancellation for Multiplicative Bases in Dimension Two

**Status:** Complete Proof of the Open Idempotent Case ($\dim A = 2$, $D = \mathbb{C}e$, $e^2 = e$) of Conjecture 8 / Question 8  
**Target Problem:** Ivan Kaygorodov, Abror Khudoyberdiyev, and Ramziddin Yusupov, *"Algebras with a multiplicative basis: 2-dimensional algebras, embeddings, and open questions"*, [`arXiv:2612.38449v1`](https://arxiv.org/abs/2612.38449v1) (Dec 23, 2026), Open Questions Section (`prop:cancel0`, `q:cancel`, `conj:cancel`).

---

## Problem Statement & Scope

A finite-dimensional (not necessarily associative, commutative, or unital) complex algebra $B$ admits a **multiplicative basis** (MB) if there exists a basis $\{f_1, \dots, f_N\}$ of $B$ such that every product $f_i f_j = \lambda_{ij} f_{\sigma(i,j)}$ for scalars $\lambda_{ij} \in \mathbb{C}$ (zero allowed) and indices $\sigma(i,j) \in \{1, \dots, N\}$.

**Conjecture 8 (`conj:cancel`, Kaygorodov–Khudoyberdiyev–Yusupov, 2026):** If the algebra direct sum $A \oplus B$ ($AB = BA = 0$) admits a multiplicative basis, then both $A$ and $B$ admit multiplicative bases.

In `arXiv:2612.38449v1`, Proposition `prop:cancel0` settles the 1-dimensional nilpotent summand $D = \mathbb{C}e$ ($e^2 = 0$) for $\dim A \le 2$ (and whenever $A^2 = A$), while explicitly noting that the **idempotent summand $D = \mathbb{C}e$ ($e^2 = e$)** remains open even for $\dim A = 2$.

---

## Main Result

**Theorem (Complete 1-Dimensional Cancellation in Dimension Two).** Let $A$ be any $2$-dimensional complex algebra and $D = \mathbb{C}e$ with $e^2 = e$ ($Ae = eA = 0$). If the direct sum $A \oplus D$ admits a multiplicative basis, then $A$ admits a multiplicative basis.

Combined with Proposition `prop:cancel0` ($e^2 = 0$), this completely resolves direct-summand cancellation for **every $2$-dimensional complex algebra $A$ and every $1$-dimensional complex algebra $D$**.

Honest scope note: Conjecture 8 remains open for $\dim A \ge 3$ and for higher-dimensional complementary summands $\dim B \ge 2$.

### Key Proof Idea

Write a multiplicative basis of $B = A \oplus \mathbb{C}e$ as $f_i = (a_i, c_i e)$ ($i = 1, 2, 3$) with $f_i f_j = \lambda_{ij} f_{\sigma(i,j)}$, so $a_i a_j = \lambda_{ij} a_{\sigma(i,j)}$ and $c_i c_j = \lambda_{ij} c_{\sigma(i,j)}$:

1. **At most $2$ nonzero $c_i$ (Cases 0–2):** Elementary linear algebra directly extracts a multiplicative basis of $A$ with no enumeration.
2. **All $3$ coordinates $c_i \ne 0$ (Case 3 — Pure $\mathbb{Q}$ 5-Quasigroup Reduction):** Rescaling $g_i = c_i^{-1} f_i = (c_i^{-1} a_i, e)$ forces $\lambda_{ij} = 1$ for all $i, j$ simultaneously (eliminating all 9 continuous scalar parameters!) AND fixes the projection character $\ell(g_1) = \ell(g_2) = \ell(g_3) = 1$. Thus $B$ is isomorphic to an **unweighted** $3$-element magma algebra $\mathbb{C}[S]$ admitting a central idempotent $e \in \mathbb{C}[S]$ with $\ell(e) = 1$ and $e g_j = g_j e = e$.
3. **Exhaustive Exact Check Over All $3^9 = 19{,}683$ Magmas ($3{,}330$ $S_3$-Orbits):** Solving the exact linear system over $\mathbb{Q}$ for $\ell = (1, 1, 1)$ across all $3{,}330$ isomorphism classes yields exactly **62** decompositions:
   - **57** immediately admit a multiplicative basis from two of the projected generators $a_i = g_i - e$;
   - Only **5** require a basis change — precisely the **5 isomorphism classes of order-3 quasigroups** (Latin squares of order 3, each with $e = \frac{1}{3}(g_1 + g_2 + g_3)$ ), all 5 of which admit explicit exact multiplicative bases over $\mathbb{C}$ (including the degree-6 algebraic basis modulo the irreducible polynomial $P(d) = 27d^6 + 54d^4 + 27d^2 + 1$, certified via the exact Bézout identity $(-9d^3 - 9d)(6d^3 + 6d) + 2 P(d) = 2$).

---

## Verification & Formalization Artifacts

| File | Description |
| :--- | :--- |
| [`PROOF.md`](PROOF.md) | Complete self-contained mathematical proof (Cases 0–3, pure $\mathbb{Q}$ reduction, and explicit exact tables and basis-change formulas for all 5 quasigroup exceptions). |
| [`lean/KaygorodovCancelDim2.lean`](lean/KaygorodovCancelDim2.lean) | Standalone zero-Mathlib **Lean 4.37.1** algebraic certificate file (`set_option autoImplicit false`, `0` sorrys, `0` custom axioms, `0` warnings, 8 theorems) verifying the Burnside orbit count $3330$ and exact multiplicative-basis closure + invertibility (including the Bézout identity over $`\mathbb{Z}[d]/(P(d))`$) for all 5 exceptional order-3 quasigroups, with concrete inhabiting `example`s of `isMB2`. |
| [`verify/verify_cancel.py`](verify/verify_cancel.py) | Pure Python standard-library exact rational verifier (zero external dependencies): exhaustively partitions all $19{,}683$ magmas into $3{,}330$ $S_3$-orbits, solves all $3{,}330$ exact $\mathbb{Q}$ linear systems for $\ell = (1, 1, 1)$ (`62` decompositions: `57` immediate + `5` quasigroups), checks all 5 explicit algebraic bases in exact field arithmetic, and runs 5 Red-Beam planted-error calibration tests. |
| [`verify/replay.sh`](verify/replay.sh) | One-command end-to-end deterministic replay script. |

### Scope of Lean 4 Formalization

- **Formally kernel-checked in Lean 4 (`lean/KaygorodovCancelDim2.lean`, zero Mathlib, 8 theorems + 3 `example`s):** Verifies the Burnside orbit-count arithmetic `(1 * 3^9 + 3 * 3^4 + 2 * 3^3) / 6 = 3330` (`burnside_magma3_orbits`), defines 2-dimensional algebras `Alg2 R` and the multiplicative-basis predicate `isMB2`, and kernel-checks exact multiplicative-basis closure and non-zero determinant / invertibility for all 5 exceptional order-3 quasigroup quotient algebras: `quasigroup1_Z3_MB` and `quasigroup4_3269_MB` over $\mathbb{Z}$, `twoXiSubOne_sq`, `quasigroup2_3007_MB`, and `quasigroup3_2677_MB` over the Eisenstein ring `ZXi` ($`\mathbb{Z}[\xi]/(\xi^2 - \xi + 1)`$), and `quasigroup5_2653_bezout_invertible` + `quasigroup5_2653_MB` modulo $`P(d) = 27d^6 + 54d^4 + 27d^2 + 1`$ via exact integer polynomial pseudo-division and the Bézout identity $`(-9d^3 - 9d)(6d^3 + 6d) + 2P(d) = 2`$.
- **Proved in prose / verified computationally outside Lean 4:** Complex vector spaces, general algebra direct sums $A \oplus \mathbb{C}e$, the linear-algebraic elimination of Cases 0–2, the Case 3 rescaling reduction to unweighted 3-element magma algebras with $\ell = (1,1,1)$, and the identification of the 5 quasigroup quotients with `algZ3`, `alg3007`, `alg2677`, `alg3269`, `alg2653` are **not** formalized inside Lean 4 and are proved in prose in `PROOF.md`. The exhaustive $S_3$-orbit enumeration of all $19{,}683$ magmas into $3{,}330$ classes, the exact $\mathbb{Q}$-linear system solve finding all 62 decompositions (57 immediate + 5 quasigroups), and the 5 Red-Beam controls run outside Lean 4 in `verify/verify_cancel.py`.

### Quick Replay

```bash
bash verify/replay.sh
```

---

## Author & AI Assistance Disclosure

- **Author:** Pranav Bijwe
- **AI Assistance:** This proof, Lean 4 algebraic certificates, and exact verification suite were developed by Pranav Bijwe using AI research and verification agents (**Gemini 4 Neon** and **DeepSeek**). The 5 exceptional quasigroup multiplicative-basis certificates and Burnside count are kernel-checked in Lean 4.37.1, and the exhaustive 3,330-orbit enumeration, exact rational linear systems, and Red-Beam controls are verified in pure-Python exact arithmetic.

## License

MIT License — see [`LICENSE`](LICENSE).
