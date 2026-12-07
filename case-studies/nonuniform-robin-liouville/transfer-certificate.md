# Transfer Certificate — Natural-Scale Robin Diffusion to Effective Schrödinger Operator

## A. Claim identity

- Certificate ID: \`TC-NS-LIOUVILLE-001\`
- Source theory: \`TD-NS-ROBIN\`
- Target theory: \`TQ-LIOUVILLE-ROBIN\`
- Scope: smooth positive speed density on a finite interval, real separated Robin boundary conditions.

## B. Exact mapping

Let

\[
K_m=-m(x)^{-1}\frac{d^2}{dx^2}
\]

on \(L^2(m(x)dx)\), with \(f'(0)=af(0)\) and \(f'(1)=-bf(1)\). Define

\[
s(x)=\int_0^x\sqrt{m(u)}\,du,\qquad
(Uf)(s)=m(x(s))^{1/4}f(x(s)).
\]

Then \(U\) is unitary and

\[
UK_mU^{-1}
=
-\frac{d^2}{ds^2}+V_m(s),
\]

where

\[
V_m(s(x))
=
\frac{m''(x)}{4m(x)^2}
-\frac{5m'(x)^2}{16m(x)^3}.
\]

The transformed boundary parameters are

\[
a_{\rm eff}
=
\frac{a}{\sqrt{m(0)}}+\frac{m'(0)}{4m(0)^{3/2}},
\qquad
b_{\rm eff}
=
\frac{b}{\sqrt{m(1)}}-\frac{m'(1)}{4m(1)^{3/2}}.
\]

## C. Authorized transfer

The unitary equivalence authorizes transfer of:
- eigenvalues and multiplicities;
- eigenfunction structure under \(U\);
- spectral ordering and min–max inequalities;
- resolvent identities;
- heat-semigroup identities;
- spectral inequalities such as the source's leading-mode ordering criterion, after transforming the half-interval solutions and boundary parameters.

## D. Cosine-family modal threshold

For \(m_\epsilon(x)=1+\epsilon\cos(2\pi x)\), the endpoint derivatives vanish. Let \(\ell_h=\int_{1/2}^1\sqrt{m_\epsilon(x)}dx\). At the first DN eigenvalue \(\gamma\), define Schrödinger fundamental solutions \(\widetilde C,\widetilde S\) from the midpoint initial data \((1,0)\) and \((0,1)\). Then

\[
s_0=
\frac{\widetilde S(\ell_h)\widetilde C(\ell_h)}
{\sqrt{1+\epsilon}}.
\]

The source criterion

\[
\frac1a+\frac1b<2s_0
\]

is exactly equivalent to

\[
\frac1{a_{\rm eff}}+\frac1{b_{\rm eff}}
<
2\widetilde S(\ell_h)\widetilde C(\ell_h).
\]

For \(a=M,b=2M\), this gives
\(M_{\rm eff}>3/(4\widetilde s_0)\), where
\(M_{\rm eff}=M/\sqrt{1+\epsilon}\) and
\(\widetilde s_0=\widetilde S(\ell_h)\widetilde C(\ell_h)\).


The transformed threshold also admits a boundary-impedance form. At the first DN eigenvalue, define

\[
\mathcal Z_N(\gamma)=
\frac{\widetilde C(\ell_h,\gamma)}
{\widetilde C'(\ell_h,\gamma)}.
\]

The Wronskian identity and \(\widetilde S'(\ell_h,\gamma)=0\) imply
\(\mathcal Z_N=-\widetilde S(\ell_h)\widetilde C(\ell_h)\). Thus

\[
\frac1{a_{\rm eff}}+\frac1{b_{\rm eff}}
<-2\mathcal Z_N(\gamma).
\]

This is an equivalent boundary-response representation of the source modal criterion.

## E. Explicitly rejected transfer

The diffusion wall-capture probabilities and their crossing count are not identified with real-time quantum probabilities. The self-adjoint real-Robin quantum Hamiltonian has zero endpoint probability current. The exact correspondence is at the operator, spectral, resolvent, and heat-semigroup level; boundary capture functionals require their own transformed definitions.

## F. Evidence status

| Obligation | Status |
|---|---|
| Liouville coordinate and unitary norm | MAPPING_CHECKED |
| Effective potential formula | DERIVED |
| Transformed Robin boundary parameters | DERIVED |
| Cosine-profile potential and endpoint values | COMPUTED |
| Differential operator conjugation on test function | NUMERICALLY_CHECKED |
| Robin endpoint identities on test function | NUMERICALLY_CHECKED |
| Modal threshold transformation | DERIVED from source criterion and explicit fundamental-solution scaling |
| New theorem | NOT CLAIMED |
| Independent human review | OPEN |

## G. Final disposition

The nonuniform natural-scale diffusion operator is unitarily equivalent to an effective Schrödinger operator with potential \(V_m\) and transformed Robin parameters. The source's modal-reversal condition has an exact transformed form for the cosine family. The physical capture interpretation remains attached to the diffusion model.
