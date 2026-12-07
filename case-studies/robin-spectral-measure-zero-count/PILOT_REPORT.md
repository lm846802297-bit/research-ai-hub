# Research OS v1.1.0 Pilot — Spectral Measure and Robin Capture Crossing Count

**Date:** 2026-12-08  
**Skills:** literature-review, comparative-analysis, originality-assessment, theoretical-development, proof-verification  
**Status:** exact signed spectral measure and conditional zero-count proposition derived; finite sign variation for the full Robin coefficient sequence remains open.

## 1. Predeclared acceptance criteria

1. Recover the exact spectral expansion from the user's Robin manuscript.
2. Express the cumulative difference as a Laplace transform of a signed discrete spectral measure.
3. Identify a primary theorem that bounds transform zeros by sign variation.
4. Verify the kernel's ETP determinant explicitly.
5. State all convergence and finite-variation hypotheses.
6. Apply the theorem to the Robin spectral coefficients without asserting finite sign variation unless proved.
7. Compare with the closest literature and state the novelty boundary.
8. Archive the derivation and next decisive research question.

## 2. Source provenance

- User's source manuscript: *Crossing and Recrossing of Cumulative Capture Probabilities in One-Dimensional Robin Diffusion*.
- Source PDF SHA-256: \`52b4865f78bee6a366690dfb787534c1a540d5e091120a84b8ed4d378f976f58\`.
- Working TeX SHA-256: \`5dd557ebc9e16af0aed12c4fac291adf5a03b0a90e8df73a91b744771b4aa7c9\`.
- Source repository snapshot: \`747e54eb182abdc384bd535901b1e2e8545db702\`.
- Exact spectral formula: source manuscript Eq. (plot) in the spectral illustration section.
- Source result distinguishing leading-mode reversal from full recrossing: Proposition “Recrossing with positive leading flux” and its certified smooth example.

## 3. Derived representation

Define

\[
\beta_n(y)=
\frac{\varphi_n(y)[b\varphi_n(1)-a\varphi_n(0)]}{\lambda_n}.
\]

Then

\[
\Delta(t,y)=\Delta_\infty(y)-\sum_{n\ge1}\beta_n(y)e^{-\lambda_nt}
=\int e^{-\lambda t}\,d\mu_y(\lambda),
\]

where

\[
\mu_y=\Delta_\infty(y)\delta_0
-\sum_{n\ge1}\beta_n(y)\delta_{\lambda_n}.
\]

The coefficient signs are exactly the sign data entering the signed spectral measure.

## 4. ETP determinant and zero-count bound

Under \(z=-\lambda\),

\[
\Delta(t,y)=\int e^{tz}\,d\nu_y(z).
\]

For \(z_1<\cdots<z_m\),

\[
\det[\partial_t^{i-1}e^{tz_j}]_{i,j=1}^m
=e^{t\sum_jz_j}\prod_{i<j}(z_j-z_i)>0.
\]

Thus the exponential kernel is ETP of all orders in \(t\). Karlin's zero-count refinement gives, under the required absolute convergence and differentiability hypotheses,

\[
Z(\Delta)\le V(\mu_y),
\]

where zeros are counted with multiplicity and \(V(\mu_y)\) is the sign variation of the ordered spectral coefficient measure. For a locally exponentially integrable infinite measure, apply the result after shifting by any \(t_0>0\); the positive exponential weight does not change coefficient signs.

## 5. Application and decisive gap

This gives a rigorous conditional upper bound. It becomes a finite crossing bound only after establishing that the infinite sequence

\[
\Delta_\infty(y),-\beta_1(y),-\beta_2(y),\ldots
\]

has finitely many sign changes.

The manuscript's smooth counterexample already shows that at least a subleading mode can control the intermediate-time reversal while the leading late-time flux has the opposite sign. It does not establish a global finite-variation property for the full spectral coefficient sequence.

Therefore no universal finite crossing bound is claimed here.

## 6. Prior-art comparison

- Karlin (1964) establishes the ETP zero-count theorem \(Z(g)\le V(h)\), and treats absorption probabilities and diffusion first-passage functions.
- Voorhoeve (1979) studies zero bounds for exponential sums and exponential integrals.
- Weyl–Titchmarsh theory encodes Sturm–Liouville spectral data in boundary response functions and spectral measures.

The conditional Robin coefficient bound is a direct application of established variation-diminishing theory. The open problem is the model-specific asymptotic sign structure of the Robin spectral coefficients or a better finite-variation boundary-response representation.

## 7. Status

- Source formula recovered: yes.
- Signed spectral measure derived: yes.
- ETP determinant checked: yes.
- Conditional zero-count proposition: derived from Karlin's theorem.
- Finite variation of full Robin coefficients: not established.
- New universal theorem: not claimed.
- Numerical computation: not required for this analytic step.
- Independent human review: pending.

## 8. Next research milestone

Derive the high-frequency asymptotics of

\[
\beta_n(y)=
\frac{\varphi_n(y)[b\varphi_n(1)-a\varphi_n(0)]}{\lambda_n}
\]

for smooth positive speed density \(m\), real Robin parameters \(0<a<b\), and fixed interior release point \(y\).

Determine:
1. whether the coefficient sequence has infinitely many sign changes generically;
2. which symmetry or release-position conditions alter that sign pattern;
3. whether half-interval Dirichlet-to-Neumann or Weyl functions yield a grouped spectral representation with finite sign variation;
4. whether this can sharpen the existing one-crossing and recrossing theorems.

This is the next decisive mathematical task; it is not yet a completed result.
