# Proof of Idempotent Direct-Summand Cancellation in Dimension Two

**Target:** Ivan Kaygorodov, Abror Khudoyberdiyev & Ramziddin Yusupov, *"Algebras with a multiplicative basis: 2-dimensional algebras, embeddings, and open questions"*, `arXiv:2612.38449v1` (Dec 23, 2026), Open Questions Section (`q:cancel`, `conj:cancel`, `prop:cancel0`).

---

## 1. Theorem Statement

**Theorem.** Let $A$ be a $2$-dimensional (not necessarily associative, commutative, or unital) algebra over $\mathbb{C}$, and let $D = \mathbb{C}e$ be the $1$-dimensional idempotent algebra ($e^2 = e$). If the algebra direct sum $B = A \oplus D$ ($Ae = eA = 0$) admits a multiplicative basis, then $A$ admits a multiplicative basis.

Combined with Proposition `prop:cancel0` of `arXiv:2612.38449v1` (which handles $D = \mathbb{C}e$ with $e^2 = 0$), this completely settles direct-summand cancellation for every $2$-dimensional complex algebra $A$ and every $1$-dimensional complex algebra $D$.

---

## 2. Case Split on the $\mathbb{C}e$-Coordinates (Cases 0, 1, 2, 3)

Let $\{f_1, f_2, f_3\}$ be a multiplicative basis of $B = A \oplus \mathbb{C}e$, so that for every $i, j \in \{1, 2, 3\}$ there exist $\lambda_{ij} \in \mathbb{C}$ (possibly zero) and $\sigma(i, j) \in \{1, 2, 3\}$ with $f_i f_j = \lambda_{ij} f_{\sigma(i, j)}$. Write $f_i = (a_i, c_i e)$ with $a_i \in A$ and $c_i \in \mathbb{C}$. Componentwise multiplication in $A \oplus \mathbb{C}e$ gives

$$a_i a_j = \lambda_{ij} a_{\sigma(i, j)}, \qquad c_i c_j = \lambda_{ij} c_{\sigma(i, j)} \qquad \forall\, i, j \in \{1, 2, 3\}. \tag{1}$$

### Case 0: $c_1 = c_2 = c_3 = 0$
Impossible, since then $f_1, f_2, f_3 \in A \oplus \{0\}$ span a subspace of dimension at most $2 < 3 = \dim B$.

### Case 1: Exactly one $c_i$ is nonzero
Relabelling if necessary, assume $c_1 = c_2 = 0$ and $c_3 \ne 0$. Then $f_1 = (a_1, 0)$ and $f_2 = (a_2, 0)$ are linearly independent elements of $A \oplus \{0\}$, so $\{a_1, a_2\}$ is a basis of $A$. For any $i, j \in \{1, 2\}$, the second equation of (1) gives $\lambda_{ij} c_{\sigma(i, j)} = 0$. If $\lambda_{ij} = 0$, then $a_i a_j = 0 = 0 \cdot a_1$; if $\lambda_{ij} \ne 0$, then $c_{\sigma(i, j)} = 0$, forcing $\sigma(i, j) \in \{1, 2\}$ and $a_i a_j = \lambda_{ij} a_{\sigma(i, j)}$. Hence $\{a_1, a_2\}$ is a multiplicative basis of $A$.

### Case 2: Exactly two $c_i$ are nonzero
Relabelling and rescaling basis vectors if necessary, assume $c_1 = 0$ and $c_2 = c_3 = 1$, so $f_1 = (a_1, 0)$, $f_2 = (a_2, e)$, $f_3 = (a_3, e)$.
- Because $\{f_1, f_2, f_3\}$ is a basis of $A \oplus \mathbb{C}e$, the two vectors $f_1 = (a_1, 0)$ and $f_2 - f_3 = (a_2 - a_3, 0)$ form a basis of $A \oplus \{0\}$; thus $\{a_1, a_2 - a_3\}$ is a basis of $A$. In particular, $a_2 - a_3 \ne 0$.
- For any product involving $f_1$ (namely $f_1^2, f_1 f_2, f_2 f_1, f_1 f_3, f_3 f_1$), the second coordinate is $0$. Hence $\lambda_{ij} c_{\sigma(i, j)} = 0$, so either $\lambda_{ij} = 0$ or $\sigma(i, j) = 1$. In both cases, $a_1^2, a_1 a_j, a_j a_1 \in \mathbb{C} a_1$ for $j \in \{2, 3\}$.
- For any $i, j \in \{2, 3\}$, the second coordinate of $f_i f_j$ is $c_i c_j = 1 \ne 0$, forcing $\lambda_{ij} \ne 0$, $\sigma(i, j) \in \{2, 3\}$, $\lambda_{ij} = 1$, and therefore $a_i a_j = a_{\sigma(i, j)} \in \{a_2, a_3\}$.

Now split on linear independence of $\{a_2, a_3\}$:
- If $a_2, a_3$ are linearly independent, then $\{a_2, a_3\}$ is a basis of $A$ closed under multiplication ($a_i a_j \in \{a_2, a_3\}$), hence a multiplicative basis of $A$.
- If $a_2, a_3$ are linearly dependent, then since $a_2 - a_3 \ne 0$, at least one of $a_2, a_3$ is nonzero. Swapping $f_2 \leftrightarrow f_3$ if necessary, assume $a_2 \ne 0$. Then $a_3 = k a_2$ for some $k \in \mathbb{C} \setminus \{1\}$, so $a_2 - a_3 = (1 - k) a_2$ implies $\{a_1, a_2\}$ is a basis of $A$. Moreover, $a_2^2 \in \{a_2, k a_2\} \subseteq \mathbb{C} a_2$, and we already have $a_1^2, a_1 a_2, a_2 a_1 \in \mathbb{C} a_1$. Thus $\{a_1, a_2\}$ is a multiplicative basis of $A$.

### Case 3: All three $c_i$ are nonzero
Rescale the basis by $g_i := c_i^{-1} f_i = (a_i', e)$ where $a_i' := c_i^{-1} a_i \in A$. Then

$$g_i g_j = \frac{\lambda_{ij} c_{\sigma(i, j)}}{c_i c_j} g_{\sigma(i, j)}.$$

Comparing second coordinates gives $\frac{\lambda_{ij} c_{\sigma(i, j)}}{c_i c_j} = 1$ for **every** $i, j \in \{1, 2, 3\}$. Consequently:
1. $B$ is isomorphic to the **unweighted** magma algebra $\mathbb{C}[S]$ on $S = \{0, 1, 2\}$ with multiplication $g_i g_j = g_{\sigma(i, j)}$; and
2. The projection $\ell : \mathbb{C}[S] \to \mathbb{C}$ onto the $\mathbb{C}e$ summand is the **all-ones character** $\ell(g_0) = \ell(g_1) = \ell(g_2) = 1$, with $A = \ker \ell$ and central idempotent $e = \alpha_0 g_0 + \alpha_1 g_1 + \alpha_2 g_2 \in \mathbb{C}[S]$ satisfying the exact rational linear system

$$\alpha_0 + \alpha_1 + \alpha_2 = 1, \qquad e g_j = e, \qquad g_j e = e \qquad (j = 0, 1, 2). \tag{2}$$

Conversely, any solution $e$ of (2) satisfies $e^2 = e$, $e A = A e = 0$ for $A = \ker \ell$, and $B = A \oplus \mathbb{C}e$, with $a_i' = g_i - e \in A$ satisfying $a_i' a_j' = a_{\sigma(i, j)}'$.

---

## 3. Exhaustive Pure $\mathbb{Q}$ Analysis of Case 3 (All $19{,}683$ Magmas)

Under $S_3$-relabelling of $\{0, 1, 2\}$, Burnside's lemma partitions all $3^9 = 19{,}683$ binary operations $\sigma : \{0, 1, 2\}^2 \to \{0, 1, 2\}$ into exactly

$$\frac{1 \cdot 3^9 + 3 \cdot 3^4 + 2 \cdot 3^3}{6} = \frac{19683 + 243 + 54}{6} = 3330$$

isomorphism classes. Because system (2) is a $7 \times 3$ linear system with rational integer coefficients, we solve (2) **exactly over $\mathbb{Q}$** for all $3{,}330$ canonical representatives (`verify/verify_cancel.py`, runs in $< 0.2$ seconds):

- Exactly **$62$** of the $3{,}330$ magma orbits admit a solution $e$ to (2) (each solution is unique and rational).
- In **$57$** of the $62$ decompositions, two of the projected elements $a_0', a_1', a_2' \in A$ already form a multiplicative basis of $A$ (checked directly over $\mathbb{Q}$).
- The remaining **$5$** decompositions are precisely the **$5$ isomorphism classes of order-3 quasigroups** (Latin squares of order 3), every single one having central idempotent $e = \frac{1}{3}(g_0 + g_1 + g_2)$ and basis $\{b_1, b_2\} = \{a_0', a_1'\}$ of $A = \ker \ell$ (with $a_2' = -b_1 - b_2$).

### Explicit Exact Multiplicative Bases for All 5 Quasigroup Exceptions

In each table below, $\sigma$ is listed row-major $(\sigma(0,0), \sigma(0,1), \sigma(0,2), \sigma(1,0), \dots, \sigma(2,2))$.

1. **Cyclic group $\mathbb{Z}_3$, $\sigma = (0,1,2,1,2,0,2,0,1)$:**
   In $\{b_1, b_2\}$, $b_1^2 = b_1$, $b_1 b_2 = b_2 b_1 = b_2$, $b_2^2 = -b_1 - b_2$.
   Set $X = b_1$, $Y = b_1 + 2 b_2$ ($\det = 2 \ne 0$). Then:
   $$X^2 = X, \qquad XY = YX = Y, \qquad Y^2 = -3X.$$

2. **Quasigroup $\sigma = (0,1,2,2,0,1,1,2,0)$:**
   In $\{b_1, b_2\}$, $b_1^2 = b_1$, $b_1 b_2 = b_2$, $b_2 b_1 = -b_1 - b_2$, $b_2^2 = b_1$.
   Let $\xi = \frac{1 + i\sqrt{3}}{2}$ ($\xi^2 - \xi + 1 = 0$, $2\xi - 1 = i\sqrt{3}$), and set $X = \frac{\xi b_1 + b_2}{2\xi - 1}$, $Y = b_1 - X = \frac{(\xi - 1)b_1 - b_2}{2\xi - 1}$ ($\det = -\frac{1}{2\xi - 1} \ne 0$). Then:
   $$X^2 = 0, \qquad XY = Y, \qquad YX = X, \qquad Y^2 = 0.$$

3. **Opposite quasigroup $\sigma = (0,2,1,1,0,2,2,1,0)$:**
   In $\{b_1, b_2\}$, $b_1^2 = b_1$, $b_1 b_2 = -b_1 - b_2$, $b_2 b_1 = b_2$, $b_2^2 = b_1$.
   With the same $\xi$ and $X = \frac{(\xi - 1)b_1 - b_2}{2\xi - 1}$, $Y = \frac{\xi b_1 + b_2}{2\xi - 1}$ ($\det = \frac{1}{2\xi - 1} \ne 0$), we have:
   $$X^2 = 0, \qquad XY = X, \qquad YX = Y, \qquad Y^2 = 0.$$

4. **Symmetric idempotent-diagonal quasigroup $\sigma = (0,2,1,2,1,0,1,0,2)$:**
   In $\{b_1, b_2\}$, $b_1^2 = b_1$, $b_1 b_2 = b_2 b_1 = -b_1 - b_2$, $b_2^2 = b_2$.
   Set $X = b_1$, $Y = b_1 + 2 b_2$ ($\det = 2 \ne 0$). Then:
   $$X^2 = X, \qquad XY = YX = -Y, \qquad Y^2 = -3X.$$

5. **Non-idempotent symmetric quasigroup $\sigma = (1,0,2,0,2,1,2,1,0)$:**
   In $\{b_1, b_2\}$, $b_1^2 = b_2$, $b_1 b_2 = b_2 b_1 = b_1$, $b_2^2 = -b_1 - b_2$.
   Let $d \in \mathbb{C}$ be any root of the irreducible polynomial $P(d) := 27d^6 + 54d^4 + 27d^2 + 1$, and set
   $$X = (18d^6 + 30d^4 + 11d^2) b_1 + (36d^6 + 69d^4 + 31d^2) b_2, \qquad Y = (9d^5 + 15d^3 + 6d) b_1 + d\, b_2.$$
   Direct polynomial reduction modulo $P(d)$ yields $\det(X, Y) \equiv 6d^3 + 6d \pmod{P(d)}$, which is invertible at every root of $P(d)$ by the exact integer Bézout identity
   $$(-9d^3 - 9d)(6d^3 + 6d) + 2(27d^6 + 54d^4 + 27d^2 + 1) = 2,$$
   and satisfies identically modulo $P(d)$:
   $$X^2 \equiv X, \qquad XY \equiv YX \equiv -Y, \qquad Y^2 \equiv X.$$

Thus in every case $A$ admits a multiplicative basis. $\blacksquare$
