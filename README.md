# Explicit Bilinear Multiplication Tensors for Truncated, Cyclic, Negacyclic, and Primary Jet Algebras over $\mathbb{F}_2$, $\mathbb{F}_3$, and $\mathbb{F}_5$ (Wave 2)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25143748.svg)](https://doi.org/10.5281/zenodo.25143748)

This release provides **31 explicitly verified bilinear multiplication tensors** (14 over $\mathbb{F}_2$, 11 over $\mathbb{F}_3$, and 6 over $\mathbb{F}_5$) for truncated polynomial algebras $\mathrm{T}_n = \mathbb{F}_q[x]/(x^n)$, primary finite-field jet rings $\mathbb{F}_{q^m}[t]/(t^e) \cong \mathbb{F}_q[x]/(p(x)^e)$, and their characteristic-$q$ cyclic ($\mathrm{C}_N$) and negacyclic ($\mathrm{C}_N^-$) quotient algebras.

### Key Results

1. **Binary Truncated Family ($\mathrm{T}_{12} \dots \mathrm{T}_{24}$) and Cyclic $\mathrm{C}_{16}$ over $\mathbb{F}_2$:**
   Directly extending the CRT–boundary-jet construction that established $\mathbf{R}_{\mathbb{F}_2}(\mathrm{T}_{11}) \le 35$ (VerifyHash Release 134, improving the previously published upper bound of $36$ in [CO11, Wan26]), we provide explicit verified decompositions for all 13 truncated algebras $\mathrm{T}_{12}$ through $\mathrm{T}_{24}$ — realizing ranks **$39, 44, 48, 53, 57, 62, 66, 72, 77, 81, 87, 92, 96$** — together with the isomorphic cyclic algebra $\mathrm{C}_{16} = \mathbb{F}_2[x]/(x^{16} - 1) = (x + 1)^{16} \cong \mathrm{T}_{16}$ at rank **$57$**.
2. **Ternary Primary Jet Rings, Genus-2 Hyperelliptic Riemann–Roch Realizations, and Symmetric CRT Corollaries over $\mathbb{F}_3$:**
   - **Rank-8 primary jet ring $\mathbb{F}_9[t]/(t^2)$:** $\mathbf{R}_{\mathbb{F}_3}\bigl(\mathbb{F}_9[t]/(t^2)\bigr) \le \mathbf{8}$, strictly improving both the compositional product bound $3 \times 3 = 9$ and the full-product bound $\mathbf{R}_{\mathbb{F}_3}(\mathrm{P}_4) = 9$ [Wan26] by $-1$, and matching the rank-$8$ benchmark of $\mathrm{T}_4$ over $\mathbb{F}_3$.
   - **Genus-2 hyperelliptic curve $X_{6,7}/\mathbb{F}_3 : y^2 = x^6 + 2x^4 + x^3 + 2x^2 + 1$ ($N_1 = 6$, $N_2 = 7$):** Using the sharp non-special degree-$1$ divisor evaluation degree $\deg(S) = 2d + 1$, we construct explicit **symmetric ($U = V$)** tensors realizing $\mathbf{R}_{\mathbb{F}_3}^{\mathrm{sym}}(\mathbb{F}_{27}[t]/(t^3)) \le \mathbf{26}$ (strictly beating $\mathbb{P}^1/\mathbb{F}_3$ and genus-$1$ $E_6/\mathbb{F}_3$ at $27$ by $-1$ and compositional $6 \times 5 = 30$ by $-4$) and $\mathbf{R}_{\mathbb{F}_3}^{\mathrm{sym}}(\mathbb{F}_{243}[t]/(t^2)) \le \mathbf{29}$ (strictly beating $\mathbb{P}^1/\mathbb{F}_3$ and genus-$1$ $E_6/\mathbb{F}_3$ at $31$ by $-2$ and compositional $12 \times 3 = 36$ by $-7$).
   - **Elliptic-curve and quadratic-tower symmetric jet rings and cyclic/negacyclic CRT corollaries:** Explicit symmetric tensors for $\mathbb{F}_{27}[t]/(t^2)$ (rank **$15$** via $E_6/\mathbb{F}_3 : y^2 = x^3 + x^2 + 1$, vs. compositional $18$), $\mathbb{F}_{81}[t]/(t^2)$ (rank **$21$** via $\mathbb{P}^1/\mathbb{F}_9$ tower, vs. direct compositional $27$ and $\mathbb{P}^1/\mathbb{F}_3$ at $23$), $\mathbb{F}_{81}[t]/(t^3)$ (rank **$36$** via $\mathbb{P}^1/\mathbb{F}_9$ tower, vs. direct compositional $45$ and $\mathbb{P}^1/\mathbb{F}_3$ at $39$), yielding explicit symmetric CRT tensors for $\mathrm{C}_{12}^-$ (rank **$28$** vs. compositional $30$), $\mathrm{C}_{15}$ and $\mathrm{C}_{15}^-$ (rank **$41$** vs. direct compositional $50$ and $\mathbb{P}^1/\mathbb{F}_3$-CRT $44$), $\mathrm{C}_{24}$ (rank **$52$** vs. compositional $55$), and $\mathrm{C}_{24}^-$ (rank **$72$** vs. direct compositional $90$ and $\mathbb{P}^1/\mathbb{F}_3$-CRT $78$).
3. **Prime-Field ($\mathbb{F}_5$) Genus-2 Hyperelliptic Realizations Beyond $d = 10$ and Symmetric Cyclic/Negacyclic Corollaries:**
   Extending Release 134 beyond the $d = 10$ ceiling of the maximal elliptic curve $E/\mathbb{F}_5$, we use the genus-$2$ hyperelliptic curve $X_1/\mathbb{F}_5 : y^2 = x^6 + 2x^4 + 4x^2 + 4$ ($N_1 = 12$, $N_2 = 8$, $\deg(S) = 2d + 1$) to publish explicit **symmetric ($U = V$)** rank-**$32$** tensors for all three dimension-$12$ primary jet rings $\mathbb{F}_{25}[t]/(t^6)$ (vs. compositional $3 \times 11 = 33$), $\mathbb{F}_{125}[t]/(t^4)$ (vs. compositional $5 \times 7 = 35$), and $\mathbb{F}_{625}[t]/(t^3)$ (vs. direct compositional $8 \times 5 = 40$ and $\mathbb{F}_{25}$-tower $3 \times 11 = 33$), together with symmetric rank-**$41$** for $\mathbb{F}_{125}[t]/(t^5)$ (vs. compositional $45$) and symmetric rank-**$70$** CRT tensors for $\mathrm{C}_{30}$ and $\mathrm{C}_{30}^-$ (vs. compositional CRT $74$ and $\mathbb{P}^1$-CRT $72$).

No claim of global optimality is made for any algebra in this release: all exact bilinear complexities remain open within their respective lower- and upper-bound intervals.

---

## 1. Summary of Verified Bilinear Tensors

All tables below are generated directly from `tensors/index.json`. Every tensor is independently verified over all $d^3$ structure constants over $\mathbb{F}_q$ (which proves exactness on all $q^{2d}$ input pairs by $\mathbb{F}_q$-bilinearity), with zero dead terms and mandatory last-term mutation controls.

### 1.1 Binary Field ($\mathbb{F}_2$) Truncated and Cyclic Tensors (14 Tensors)

| File | Algebra | Dim $d$ | Baseline / Structural Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f2_t12_r39.txt` | `T_12 = F_2[x]/(x^12)` | 12 | CRT-jet (s=3, k=3, h=3, D=11); unmerged CRT = 40, schoolbook = 78 | **39** | No | 140 | 140 | 172 |
| `tensors/f2_t13_r44.txt` | `T_13 = F_2[x]/(x^13)` | 13 | CRT-jet (s=2, k=3, h=3, D=15); unmerged CRT = 45, schoolbook = 91 | **44** | No | 209 | 207 | 228 |
| `tensors/f2_t14_r48.txt` | `T_14 = F_2[x]/(x^14)` | 14 | CRT-jet (s=3, k=3, h=3, D=15); unmerged CRT = 49, schoolbook = 105 | **48** | No | 216 | 216 | 249 |
| `tensors/f2_t15_r53.txt` | `T_15 = F_2[x]/(x^15)` | 15 | CRT-jet (s=2, k=3, h=3, D=19); unmerged CRT = 54, schoolbook = 120 | **53** | No | 304 | 302 | 332 |
| `tensors/f2_t16_r57.txt` | `T_16 = F_2[x]/(x^16)` | 16 | CRT-jet (s=3, k=3, h=3, D=19); unmerged CRT = 58, schoolbook = 136 | **57** | No | 311 | 311 | 355 |
| `tensors/f2_t17_r62.txt` | `T_17 = F_2[x]/(x^17)` | 17 | CRT-jet (s=2, k=3, h=3, D=23); unmerged CRT = 63, schoolbook = 153 | **62** | No | 420 | 418 | 378 |
| `tensors/f2_t18_r66.txt` | `T_18 = F_2[x]/(x^18)` | 18 | CRT-jet (s=3, k=3, h=3, D=23); unmerged CRT = 67, schoolbook = 171 | **66** | No | 427 | 427 | 396 |
| `tensors/f2_t19_r72.txt` | `T_19 = F_2[x]/(x^19)` | 19 | CRT-jet (s=3, k=3, h=3, D=25); unmerged CRT = 73, schoolbook = 190 | **72** | No | 491 | 491 | 544 |
| `tensors/f2_t20_r77.txt` | `T_20 = F_2[x]/(x^20)` | 20 | CRT-jet (s=2, k=3, h=3, D=29); unmerged CRT = 78, schoolbook = 210 | **77** | No | 634 | 632 | 658 |
| `tensors/f2_t21_r81.txt` | `T_21 = F_2[x]/(x^21)` | 21 | CRT-jet (s=3, k=3, h=3, D=29); unmerged CRT = 82, schoolbook = 231 | **81** | No | 641 | 641 | 688 |
| `tensors/f2_t22_r87.txt` | `T_22 = F_2[x]/(x^22)` | 22 | CRT-jet (s=3, k=3, h=3, D=31); unmerged CRT = 88, schoolbook = 253 | **87** | No | 713 | 713 | 798 |
| `tensors/f2_t23_r92.txt` | `T_23 = F_2[x]/(x^23)` | 23 | CRT-jet (s=2, k=3, h=3, D=35); unmerged CRT = 93, schoolbook = 276 | **92** | No | 876 | 874 | 916 |
| `tensors/f2_t24_r96.txt` | `T_24 = F_2[x]/(x^24)` | 24 | CRT-jet (s=3, k=3, h=3, D=35); unmerged CRT = 97, schoolbook = 300 | **96** | No | 883 | 883 | 947 |
| `tensors/f2_c16_r57.txt` | `C_16 = F_2[x]/(x^16 - 1)` | 16 | Isomorphic to T_16 via x -> x+1; unmerged CRT = 58, 2-step Karatsuba = 64 | **57** | No | 437 | 483 | 462 |

### 1.2 Ternary Field ($\mathbb{F}_3$) Primary Jet-Ring and Cyclic/Negacyclic Tensors (11 Tensors)

| File | Algebra | Dim $d$ | Baseline / Structural Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f3_f9_t2_r8.txt` | `F_9[t]/(t^2) ~= F_3[x]/((x^2+1)^2)` | 4 | Alder-Strassen LB 7; compositional 3*3 = 9; P_4 = 9 [Wan26] | **8** | No | 22 | 24 | 23 |
| `tensors/f3_f27_t2_sym_r15.txt` | `F_27[t]/(t^2) ~= F_3[x]/((x^3+2x+1)^2)` | 6 | Compositional 6*3 = 18; E_6/F_3 (N_1=6, N_2=3) symmetric realization | **15** | Yes | 60 | 60 | 53 |
| `tensors/f3_f81_t2_sym_r21.txt` | `F_81[t]/(t^2) ~= F_3[x]/((x^4+x+2)^2)` | 8 | Direct compositional 9*3 = 27; P^1/F_3 = 23; P^1/F_9 tower = 7*3 = 21 | **21** | Yes | 97 | 97 | 99 |
| `tensors/f3_f27_t3_sym_r26.txt` | `F_27[t]/(t^3) ~= F_3[x]/((x^3+2x+1)^3)` | 9 | Compositional 6*5 = 30; P^1/F_3 & genus-1 E_6/F_3 = 27; genus-2 X_67/F_3 = 26 | **26** | Yes | 152 | 152 | 152 |
| `tensors/f3_f243_t2_sym_r29.txt` | `F_243[t]/(t^2) ~= F_3[x]/((x^5+2x+1)^2)` | 10 | Compositional 12*3 = 36; P^1/F_3 & genus-1 E_6/F_3 = 31; genus-2 X_67/F_3 = 29 | **29** | Yes | 191 | 191 | 206 |
| `tensors/f3_f81_t3_sym_r36.txt` | `F_81[t]/(t^3) ~= F_3[x]/((x^4+x^3+x^2+x+1)^3)` | 12 | Direct compositional 9*5 = 45; P^1/F_3 = 39; genus-2 X_67 = 37; P^1/F_9 tower = 12*3 = 36 | **36** | Yes | 235 | 235 | 260 |
| `tensors/f3_c12_neg_sym_r28.txt` | `C_12^- = F_3[x]/(x^12 + 1)` | 12 | Compositional CRT 15+15 = 30 [BDEZ12]; symmetric CRT via F_9[t]/(t^3) = 14+14 = 28 | **28** | Yes | 207 | 207 | 222 |
| `tensors/f3_c15_sym_r41.txt` | `C_15 = F_3[x]/(x^15 - 1)` | 15 | Direct compositional CRT 5+45 = 50; P^1/F_3-CRT 5+39 = 44; symmetric CRT = 5+36 = 41 | **41** | Yes | 346 | 346 | 421 |
| `tensors/f3_c15_neg_sym_r41.txt` | `C_15^- = F_3[x]/(x^15 + 1)` | 15 | Direct compositional CRT 5+45 = 50; P^1/F_3-CRT 5+39 = 44; symmetric CRT = 5+36 = 41 | **41** | Yes | 391 | 391 | 422 |
| `tensors/f3_c24_sym_r52.txt` | `C_24 = F_3[x]/(x^24 - 1)` | 24 | Compositional CRT 5+5+15+15+15 = 55; symmetric CRT = 5+5+14+14+14 = 52 | **52** | Yes | 778 | 778 | 832 |
| `tensors/f3_c24_neg_sym_r72.txt` | `C_24^- = F_3[x]/(x^24 + 1)` | 24 | Direct compositional CRT 45+45 = 90; P^1/F_3-CRT 39+39 = 78; symmetric CRT = 36+36 = 72 | **72** | Yes | 1026 | 1026 | 1098 |

### 1.3 Prime Field ($\mathbb{F}_5$) Symmetric ($U = V$) Jet-Ring and Cyclic/Negacyclic Tensors (6 Tensors)

| File | Algebra | Dim $d$ | Baseline / Structural Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f5_f25_t6_sym_r32.txt` | `F_25[t]/(t^6) ~= F_5[x]/((x^2-2)^6)` | 12 | Compositional 3*11 = 33; genus-2 X_1/F_5 (N_1=12, N_2=8) symmetric = 32 | **32** | Yes | 293 | 293 | 312 |
| `tensors/f5_f125_t4_sym_r32.txt` | `F_125[t]/(t^4) ~= F_5[x]/((x^3+3x+3)^4)` | 12 | Compositional 5*7 = 35; genus-2 X_1/F_5 (N_1=12, N_2=8) symmetric = 32 | **32** | Yes | 300 | 300 | 313 |
| `tensors/f5_f625_t3_sym_r32.txt` | `F_625[t]/(t^3) ~= F_5[x]/((x^4+2)^3)` | 12 | Direct compositional 8*5 = 40; F_25-tower 3*11 = 33; genus-2 X_1/F_5 symmetric = 32 | **32** | Yes | 295 | 295 | 307 |
| `tensors/f5_f125_t5_sym_r41.txt` | `F_125[t]/(t^5) ~= F_5[x]/((x^3+3x+3)^5)` | 15 | Compositional 5*9 = 45; P^1/F_5 (6 rat + 10 deg-2 + 1 deg-3) symmetric = 41 | **41** | Yes | 462 | 462 | 467 |
| `tensors/f5_c30_sym_r70.txt` | `C_30 = F_5[x]/(x^30 - 1)` | 30 | Compositional CRT 10+10+27+27 = 74; P^1-CRT 10+10+26+26 = 72; E/F_5 symmetric CRT = 70 | **70** | Yes | 1614 | 1614 | 1706 |
| `tensors/f5_c30_neg_sym_r70.txt` | `C_30^- = F_5[x]/(x^30 + 1)` | 30 | Compositional CRT 10+10+27+27 = 74; P^1-CRT 10+10+26+26 = 72; E/F_5 symmetric CRT = 70 | **70** | Yes | 1686 | 1686 | 1756 |

---

## 2. Algebraic Constructions and Exact CRT Decompositions

### 2.1 Binary CRT–Boundary-Jet Decomposition for $\mathrm{T}_n = \mathbb{F}_2[x]/(x^n)$

For $n = m + s$ with $1 \le s \le m$, write $A(x) = A_{<m}(x) + x^m A_{\mathrm{hi}}(x)$ and $B(x) = B_{<m}(x) + x^m B_{\mathrm{hi}}(x)$ with $\deg A_{\mathrm{hi}}, \deg B_{\mathrm{hi}} < s$. Since $2m \ge n$,

$$A(x)B(x) \equiv \bigl(P(x) \bmod x^n\bigr) + x^m\bigl((A_{\mathrm{lo}} B_{\mathrm{hi}} + A_{\mathrm{hi}} B_{\mathrm{lo}}) \bmod x^s\bigr) \pmod{x^n},$$

where $P(x) = A_{<m}(x) B_{<m}(x)$ has degree $\le 2m - 2$ and $A_{\mathrm{lo}} = A_{<m} \bmod x^s$. The polynomial $P(x)$ is recovered uniquely by combining:
1. Pairwise coprime local moduli over $\mathbb{F}_2$ (powers of $x + 1$ and irreducible polynomials of degrees $2, 3, 4, 6$ of total degree $D$),
2. The top $h = 3$ coefficients of $P(x)$ via $\mathrm{T}_3$ on the reversed polynomials (rank $5$), and
3. A merged boundary-jet bilinear map computing both $P(x) \bmod x^k$ and the cross term $(A_{\mathrm{lo}} B_{\mathrm{hi}} + A_{\mathrm{hi}} B_{\mathrm{lo}}) \bmod x^s$ jointly (with $k = 3$, $s \in \{2, 3\}$).

For $\mathrm{C}_{16} = \mathbb{F}_2[x]/(x^{16} - 1)$, characteristic-$2$ Frobenius squaring gives $x^{16} - 1 = (x + 1)^{16}$, so the involution $x \mapsto x + 1$ transports `tensors/f2_t16_r57.txt` directly to `tensors/f2_c16_r57.txt` at identical rank **$57$**.

### 2.2 Sharp Genus-2 Hyperelliptic Riemann–Roch Construction ($\deg S = 2d + 1$)

Let $X/\mathbb{F}_q : y^2 = f(x)$ be a smooth projective hyperelliptic curve of genus $g = 2$ with $\deg f = 6$ and leading coefficient a nonzero square in $\mathbb{F}_q^\times$, so $X$ has two $\mathbb{F}_q$-rational points at infinity $\infty_+, \infty_-$, $N_1 = \#X(\mathbb{F}_q)$ rational places, and $N_2$ places of degree $2$. For any primary jet ring $A = \mathbb{F}_{q^m}[t]/(t^e) \cong \mathbb{F}_q[x]/(p(x)^e)$ of dimension $d = me$:

1. Choose a place $Q$ of degree $m$ on $X$ (either unramified with uniformizer $u = x - \alpha$, or ramified at $y = 0$ with uniformizer $u = y$) and set $D = eQ$ ($\deg D = d$), so $\mathcal{O}_{X, Q} / \mathfrak{m}_Q^e \cong A$.
2. Choose $G = k(\infty_+ + \infty_-) - E_0$ of degree $d + 1$ (where $E_0$ is a sum of rational places) such that the degree-$1$ divisor $G - D$ is non-special ($\ell(G - D) = 0$). By Riemann–Roch on genus $2$, $\dim L(G) = (d + 1) + 1 - 2 = d$, so $\mathrm{ev}_D : L(G) \xrightarrow{\sim} A$ is an $\mathbb{F}_q$-linear isomorphism.
3. Products of elements in $L(G)$ lie in $L(2G)$, which has degree $2d + 2$ and dimension $\dim L(2G) = 2d + 1$. Evaluating at an effective divisor $S$ of degree **$2d + 1$** supported on rational places (including order-$2$ jets at cost $3$ where needed) and degree-$2$ places (each evaluated via the symmetric rank-$3$ multiplication tensor for $\mathbb{F}_{q^2}/\mathbb{F}_q$) such that the degree-$1$ divisor $2G - S$ is non-special ($\ell(2G - S) = 0$) yields an injective evaluation map $\mathrm{ev}_S : L(2G) \xrightarrow{\sim} \prod_{P \in S} \mathcal{O}_{X,P}/\mathfrak{m}_P^{v_P(S)}$, producing an explicit **symmetric ($U = V$)** bilinear tensor of rank $n_{r1} + 3 n_{r2} + 3 n_{d2}$.

Explicit curve instantiations in this release:
- **$E_6/\mathbb{F}_3 : y^2 = x^3 + x^2 + 1$** ($g = 1$, $N_1 = 6$, $N_2 = 3$, $\deg S = 2d = 12$): yields symmetric rank **$15$** for $\mathbb{F}_{27}[t]/(t^2)$.
- **$X_{6,7}/\mathbb{F}_3 : y^2 = x^6 + 2x^4 + x^3 + 2x^2 + 1$** ($g = 2$, $N_1 = 6$, $N_2 = 7$, $\deg S = 2d + 1$): yields symmetric rank **$26$** for $\mathbb{F}_{27}[t]/(t^3)$ (at a ramified degree-$3$ place, $\deg S = 19$) and symmetric rank **$29$** for $\mathbb{F}_{243}[t]/(t^2)$ ($\deg S = 21$), strictly beating both $\mathbb{P}^1/\mathbb{F}_3$ and genus-$1$ curves over $\mathbb{F}_3$.
- **$X_1/\mathbb{F}_5 : y^2 = x^6 + 2x^4 + 4x^2 + 4$** ($g = 2$, $N_1 = 12$, $N_2 = 8$, $\deg S = 2d + 1 = 25$): yields symmetric rank **$32$** for $\mathbb{F}_{25}[t]/(t^6)$, $\mathbb{F}_{125}[t]/(t^4)$, and $\mathbb{F}_{625}[t]/(t^3)$ using only degree-$1$ and degree-$2$ places.

### 2.3 Quadratic-Tower and Characteristic-$p$ Frobenius CRT Corollaries

- **Quadratic tower $\mathbb{F}_3 \subset \mathbb{F}_9 = \mathbb{F}_3[i]/(i^2 + 1)$:** Any degree-$4$ irreducible $p_4(x) \in \mathbb{F}_3[x]$ factors over $\mathbb{F}_9$ into conjugate quadratics $q(x)\bar{q}(x)$, giving $\mathbb{F}_3[x]/(p_4(x)^e) \cong \mathbb{F}_9[y]/(q(y)^e)$. Evaluating via $\mathbb{P}^1/\mathbb{F}_9$ uses $7$ symmetric $\mathbb{F}_9$-multiplications for $e = 2$ (rank $7 \times 3 = \mathbf{21}$) and $12$ symmetric $\mathbb{F}_9$-multiplications ($9$ finite points plus the top $\mathrm{T}_2$ jet at $\infty$) for $e = 3$ (rank $12 \times 3 = \mathbf{36}$).
- **Characteristic-$3$ CRT factorizations:**
  - $x^{12} + 1 = (x^2 + x + 2)^3 (x^2 + 2x + 2)^3 \implies \mathrm{C}_{12}^- \cong (\mathbb{F}_9[t]/(t^3))^2$ (symmetric rank $14 + 14 = \mathbf{28}$ using Release 127's symmetric rank-$14$ $\mathbb{F}_9[t]/(t^3)$ tensor).
  - $x^{15} \mp 1 = (x \mp 1)^3 (x^4 \pm x^3 + x^2 \pm x + 1)^3 \implies \mathrm{C}_{15}, \mathrm{C}_{15}^- \cong \mathrm{T}_3 \times \mathbb{F}_{81}[t]/(t^3)$ (symmetric rank $5 + 36 = \mathbf{41}$).
  - $x^{24} - 1 = (x - 1)^3 (x + 1)^3 (x^2 + 1)^3 (x^2 + x + 2)^3 (x^2 + 2x + 2)^3 \implies \mathrm{C}_{24} \cong \mathrm{T}_3^2 \times (\mathbb{F}_9[t]/(t^3))^3$ (symmetric rank $5 + 5 + 14 + 14 + 14 = \mathbf{52}$).
  - $x^{24} + 1 = (x^4 + x^2 + 2)^3 (x^4 + 2x^2 + 2)^3 \implies \mathrm{C}_{24}^- \cong (\mathbb{F}_{81}[t]/(t^3))^2$ (symmetric rank $36 + 36 = \mathbf{72}$).
- **Characteristic-$5$ CRT factorizations:**
  - $x^{30} - 1 = (x - 1)^5 (x + 1)^5 (x^2 + x + 1)^5 (x^2 + 4x + 1)^5 \implies \mathrm{C}_{30} \cong \mathrm{T}_5^2 \times (\mathbb{F}_{25}[t]/(t^5))^2$ (symmetric rank $10 + 10 + 25 + 25 = \mathbf{70}$ using Release 134's elliptic-curve $E/\mathbb{F}_5$ tensors).
  - $x^{30} + 1 = (x - 2)^5 (x - 3)^5 (x^2 + 2x + 4)^5 (x^2 + 3x + 4)^5 \implies \mathrm{C}_{30}^- \cong \mathrm{T}_5^2 \times (\mathbb{F}_{25}[t]/(t^5))^2$ (symmetric rank $10 + 10 + 25 + 25 = \mathbf{70}$).

---

## 3. Sample Explicit Tensors

### 3.1 Rank-8 Tensor for $\mathbb{F}_9[t]/(t^2) \cong \mathbb{F}_3[x]/((x^2 + 1)^2)$ (`tensors/f3_f9_t2_r8.txt`)

```text
# Explicit Bilinear Multiplication Tensor over F_3
# Algebra: F_9[t]/(t^2) ~= F_3[x]/((x^2+1)^2)
# Modulus (c_0..c_4): 1 0 2 0 1
# Dimension: 4 | Rank: 8 | Symmetric (U=V): No
# Format: u_0..u_3 v_0..v_3 w_0..w_3 (entries in F_3)
1120 1120 0202
1211 1020 0020
0122 1221 2211
0010 1122 0211
1102 0102 1012
1022 1212 1111
1121 0011 2121
0100 1102 1010
```

### 3.2 Symmetric Rank-15 Tensor for $\mathbb{F}_{27}[t]/(t^2) \cong \mathbb{F}_3[x]/((x^3 + 2x + 1)^2)$ (`tensors/f3_f27_t2_sym_r15.txt`)

```text
# Explicit Bilinear Multiplication Tensor over F_3
# Algebra: F_27[t]/(t^2) ~= F_3[x]/((x^3+2x+1)^2)
# Modulus (c_0..c_6): 1 1 1 2 1 0 1
# Dimension: 6 | Rank: 15 | Symmetric (U=V): Yes
# Format: u_0..u_5 v_0..v_5 w_0..w_5 (entries in F_3)
112200 112200 220120
212020 212020 012011
012101 012101 001001
210020 210020 110202
201212 201212 221221
022012 022012 000202
120001 120001 022101
212220 212220 210002
002221 002221 202100
002020 002020 020020
211221 211221 110002
210211 210211 100022
110220 110220 100110
120220 120220 112202
200110 200110 212012
```

---

## 4. Independent Verification

A standalone zero-dependency Python 3 verifier is bundled. For every tensor in `tensors/index.json`, it checks the SHA-256 digest, verifies all metadata and zero-dead-term invariants, exhaustively verifies all $d^3$ structure constants over $\mathbb{F}_q$, evaluates 256 deterministic pseudorandom polynomial products mod $M(x)$, and runs a mandatory last-term mutation control that must fail:

```bash
sha256sum -c SHA256SUMS
python3 verify_bilinear_wave2.py
```

---

## 5. References

- **[AGW91]** A. Averbuch, Z. Galil, and S. Winograd, *"Classification of all the minimal bilinear algorithms for computing the coefficients of the product of two polynomials modulo a polynomial. Part II: The algebra $G[u]/\langle Q^l\rangle$"*, Theoretical Computer Science 86(2), pp. 143–203, 1991.
- **[BDEZ12]** R. Bărbulescu, J. Detrey, N. Estibals, and P. Zimmermann, *"Finding Optimal Formulae for Bilinear Maps"*, WAIFI 2012, LNCS 7369, pp. 168–186, 2012 (IACR ePrint 2012/110).
- **[Blä05]** M. Bläser, *"A complete characterization of the algebras of minimal bilinear complexity"*, SIAM Journal on Computing 34(2), pp. 277–298, 2005.
- **[CO10]** M. Cenk and F. Özbudak, *"On multiplication in finite fields"*, Journal of Complexity 26(2), pp. 172–186, 2010.
- **[CO11]** M. Cenk and F. Özbudak, *"Multiplication of polynomials modulo $x^n$"*, Theoretical Computer Science 412(29), pp. 3451–3462, 2011.
- **[Ran12]** H. Randriambololona, *"Bilinear complexity of algebras and the Chudnovsky–Chudnovsky interpolation method"*, Journal of Complexity 28(4), pp. 489–517, 2012 (arXiv:1107.0336).
- **[Wan26]** C. Wang, *"Automated Lower Bounds for Bilinear Complexity over Finite Fields"*, arXiv:2603.07280v11, August 2026.
