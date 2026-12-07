# Theory Card B — Liouville-Transformed Schrödinger Operator

## Identity and provenance

- Theory ID: \`TQ-LIOUVILLE-ROBIN\`
- Mathematical object: one-dimensional Schrödinger operator obtained by the Liouville transformation of the natural-scale Robin diffusion operator.
- Primary source for the general transformation: Natanael Karjanto and Peter Sadhani, “Unraveling the Complexity of Inverting the Sturm–Liouville Boundary Value Problem to Its Canonical Form,” *Mathematics* 12 (2024), 1329, DOI: 10.3390/math12091329.
- Exact source location: Theorem 1, equations (7)–(9), including transformed boundary conditions and weighted-norm identity.
- Source URL: https://doi.org/10.3390/math12091329

## Liouville coordinate and unitary map

Define the optical coordinate

\[
s(x)=\int_0^x\sqrt{m(u)}\,du,
\qquad
\ell=s(1).
\]

Let \(x=x(s)\) be its inverse and define

\[
(Uf)(s)=\psi(s)=m(x(s))^{1/4}f(x(s)).
\]

Then

\[
\int_0^\ell|\psi(s)|^2\,ds
=
\int_0^1m(x)|f(x)|^2\,dx,
\]

so \(U:\mathcal H_m\to L^2(0,\ell;ds)\) is unitary.

## Effective potential

The positive diffusion operator transforms as

\[
UK_mU^{-1}
=
-\frac{d^2}{ds^2}+V_m(s),
\]

where

\[
\boxed{
V_m(s(x))
=
\frac{m''(x)}{4m(x)^2}
-\frac{5[m'(x)]^2}{16m(x)^3}.
}
\]

The transformed differential expression is a Schrödinger operator. The potential is determined by the speed density and its first two spatial derivatives.

## Transformed Robin boundary conditions

The original conditions \(f'(0)=af(0)\), \(f'(1)=-bf(1)\) become

\[
\psi'(0)=a_{\rm eff}\psi(0),
\qquad
\psi'(\ell)=-b_{\rm eff}\psi(\ell),
\]

with

\[
a_{\rm eff}
=
\frac{a}{\sqrt{m(0)}}
+\frac{m'(0)}{4m(0)^{3/2}},
\]

\[
b_{\rm eff}
=
\frac{b}{\sqrt{m(1)}}
-\frac{m'(1)}{4m(1)^{3/2}}.
\]

These coefficients are real. They need not both be positive for a general \(m\); the full transformed operator remains unitarily equivalent to the nonnegative original operator.

## Operator and semigroup correspondence

Writing

\[
\widetilde K_m=-\partial_s^2+V_m(s),
\]

the exact relation is

\[
\boxed{UK_mU^{-1}=\widetilde K_m.}
\]

Consequently,

\[
Ue^{-tK_m}U^{-1}=e^{-t\widetilde K_m}.
\]

All spectral data, eigenvalue multiplicities, eigenvalue ordering, min–max inequalities, and heat-semigroup identities transfer exactly.

After nondimensionalization, an effective quantum Hamiltonian can be defined as \(H_{\rm eff}=E_*\widetilde K_m\), with energy scale \(E_*>0\). Its imaginary-time semigroup matches the diffusion semigroup after the corresponding time rescaling. This operator representation does not identify the diffusion capture probabilities with real-time quantum probabilities.

## Cosine-profile specialization

For

\[
m_\epsilon(x)=1+\epsilon\cos(2\pi x),
\qquad 0<\epsilon<1,
\]

the profile is reflection symmetric and \(m_\epsilon'(0)=m_\epsilon'(1)=0\). Hence

\[
a_{\rm eff}=\frac{a}{\sqrt{1+\epsilon}},
\qquad
b_{\rm eff}=\frac{b}{\sqrt{1+\epsilon}}.
\]

The optical interval length is

\[
\ell_\epsilon
=
\int_0^1\sqrt{1+\epsilon\cos(2\pi x)}\,dx
=
\frac{2\sqrt{1+\epsilon}}{\pi}
E\!\left(\frac{2\epsilon}{1+\epsilon}\right),
\]

where \(E(q)\) is the complete elliptic integral of the second kind using parameter \(q\).

Writing \(c=\cos(2\pi x)\), the effective potential is

\[
\boxed{
V_\epsilon(s(x))
=
\frac{\pi^2\epsilon(\epsilon c^2-4c-5\epsilon)}
{4(1+\epsilon c)^3}.
}
\]

For the benchmark \(\epsilon=0.15\), it is symmetric about the optical midpoint and increases monotonically from the endpoints to the center. Its endpoint and midpoint values are

\[
V_\epsilon(0)=-\frac{\pi^2\epsilon}{(1+\epsilon)^2},
\qquad
V_\epsilon(1/2)=\frac{\pi^2\epsilon}{(1-\epsilon)^2}.
\]

The transformed operator remains nonnegative by unitary equivalence, even though the effective potential has negative endpoint values.
