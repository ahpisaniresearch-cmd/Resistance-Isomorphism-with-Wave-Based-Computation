# Wave Computation via Dirichlet Characters
### A Mathematical Framework for Arbitrary Discrete Function Computation via Wave Interference

**Alexander Pisani**  
Independent Researcher, Sydney, Australia  
a.h.pisani.research@gmail.com

---

## Overview

This repository contains the research papers, simulation code, and system architecture documents for a novel computational framework in which **arbitrary discrete functions are computed by wave interference**.

The core insight is that the Fourier theory of finite abelian groups — specifically, Dirichlet characters — maps precisely onto the physical properties of any coherent wave medium. Character values become signal phases. Fourier coefficients become source amplitudes. Character orthogonality becomes destructive interference. Function evaluation becomes phase detection. The result is a physically realisable, functionally complete computational architecture that is **medium-agnostic**: it applies equally to electromagnetic waves (optical or RF), acoustic waves, superconducting microwave circuits, and AC electrical signals.

The work spans five papers, two Python simulation packages, and a detailed system architecture document. Two provisional patents have been filed in Australia covering specific apparatus embodiments.

---

## Repository Structure

```
.
├── Papers
│   ├── Paper1_Resistance_Isomorphism.pdf
│   ├── Paper2_Natural_OS_Master_Equation.md
│   ├── Paper3_Structured_Self_Information_DRAFT.md
│   ├── paper4-multi-state-wave-computation.md
│   └── paper5_spectral_temporal_encoding_DRAFT_1_.md
│
├── Simulation
│   ├── wave_engine.py
│   └── photonic_processor.py
│
└── Architecture
    └── photonic_wave_computer_system_doc.md
```

---

## The Research Programme

The five papers form a cumulative series. Each builds on the last, moving from pure number theory through Boolean logic, information theory, multi-state wave computation, and finally physical encoding.

---

### Paper 1 — The Resistance Isomorphism
**File:** `Paper1_Resistance_Isomorphism.pdf`

The starting point: a structural isomorphism between parallel electrical resistance and the multiplicative arithmetic of positive integers. Under this isomorphism, parallel combination of resistors corresponds to the product formula for Dirichlet series, and the resistance structure of a network encodes number-theoretic properties of the integers labelling its components.

This paper establishes the algebraic vocabulary — multiplicative functions, Dirichlet convolution, the Möbius function — that all subsequent papers rely on.

---

### Paper 2 — The Natural Operating System: Boolean Computation via Möbius Inversion
**File:** `Paper2_Natural_OS_Master_Equation.md`

The first computational result. Boolean logic emerges from the multiplicative structure of the integers via the **Möbius function** without requiring any external conditional logic.

Inputs are encoded as sets of primes. Programs are stored at squarefree integer addresses. Program activation is governed by divisibility. The Möbius signs automatically implement inclusion-exclusion for Boolean logic. The entire architecture is governed by a single **master equation**:

$$y(S) = \sum_{n \in D} \mu(n) \cdot O_n \cdot [n \mid S] \cdot P_n(S)$$

The paper proves that NOT, AND, OR, and NAND gates are all implementable as database programs. Since NAND is functionally complete, any Boolean function can be realised within the framework. A supplementary result connects the architecture to the Euler product $R(S) = \prod_{p \in S}(1 - 1/p^2)$, which is itself a program in the master equation.

**Relevant simulation code:** `wave_engine.py` (binary gate verification)

---

### Paper 3 — Structured Self-Information: A Prime Coordinate Decomposition of Shannon's Measure
**File:** `Paper3_Structured_Self_Information_DRAFT.md`  
*(Draft)*

An information-theoretic interlude. Shannon's self-information $h(1/n) = \ln(n)$ assigns a scalar cost to events. This paper shows that scalar admits a **unique decomposition** into independent components along the prime dimensions of $n$ — the *information spectrum* $\sigma(n)$, whose $p$-th component is $a_p \ln(p)$ where $a_p$ is the exponent of $p$ in the factorisation of $n$.

The key result is a structural conservation law: the information identity $h(a) + h(b) = h(\gcd(a,b)) + h(\text{lcm}(a,b))$ becomes exact component-by-component, meaning information is neither created nor destroyed when two integers are decomposed into their shared and combined structure. This is not merely an analogy — it is the same identity that later appears as conservation of pulse energy in the physical wave encoding of Paper 5.

---

### Paper 4 — Multi-State Wave Computation via Dirichlet Characters
**File:** `paper4-multi-state-wave-computation.md`

The central result of the programme. The binary Möbius architecture of Paper 2 is generalised to **arbitrary $q$-state computation** by replacing the Möbius function $\mu(n) \in \{-1, 0, +1\}$ with Dirichlet characters $\chi(n)$ of order $q$, whose values are $q$-th roots of unity.

The paper proves that for any $q \geq 2$ and any number of inputs $k$, **every function** $f: \{0,\ldots,q-1\}^k \to \{0,\ldots,q-1\}$ is computable by character-weighted wave superposition. This is the **functional completeness theorem** — the architecture can compute anything that a $q$-valued logic system can compute.

A second major result is the **polynomial cascade theorem**: when the output of one gate feeds the input of another, the composed gate's output is a polynomial of degree at most $q-1$ in the first gate's complex output. For binary computation ($q = 2$), this polynomial is degree 1 — purely linear — meaning that arbitrarily deep binary circuits can be built as a single passive linear interference network with no nonlinear elements required anywhere.

The paper also introduces the **physical implementation hierarchy**: water waves support binary computation only (real amplitude); electromagnetic waves natively support arbitrary $q$-state computation via complex amplitude and continuous phase.

All results are computationally verified: all 27 single-input ternary functions, all 256 single-input quaternary functions, and large samples of multi-input gates are confirmed by wave simulation.

**Relevant simulation code:** `wave_engine.py`, `photonic_processor.py`

---

### Paper 5 — Spectral-Temporal Wave Encoding
**File:** `paper5_spectral_temporal_encoding_DRAFT_1_.md`  
*(Draft)*

The information spectrum of Paper 3 is given a faithful **physical realisation** as a multi-wavelength electromagnetic pulse packet. Each prime $p$ is assigned a distinct wavelength channel $\lambda_p$. Each exponent $v_p(n)$ is encoded as pulse duration $v_p(n) \cdot \tau$ in that channel. The resulting wave packet *is* the number $n$, represented not as a symbol but as a physical object whose measurable properties are the prime coordinates of $n$.

Under this encoding, the divisibility lattice operations become physical measurements: **GCD is temporal overlap** (componentwise minimum of pulse durations) and **LCM is temporal union** (componentwise maximum). No gates, no interference, no computation — the physics of overlapping wave packets performs the lattice operations directly.

This multi-wavelength scheme also resolves the exponential scaling problem of the single-wavelength architecture: $k$ inputs require $O(k)$ wave sources (linear) rather than $O(q^k)$ (exponential). The paper concludes by connecting the encoding to an economic analogy: the choice of wavelength channels is a *knowledge investment* — operations involving pre-invested primes are free (linear wave physics), while operations involving non-invested primes incur a cost (nonlinear frequency mixing).

**Relevant simulation code:** `photonic_processor.py`

---

## Simulation Code

### `wave_engine.py`
The core electromagnetic wave simulation engine. Models each signal source as a point emitter with controllable complex amplitude (magnitude and phase). Key components:

- `WaveSource` — individual coherent source with frequency, phase, and amplitude
- `compute_field` / `measure_at_point` — field superposition at arbitrary locations
- `detect_phase_state(z, q)` — maps a complex resultant to the nearest $q$-th root of unity (the output state)
- `arrange_sources_arc` / `arrange_sources_line` — source geometry helpers for equal-path-length configurations
- Gate verification routines for binary and ternary function spaces

### `photonic_processor.py`
A full architectural simulation of the photonic wave computer, including state storage (ring registers), loss compensation (EDFA), and conditional control. Key components:

- `EDFA` — inline amplifier model with phase-noise simulation
- `Register` — fibre ring cavity storing a $q$-state value as a phase; supports SET, HOLD, COMPUTE, and READ operations
- `PhotonicProcessor` — orchestrates multiple registers and gate applications
- Demo routines: `demo_basic()`, `demo_conditional()`, `demo_loop()`, `demo_minsky()`, `demo_edfa_longevity()`
- `interactive_repl()` — command-line interface for live experimentation

---

## System Architecture Document

**File:** `photonic_wave_computer_system_doc.md`

A comprehensive engineering reference covering the complete photonic wave computer architecture: the ring register design, EDFA integration, gate timing, multi-register coupling, conditional branching (interferometric jump-if-zero), Turing completeness via Minsky counter machine primitives, and implementation specifications for optical telecommunications hardware. This document bridges the mathematical papers and physical prototype design.

---

## Patent Notice

Two provisional patent applications have been filed in Australia under the *Patents Act 1990* (Cth). The patents cover specific apparatus and method embodiments of the wave computation framework and are not included in this repository. A brief description of each patented system is given below for context.

---

### Patent 1 — Photonic Wave Processor

**Title:** *Photonic Wave Processor: A Method and Apparatus for Multi-State Computation via Electromagnetic Wave Interference Using Dirichlet Character Encoding*

This patent covers the photonic (optical) implementation of the wave computation architecture. The claimed invention includes:

**The ring register (optical latch).** A fibre ring cavity in which a circulating electromagnetic pulse stores a $q$-state computational value in its phase (as a $q$-th root of unity). The register supports four operations — SET, HOLD, COMPUTE, and READ — all performed optically without electronic conversion of the phase state. Loss is compensated by an inline erbium-doped fibre amplifier (EDFA) that restores pulse amplitude without disturbing the encoded phase.

**Functional completeness by character superposition.** A method of encoding computational inputs as residues in the multiplicative group $(\mathbb{Z}/m\mathbb{Z})^*$ and computing arbitrary $q$-state logic functions by superposition of electromagnetic wave sources weighted by Dirichlet character Fourier coefficients. For any $q \geq 2$ and any target function, the Fourier inversion theorem guarantees that the correct coefficient set exists.

**Polynomial cascading.** A method of feeding gate outputs into subsequent gate inputs via polynomial evaluation in the complex wave amplitude. For binary computation ($q = 2$), the cascade is purely linear (degree 1), enabling arbitrarily deep binary circuits as passive optical networks requiring no nonlinear elements. For ternary and higher-order computation, second-harmonic (or higher-harmonic) generation provides the required nonlinear cascade step.

**Interferometric conditional branching.** A method of implementing jump-if-zero without electronic phase measurement. A polynomial state-indicator function — whose proof of correctness follows from character orthogonality — produces amplitude 1 when the input state equals the target and amplitude 0 (perfect extinction) for all other states, enabling branch decisions entirely within the optical domain.

**Multi-wavelength encoding.** A scheme in which each prime factor of an encoded integer is assigned a distinct wavelength channel and each exponent is encoded as pulse duration, achieving linear (rather than exponential) scaling in the number of inputs. Under this encoding, GCD and LCM become physical measurements of temporal pulse overlap and union respectively.

**Coupled registers.** A mechanism in which the phase state of one ring register controls the gate function applied to another, enabling conditional computation entirely optically.

The system is Turing complete: the ring register implements Minsky counter machine primitives (INCREMENT, DECREMENT, JUMP-IF-ZERO), and a two-counter Minsky machine is sufficient for universal computation.

---

### Patent 2 — AC Fourier Co-Processor

**Title:** *Method and Apparatus for Computing Arbitrary Functions over Finite Algebraic Groups Using Analog Phase Superposition of Alternating Current Signals Weighted by Dirichlet Character Coefficients*

This patent covers the AC electrical circuit implementation of the same mathematical framework. Where the photonic patent realises the architecture in coherent light, this patent realises it in phase-controlled alternating current signals — a medium accessible with standard electronic components.

**Core principle.** A fixed analog circuit (AC sources, a resistive summing network, and a phase detector) computes any function $f: \{0,\ldots,q-1\} \to \{0,\ldots,q-1\}$ by programming the amplitude and phase coefficients of the sources according to the Dirichlet character Fourier decomposition of $f$. No hardware reconfiguration, no gate topology changes, and no digital logic in the signal path — the function is selected entirely by coefficient values.

**Five claimed embodiments:**

1. **Binary AC co-processor.** Two DDS signal sources and a resistive summing amplifier compute any of the 16 binary functions $\{0,1\}^2 \to \{0,1\}$ by programming two complex coefficients. Gate switching time is limited only by DDS reprogramming speed (typically under 1 microsecond).

2. **Ternary AC co-processor.** Four DDS sources (using characters mod 5) compute any of the 19,683 possible ternary two-input functions. An analog multiplier provides the degree-2 polynomial term required for gate cascading.

3. **Fourier transform co-processor for NTT acceleration.** The character superposition inherently performs a number-theoretic transform (NTT) — the core operation in post-quantum cryptographic schemes such as CRYSTALS-Kyber and CRYSTALS-Dilithium. The transform is computed in a single carrier cycle (analog, parallel) rather than $O(N \log N)$ sequential digital steps.

4. **Linear cascade network.** Multiple binary co-processor stages connected in series via resistive networks with no intermediate digitisation. Because binary cascading is linear (degree 1), the entire multi-gate computation is a single passive interference network. For a 10-stage computation on a PCB, total propagation delay is under 1 nanosecond — the computation completes without any clock.

5. **Self-clocking counter.** A single AC co-processor with its output fed back to its input through a delay element. The feedback implements a fixed cyclic function; the state cycles through all $q$ values with period equal to $q$ loop transits. Multiple independent carrier-frequency channels in the same feedback loop produce a composite system whose recurrence period is the LCM of the individual channel periods.

---

## Relationship Between the Papers and Patents

The papers establish the mathematical framework; the patents claim specific apparatus embodiments. The table below shows the correspondence:

| Concept | Paper | Patent |
|---|---|---|
| Resistance isomorphism, Möbius arithmetic | Paper 1 | Foundation |
| Boolean computation, master equation | Paper 2 | Foundation |
| Information spectrum, conservation law | Paper 3 | Foundation |
| Functional completeness, cascade theorem | Paper 4 | Both patents (core claim) |
| Multi-wavelength encoding, linear scaling | Paper 5 | Photonic patent (multi-wavelength encoding claim) |
| Ring register, EDFA, optical latch | System doc | Photonic patent |
| AC DDS embodiments, NTT acceleration | — | AC Fourier co-processor patent |

---

## Status

All papers are research drafts. The mathematical results are complete and computationally verified. The simulation code is functional. Physical prototypes are in preparation, targeting an AC/RF breadboard build for near-term experimental validation. A university optics lab pitch is in development for the photonic embodiment.

---

## Citation

If you use this work, please cite the relevant paper(s). Formal citations will be updated as papers are finalised for submission.

> Pisani, A. (2026). *Multi-State Wave Computation via Dirichlet Characters.* Preprint.

> Pisani, A. & Claude (Anthropic). (2026). *The Photonic Wave Computer: A Complete Architecture for Multi-State Computation via Electromagnetic Wave Interference.* Technical document.

---

## Contact

Alexander Pisani  
a.h.pisani.research@gmail.com  
Sydney, Australia
