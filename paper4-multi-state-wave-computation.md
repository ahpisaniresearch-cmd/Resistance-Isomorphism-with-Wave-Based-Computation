# Multi-State Wave Computation via Dirichlet Characters: A Generalisation of the Möbius Interference Architecture

**Alexander Pisani & Claude (Anthropic)**

a.h.pisani.research@gmail.com

March 2026

---

## Abstract

We generalise the Möbius wave computer architecture of [1] from binary to arbitrary $q$-state computation by replacing the Möbius function $\mu(n) \in \{-1, 0, +1\}$ with Dirichlet characters $\chi(n)$ of order $q$, whose values are $q$-th roots of unity. In the binary case, the Möbius function assigns two phases (0° and 180°) to signal paths, and Boolean logic emerges from two-phase wave interference. In the generalised case, a Dirichlet character of order $q$ assigns $q$ uniformly spaced phases ($2\pi k/q$ for $k = 0, \ldots, q-1$), and $q$-state logic emerges from multi-phase interference.

We prove that for any number of states $q$ and any number of inputs $k$, every function $f: \{0, \ldots, q-1\}^k \to \{0, \ldots, q-1\}$ can be implemented as a character-weighted wave superposition. The proof uses the Fourier inversion theorem on finite abelian groups: any function on the residue class group $({\mathbb{Z}}/m{\mathbb{Z}})^*$ decomposes uniquely into Dirichlet character components, each realisable as a wave source with specific amplitude and phase.

We verify the theory computationally: all 27 single-input ternary functions (using characters mod 7), all 256 single-input quaternary functions (characters mod 5), and large samples of multi-input gates are confirmed to produce correct outputs via complex wave interference. The binary architecture of [1] is recovered as the special case $q = 2$, where the Dirichlet character reduces to (a function closely related to) the Möbius function.

The generalised Euler product $L(s, \chi) = \prod_p (1 - \chi(p) p^{-s})^{-1}$ plays the same structural role for multi-state computation that $1/\zeta(s)$ plays for binary: it is a "native program" in the multi-state architecture, and it connects the local prime structure to global analytic properties.

We discuss the physical implementation hierarchy: water waves support binary computation only (real-valued amplitude admits two phases), while electromagnetic waves (optical, electronic I/Q) natively support arbitrary $q$-state computation via complex amplitude and continuous phase.

**Keywords:** Dirichlet characters, multi-valued logic, wave interference, Möbius function, functional completeness, $L$-functions, multi-phase computation

**MSC (2020):** 11A25, 03B50, 68Q05, 11M06, 42A38

---

## 1. Introduction

In [1], we presented a computational architecture — the "Natural Operating System" — in which Boolean logic emerges from the multiplicative structure of the integers. The architecture is governed by the master equation

$$y(S) = \sum_{n \in D} \mu(n) \cdot O_n \cdot [n \mid S] \cdot P_n(S)$$

where $\mu(n)$ is the Möbius function, $O_n$ is a database output, $[n \mid S]$ is a divisibility-based activation indicator, and $P_n(S)$ tests a condition. We proved that the four standard Boolean gates (NOT, AND, OR, NAND) are implementable within this framework, establishing functional completeness for binary logic.

A key observation of [1] was that the Möbius signs $\mu(n) \in \{-1, +1\}$ (for squarefree $n$) naturally implement the inclusion-exclusion principle: the OR gate uses three terms with coefficients $+1, +1, -1$, which are precisely the inclusion-exclusion signs for the union of two sets. The NOT gate operates by destructive interference between a constant reference and a phase-shifted input.

**The wave interpretation.** These signs map directly to wave phases: $\mu(n) = +1$ corresponds to a wave at phase 0° (in-phase), and $\mu(n) = -1$ to phase 180° (anti-phase). The master equation's sum becomes a physical superposition: multiple waves, each gated by divisibility and signed by $\mu$, interfere at a detector. Boolean computation is wave interference.

**The question.** Water waves — real-valued displacements — support exactly two phases (positive and negative), which suffices for binary logic. But electromagnetic waves carry complex amplitude: both magnitude and continuous phase. Can this richer physical medium support richer computation?

The answer is yes. This paper shows that by replacing the Möbius function $\mu(n)$ with Dirichlet characters $\chi(n)$ of arbitrary order $q$, the wave architecture generalises from 2-state (binary) to $q$-state computation. The mathematical foundation is the Fourier analysis of functions on finite abelian groups, and the physical foundation is multi-phase wave interference.

### 1.1 Summary of Results

1. **Generalised master equation** (Section 3): $y(S) = \sum_n \chi(n) \cdot O_n \cdot [n \mid S]$, where $\chi$ is a Dirichlet character of order $q$.

2. **Multi-state functional completeness** (Section 5): For any $q$ and any number of inputs, every function $\{0,\ldots,q-1\}^k \to \{0,\ldots,q-1\}$ is implementable via character superposition.

3. **Computational verification** (Section 6): Exhaustive tests for $q = 2$ (all 4 gates), $q = 3$ (all 27 single-input functions, sampled two-input), $q = 4$ (all 256 single-input functions), $q = 5$ (sampled).

4. **Physical hierarchy** (Section 7): Water → binary only; EM waves → arbitrary $q$.

5. **Generalised Euler product** (Section 8): $L(s, \chi) = \prod_p (1 - \chi(p)p^{-s})^{-1}$ is a native program in the $q$-state architecture.

### 1.2 Relation to Prior Work

This paper extends [1] (the binary Möbius architecture) and draws on the algebraic framework of [2] (the logarithmic isomorphism and four-layer correspondence). The information spectrum of [3] provides the structural decomposition that motivates the prime-based encoding.

Multi-valued logic has a substantial independent literature, originating with Post [4] and Łukasiewicz [5]. Ternary computing was explored practically by Brusentsov's Setun computer [6]. The connection to Dirichlet characters appears to be new.

The use of wave interference for computation is an active area in photonic computing [7, 8], where Mach-Zehnder interferometer arrays implement matrix-vector multiplication. Our contribution is the specific structural connection between Dirichlet characters and multi-phase interference.

---

## 2. Mathematical Preliminaries

### 2.1 Dirichlet Characters

**Definition 2.1.** Let $q \geq 1$ be a positive integer. A *Dirichlet character* modulo $q$ is a function $\chi : \mathbb{Z} \to \mathbb{C}$ satisfying:
1. $\chi(n) = 0$ if $\gcd(n, q) > 1$;
2. $\chi(n + q) = \chi(n)$ for all $n$ (periodicity);
3. $\chi(mn) = \chi(m)\chi(n)$ for all $m, n$ (complete multiplicativity).

The Dirichlet characters mod $q$ form a group of order $\varphi(q)$ under pointwise multiplication. When $q$ is prime, this group is cyclic and isomorphic to $(\mathbb{Z}/q\mathbb{Z})^*$.

**Definition 2.2.** The *order* of a character $\chi$ is the smallest positive integer $d$ such that $\chi^d = \chi_0$ (the trivial character). A character of order $d$ takes values that are $d$-th roots of unity.

### 2.2 Character Orthogonality

**Theorem 2.3** (Orthogonality of characters). For $a, b \in (\mathbb{Z}/q\mathbb{Z})^*$:

$$\sum_{\chi \bmod q} \chi(a) \overline{\chi(b)} = \begin{cases} \varphi(q) & \text{if } a \equiv b \pmod{q}, \\ 0 & \text{otherwise.} \end{cases}$$

This is the mathematical foundation for multi-state detection: the orthogonality sum acts as a filter that selects a specific residue class.

### 2.3 Fourier Analysis on Finite Abelian Groups

**Theorem 2.4** (Fourier inversion on $(\mathbb{Z}/q\mathbb{Z})^*$). Any function $f: (\mathbb{Z}/q\mathbb{Z})^* \to \mathbb{C}$ can be written as

$$f(a) = \sum_{\chi \bmod q} \hat{f}(\chi) \cdot \chi(a)$$

where the Fourier coefficients are

$$\hat{f}(\chi) = \frac{1}{\varphi(q)} \sum_{a \in (\mathbb{Z}/q\mathbb{Z})^*} f(a) \cdot \overline{\chi(a)}.$$

This decomposition is unique. It is the finite-group analog of the Fourier series, with characters playing the role of exponential basis functions.

### 2.4 Dirichlet $L$-Functions

**Definition 2.5.** For a Dirichlet character $\chi$ mod $q$ and $\mathrm{Re}(s) > 1$:

$$L(s, \chi) = \sum_{n=1}^{\infty} \frac{\chi(n)}{n^s} = \prod_{p \text{ prime}} \frac{1}{1 - \chi(p) p^{-s}}.$$

When $\chi = \chi_0$ (trivial character), this reduces to $\zeta(s) \cdot \prod_{p \mid q}(1 - p^{-s})$. The Euler product connects the local structure at each prime to the global analytic function.

---

## 3. The Generalised Master Equation

### 3.1 Definition

**Definition 3.1 (Generalised master equation).** For a Dirichlet character $\chi$ mod $m$, a database $D$ of (address, output) pairs, and an encoded input $x \in \mathbb{Z}^+$:

$$y(x) = \sum_{n \in D} \chi(n) \cdot O_n \cdot [n \mid x]$$

where $\chi(n)$ is the character value (routing phase), $O_n \in \mathbb{C}$ is the database output, and $[n \mid x] = 1$ if $n$ divides $x$ and $0$ otherwise.

### 3.2 Physical Interpretation

Each term in the sum corresponds to a wave source:
- The source at address $n$ emits with complex amplitude $\chi(n) \cdot O_n$.
- The activation gate $[n \mid x]$ is physically a barrier: open when $n$ divides $x$, closed otherwise.
- The detector measures the total complex amplitude $y(x)$.

The output state is determined by the phase sector of $y(x)$:

$$\text{output state} = \operatorname{argmin}_{k \in \{0, \ldots, q-1\}} \left| \arg(y(x)) - \frac{2\pi k}{q} \right|.$$

### 3.3 Recovery of the Binary Case

When $\chi$ is a character of order 2 (taking values $\pm 1$), the phases are $\{0°, 180°\}$ and the output is binary. The binary master equation of [1] uses the Möbius function $\mu(n)$, which is not itself a Dirichlet character (it is zero on non-squarefree integers and is not periodic), but restricted to squarefree addresses it behaves like the completely multiplicative function $\lambda(n) = (-1)^{\Omega(n)}$ (the Liouville function), which is a real-valued analog. The binary architecture is the $q = 2$ special case.

---

## 4. Input Encoding

### 4.1 Single-Input Encoding

A $q$-state input $A \in \{0, 1, \ldots, q-1\}$ is encoded as a residue class:

$$A \mapsto g^A \bmod m$$

where $g$ is a generator of $(\mathbb{Z}/m\mathbb{Z})^*$ and $m$ is a prime modulus with $\varphi(m) \geq q$. The $q$ residues $g^0, g^1, \ldots, g^{q-1}$ are distinct elements of $(\mathbb{Z}/m\mathbb{Z})^*$.

**Example 4.1 (Ternary).** For $q = 3$, use $m = 7$ (where $\varphi(7) = 6 \geq 3$). The generator $g = 2$ gives the encoding: $A = 0 \mapsto 1$, $A = 1 \mapsto 2$, $A = 2 \mapsto 4$. The order-3 character $\chi_2$ mod 7 maps these to the three cube roots of unity: $\chi_2(1) = 1$, $\chi_2(2) = \omega^2$, $\chi_2(4) = \omega$ (where $\omega = e^{2\pi i/3}$), naturally distinguishing the three states by phase.

### 4.2 Multi-Input Encoding

For $k$ inputs $A_1, \ldots, A_k \in \{0, \ldots, q-1\}$, encode as:

$$(A_1, \ldots, A_k) \mapsto p_1^{A_1} \cdot p_2^{A_2} \cdots p_k^{A_k} \bmod m$$

where $p_1, \ldots, p_k$ are distinct primes and $m$ is chosen so that all $q^k$ products are distinct mod $m$. This extends the prime-based encoding of [1, 2] from binary to $q$-ary.

**Example 4.2 (Two ternary inputs).** For $q = 3$, $k = 2$, use primes $p_1 = 2, p_2 = 3$ and modulus $m = 19$. The 9 products $2^A \cdot 3^B$ for $A, B \in \{0, 1, 2\}$ are: $\{1, 2, 3, 4, 6, 9, 12, 18, 36\}$, which reduce to $\{1, 2, 3, 4, 6, 9, 12, 18, 17\}$ mod 19 — all distinct.

---

## 5. Multi-State Functional Completeness

### 5.1 Statement

**Theorem 5.1 (Multi-State Functional Completeness).** For any positive integer $q$ (number of states) and any positive integer $k$ (number of inputs), every function $f: \{0, \ldots, q-1\}^k \to \{0, \ldots, q-1\}$ can be implemented by the generalised master equation with an appropriate choice of modulus $m$, character set, and database outputs $\{O_n\}$.

### 5.2 Proof

*Proof.* We construct the implementation explicitly.

**Step 1 (Encoding).** Choose distinct primes $p_1, \ldots, p_k$ and a prime modulus $m$ such that the $q^k$ products $\prod_i p_i^{A_i}$ are distinct modulo $m$. Such $m$ exists (for sufficiently large primes). Let $r(A_1, \ldots, A_k) = \prod_i p_i^{A_i} \bmod m$ denote the encoded residue.

**Step 2 (Target function).** Define $F: (\mathbb{Z}/m\mathbb{Z})^* \to \mathbb{C}$ by:

$$F(r) = \omega_q^{f(A_1, \ldots, A_k)} \quad \text{when } r = r(A_1, \ldots, A_k)$$

and $F(r) = 0$ for residues not in the encoding image. Here $\omega_q = e^{2\pi i/q}$.

**Step 3 (Fourier decomposition).** By Theorem 2.4, $F$ decomposes as:

$$F(a) = \sum_{j=0}^{\varphi(m)-1} \hat{F}_j \cdot \chi_j(a)$$

where $\hat{F}_j = \frac{1}{\varphi(m)} \sum_{a \in (\mathbb{Z}/m\mathbb{Z})^*} F(a) \cdot \overline{\chi_j(a)}$.

**Step 4 (Database construction).** Set the database to have $\varphi(m)$ entries, one per character: address $n_j$ (any representative activatable for all inputs) with output $O_{n_j} = \hat{F}_j$. The generalised master equation then computes:

$$y(x) = \sum_j \hat{F}_j \cdot \chi_j(x \bmod m) = F(x \bmod m) = \omega_q^{f(\text{inputs})}$$

**Step 5 (Detection).** The output state is $k^* = \operatorname{argmin}_k |{}\arg(y(x)) - 2\pi k/q|{}$. Since $y(x) = \omega_q^{f(\text{inputs})}$ exactly, the phase is $2\pi f(\text{inputs})/q$ and $k^* = f(\text{inputs})$. $\square$

### 5.3 Remarks

1. The proof is constructive: the Fourier coefficients $\hat{F}_j$ give the explicit database. The computation is a finite Fourier transform on $(\mathbb{Z}/m\mathbb{Z})^*$.

2. The number of wave sources required is at most $\varphi(m)$, which is the size of the character group. For a single $q$-state input, $\varphi(m) \geq q$, with equality when $q = \varphi(m)$ (e.g., $q = 4$, $m = 5$).

3. The binary case ($q = 2$) uses characters mod 3 with $\varphi(3) = 2$ — exactly two characters, matching the two phases of the Möbius framework.

---

## 6. Computational Verification

All results below were computed using exact complex arithmetic (up to floating-point precision) in Python.

### 6.1 Binary ($q = 2$)

All four standard Boolean gates (NOT, AND, OR, NAND) verified for all input combinations $\{0, 1\}^2$, matching the results of [1].

### 6.2 Ternary ($q = 3$)

**Single input.** All 27 functions $f: \{0,1,2\} \to \{0,1,2\}$ correctly implemented using characters mod 7 ($\varphi(7) = 6$ characters, at most 6 wave sources per gate). Named gates verified: IDENTITY, INCREMENT (successor mod 3), NEGATE ($-A$ mod 3), and all three constant functions.

**Two inputs.** Using characters mod 19 ($\varphi(19) = 18$), verified: MIN (ternary AND analog), MAX (ternary OR analog), ADD mod 3, MULTIPLY mod 3, CONSENSUS. Additionally, 500 randomly sampled two-input ternary functions all produced correct outputs.

### 6.3 Quaternary ($q = 4$)

All 256 single-input functions $f: \{0,1,2,3\} \to \{0,1,2,3\}$ correctly implemented using characters mod 5 ($\varphi(5) = 4$ characters — optimal efficiency).

### 6.4 Quinary ($q = 5$)

500 randomly sampled single-input functions correctly implemented using characters mod 11 ($\varphi(11) = 10$ characters).

---

## 7. Physical Implementation Hierarchy

### 7.1 The Phase Constraint

The output state is encoded in the phase of the complex amplitude at the detector. A $q$-state system requires $q$ distinguishable phases, uniformly spaced at intervals of $2\pi/q$.

The physical medium constrains the available phases:

| Medium | Amplitude type | Available phases | Max states |
|--------|---------------|-----------------|------------|
| Water (surface waves) | Real scalar | $\{0, \pi\}$ | 2 (binary) |
| Sound (pressure) | Real scalar | $\{0, \pi\}$ | 2 (binary) |
| EM waves (optical) | Complex | $[0, 2\pi)$ continuous | Arbitrary |
| Electronic (I/Q) | Complex via two channels | $[0, 2\pi)$ continuous | Arbitrary |
| Quantum (photonic) | Complex (probability amplitude) | $[0, 2\pi)$ continuous | Arbitrary |

Water waves — the most visually compelling medium — are limited to binary computation because the surface displacement is a real number (positive or negative, giving two phases). This is a fundamental limitation of real-valued wave media.

Electromagnetic waves carry a complex electric field with both magnitude and phase, supporting arbitrary $q$-state computation. In practice, the limit on $q$ is set by the phase resolution of the source and detector hardware.

### 7.2 Detection Mechanisms

Detecting the output state requires measuring the phase of the complex amplitude:

- **$q = 2$ (binary):** Threshold the real amplitude. Positive → state 0, negative → state 1. Implementable with a simple comparator.

- **$q = 3$ (ternary):** Measure the angle of the complex amplitude and classify into three sectors ($[-60°, 60°]$, $[60°, 180°]$, $[180°, 300°]$). Implementable with I/Q demodulation + arctangent computation.

- **General $q$:** Classify into $q$ sectors of width $2\pi/q$. Standard in telecommunications (QAM, PSK modulation).

### 7.3 The Ternary Advantage

Information theory shows that the most efficient integer base for representing information — minimising the product (number of symbols) × (information per symbol) — is 3 (the closest integer to $e \approx 2.718$). A ternary gate processes $\log_2 3 \approx 1.585$ bits per operation, compared to 1 bit for binary. This 58.5% information density advantage has been noted since the earliest days of computing [6] but was impractical with transistors optimised for binary.

Wave interference is *natively multi-phase* when using EM waves. The ternary advantage is therefore naturally accessible in the wave computing paradigm, without redesigning the fundamental switching element.

---

## 8. The Generalised Euler Product as a Native Program

In [1], we showed that the partial Euler product $R(S) = \prod_{p \in S}(1 - 1/p^2)$ is itself a program in the binary master equation, with database outputs $O_n = 1/n^2$. This "native computation" connects the architecture to the Riemann zeta function: as $S$ grows to include all primes, $R(S) \to 6/\pi^2 = 1/\zeta(2)$.

The same structure generalises. The Dirichlet $L$-function at $s = 2$ for a character $\chi$ mod $q$ is:

$$L(2, \chi) = \prod_{p \text{ prime}} \frac{1}{1 - \chi(p) p^{-2}}.$$

The partial product restricted to primes in a set $S$:

$$L_S(2, \chi) = \prod_{p \in S} \frac{1}{1 - \chi(p) p^{-2}} = \sum_{\substack{n \text{ squarefree} \\ p \mid n \Rightarrow p \in S}} \frac{\chi(n)}{n^2}$$

is a program in the generalised master equation with $O_n = 1/n^2$ and trivial activation (all primes in $S$). The character $\chi$ provides the routing phases; the Euler product's convergence is the physical interference of infinitely many wave sources.

For the order-3 character $\chi_2$ mod 7, the primes are classified into three phase groups:
- Phase 0° (state 0): $p \equiv 1, 6 \pmod{7}$ (e.g., $p = 13, 29, 41, 43$)
- Phase 120° (state 1): $p \equiv 3, 4 \pmod{7}$ (e.g., $p = 3, 11, 17, 31$)  
- Phase 240° (state 2): $p \equiv 2, 5 \pmod{7}$ (e.g., $p = 2, 5, 19, 23$)

The $L$-function $L(2, \chi_2)$ is the complex-valued "interference total" of all primes, each contributing according to its phase class. Numerically, $L(2, \chi_2) \approx 0.7993 - 0.1019i$.

This connection between multi-state computation and $L$-functions is, to our knowledge, new. It suggests that the analytic properties of $L$-functions may have computational interpretations within the wave architecture.

---

## 9. Encoding Efficiency

### 9.1 The Overhead Problem

Implementing a single $q$-state input requires a modulus $m$ with $\varphi(m) \geq q$, yielding $\varphi(m)$ characters (wave sources). The *encoding efficiency* is $\eta = q / \varphi(m)$, measuring what fraction of the character space encodes useful states.

| $q$ | Minimum $m$ (prime) | $\varphi(m)$ | Efficiency $\eta$ |
|-----|--------------------:|-------------:|------------------:|
| 2 | 3 | 2 | 1.000 |
| 3 | 5 | 4 | 0.750 |
| 4 | 5 | 4 | 1.000 |
| 5 | 7 | 6 | 0.833 |
| 7 | 11 | 10 | 0.700 |
| 8 | 11 | 10 | 0.800 |

Binary ($q = 2$) and quaternary ($q = 4$) achieve perfect efficiency because $\varphi(3) = 2$ and $\varphi(5) = 4$ exactly match the number of states. Ternary ($q = 3$) requires 4 characters for 3 states — a 25% overhead. Whether this overhead is compensated by the information density advantage ($\log_2 3 / \log_2 2 = 1.585$) depends on the specific computation and cascading architecture.

### 9.2 An Open Question

For multi-input gates, the encoding $(A_1, \ldots, A_k) \mapsto \prod p_i^{A_i} \bmod m$ requires $m$ large enough that all $q^k$ products are distinct. The growth of $m$ (and hence the number of characters) with $k$ is the key scaling question. For binary, the direct product encoding avoids this overhead entirely (each bit is a separate prime). Whether an analogous structure exists for $q > 2$ is an open problem.

---

## 10. Discussion

### 10.1 Summary

The Möbius wave computer of [1] is the $q = 2$ case of a family of $q$-state wave computers, indexed by the order of the Dirichlet character used for phase routing. The generalisation is mathematically clean — Fourier analysis on finite abelian groups guarantees functional completeness for every $q$ — and physically natural — electromagnetic waves carry the complex amplitude needed for multi-phase interference.

### 10.2 The Role of Number Theory

The binary wave computer uses the multiplicative structure of the integers and the Möbius function. The multi-state generalisation uses Dirichlet characters, which are the fundamental objects of multiplicative number theory. The connection is: both the routing function (character values) and the encoding scheme (prime power products) are number-theoretic, and the functional completeness theorem rests on harmonic analysis over multiplicative groups.

The Euler product connection is particularly suggestive. In the binary case, $\prod(1 - p^{-2}) = 6/\pi^2$ connects the wave architecture to the distribution of primes and the value of $\pi$. In the generalised case, $L(s, \chi)$ connects to the distribution of primes in arithmetic progressions (Dirichlet's theorem), to modular forms (via the modularity theorem), and — for characters of finite order — to algebraic number fields (class field theory). Whether these deeper connections have computational significance within the wave framework is an open question.

### 10.3 Toward Physical Realisation

The physical implementation hierarchy — water for binary, EM for multi-state — suggests a development path:

1. **Water wave demonstration** (binary): Visually compelling proof of concept for NOT, AND, OR, NAND gates via two-phase interference. Accessible with simple equipment.

2. **Electronic I/Q demonstration** (ternary/quaternary): Breadboard implementation using oscillators, analog switches, and I/Q demodulation. Proves multi-state scaling.

3. **Optical demonstration** (arbitrary $q$): Laser sources with controlled phase, integrated waveguide interferometers. Connects to the active photonic computing research programme.

The key engineering challenge across all levels is *cascading*: the output of one gate must be converted to the input of the next. For binary (water), this requires amplitude-to-digital conversion. For multi-state (EM), it requires phase measurement and re-encoding — standard in telecommunications but nontrivial in an optical computing context.

### 10.4 Limitations

1. **Encoding overhead**: Multi-state encoding requires more characters than states (except for $q = 2$ and $q = 4$), creating an overhead that may offset the information density advantage.

2. **Cascading**: The paper addresses single-gate computation. Multi-gate cascades require intermediate detection and re-encoding, which introduces latency and potential error accumulation.

3. **Noise sensitivity**: Multi-phase detection requires finer angular resolution than binary thresholding. The noise margin decreases as $q$ increases: the angular separation between adjacent states is $2\pi/q$, and detection requires distinguishing angles within $\pi/q$ of the correct value.

4. **Not Turing complete**: Like [1], this paper establishes functional completeness for combinational logic, not sequential computation. Feedback mechanisms (memory, loops) require additional structure.

### 10.5 Open Problems

1. **Optimal encoding**: Is there a multi-state encoding that achieves efficiency $\eta = 1$ for all $q$, analogous to the binary case?

2. **Character choice**: For a given function $f$, which character $\chi$ minimises the number of nonzero Fourier coefficients (active wave sources)?

3. **Cascading architecture**: Can the output phase be used directly as input to a subsequent gate without intermediate digital conversion?

4. **Noise analysis**: What is the maximum $q$ achievable for a given signal-to-noise ratio?

5. **Connection to quantum computing**: The $q$-state wave architecture shares mathematical structure with qudit-based quantum computation (which uses $q$-level quantum systems). Is there a formal relationship?

6. **$L$-function computability**: Can the analytic properties of $L(s, \chi)$ (zeros, special values, functional equations) be computed or detected within the wave architecture?

---

## References

[1] A. Pisani, "The Natural Operating System: Boolean Computation via Möbius Inversion and Prime-Encoded Databases," 2026. *(Companion paper.)*

[2] A. Pisani, "A unified algebraic framework for number theory, Boolean logic, and circuit topology via the logarithmic isomorphism," 2026.

[3] A. Pisani, "Structured self-information: A prime coordinate decomposition of Shannon's information measure," 2026 (draft).

[4] E. L. Post, "Introduction to a general theory of elementary propositions," *Amer. J. Math.*, vol. 43, no. 3, pp. 163–185, 1921.

[5] J. Łukasiewicz, "O logice trójwartościowej," *Ruch Filozoficzny*, vol. 5, pp. 170–171, 1920.

[6] N. P. Brusentsov, "An experience in the design of computers with ternary number system," in *Small Digital Computer*, Sov. Radio, 1963.

[7] Y. Shen et al., "Deep learning with coherent nanophotonic circuits," *Nature Photonics*, vol. 11, pp. 441–446, 2017.

[8] X. Lin et al., "All-optical machine learning using diffractive deep neural networks," *Science*, vol. 361, pp. 1004–1008, 2018.

---

## Appendix A: Computational Results Summary

| Test | States ($q$) | Modulus ($m$) | Functions tested | Correct | Method |
|------|:-----------:|:------------:|:---------------:|:-------:|--------|
| Binary gates | 2 | 3 | 4 (all standard) | 4/4 | Exhaustive |
| Ternary 1-input | 3 | 7 | 27 (all) | 27/27 | Exhaustive |
| Ternary 2-input | 3 | 19 | 500 (sampled) | 500/500 | Random |
| Quaternary 1-input | 4 | 5 | 256 (all) | 256/256 | Exhaustive |
| Quinary 1-input | 5 | 11 | 500 (sampled) | 500/500 | Random |

## Appendix B: Notation

| Symbol | Meaning |
|--------|---------|
| $\chi$ | Dirichlet character |
| $\chi_0$ | Trivial (principal) character |
| $\mu(n)$ | Möbius function |
| $\omega_q$ | Primitive $q$-th root of unity: $e^{2\pi i/q}$ |
| $\varphi(q)$ | Euler's totient function |
| $L(s, \chi)$ | Dirichlet $L$-function |
| $[n \mid x]$ | Divisibility indicator: 1 if $n \mid x$, else 0 |
| $O_n$ | Database output at address $n$ |
| $\hat{F}_j$ | Fourier coefficient for character $\chi_j$ |
| $\eta$ | Encoding efficiency: $q / \varphi(m)$ |
