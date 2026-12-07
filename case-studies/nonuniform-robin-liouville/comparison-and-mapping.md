# Comparative Analysis — Nonuniform Robin Diffusion and Effective Schrödinger Theory

## 1. Comparison question

Can the nonuniform natural-scale Robin diffusion operator from the capture-crossing manuscript be represented exactly as a one-dimensional Schrödinger operator, and what does that representation reveal about the paper's spectral recrossing mechanism?

## 2. Common mathematical structure

The diffusion eigenvalue problem is

\[
K_m f=\lambda f,
\qquad
K_m=-m^{-1}f'',
\]

or equivalently

\[
-f''=\lambda m(x)f.
\]

This is a regular weighted Sturm–Liouville problem with \(p(x)=1\), \(q(x)=0\), and weight \(r(x)=m(x)>0\).

The Liouville coordinate and dependent-variable transformation are

\[
s(x)=\int_0^x\sqrt{m(u)}\,du,
\qquad
\psi(s)=m(x(s))^{1/4}f(x(s)).
\]

The transformed equation is

\[
-\psi''(s)+V_m(s)\psi(s)=\lambda\psi(s),
\]

where

\[
V_m(s(x))
=
\frac{m''(x)}{4m(x)^2}
-\frac{5m'(x)^2}{16m(x)^3}.
\]

This is an exact unitary equivalence, not an approximation.

## 3. Boundary map

The original Robin conditions are

\[
f'(0)=af(0),\qquad f'(1)=-bf(1).
\]

The transformed conditions are

\[
\psi'(0)=a_{\rm eff}\psi(0),\qquad
\psi'(\ell)=-b_{\rm eff}\psi(\ell),
\]

with

\[
a_{\rm eff}
=
\frac{a}{\sqrt{m(0)}}+\frac{m'(0)}{4m(0)^{3/2}},
\qquad
b_{\rm eff}
=
\frac{b}{\sqrt{m(1)}}-\frac{m'(1)}{4m(1)^{3/2}}.
\]

The boundary correction terms are part of the Liouville map. Keeping only the factors \(a/\sqrt{m(0)}\) and \(b/\sqrt{m(1)}\) would be incorrect for a general speed density.

## 4. Cosine family and effective potential

For the source manuscript's recrossing family

\[
m_\epsilon(x)=1+\epsilon\cos(2\pi x),
\]

the endpoint derivatives vanish and the transformed Robin coefficients reduce to

\[
a_{\rm eff}=\frac{a}{\sqrt{1+\epsilon}},
\qquad
b_{\rm eff}=\frac{b}{\sqrt{1+\epsilon}}.
\]

The potential becomes

\[
V_\epsilon(s(x))
=
\frac{\pi^2\epsilon[\epsilon\cos^2(2\pi x)
-4\cos(2\pi x)-5\epsilon]}
{4[1+\epsilon\cos(2\pi x)]^3}.
\]

For \(\epsilon=0.15\), the benchmark calculation gives:

| Quantity | Value |
|---|---:|
| Optical interval length \(\ell_\epsilon\) | 0.9985862602986687 |
| Effective boundary scale \(1/\sqrt{1+\epsilon}\) | 0.9325048082403138 |
| \(V_\epsilon\) at either endpoint | -1.1194258299912319 |
| \(V_\epsilon\) at midpoint | 2.0490528168351614 |
| Minimum analytic bracket in \(dV/dc\) on \(c\in[-1,1]\) | 2.185 |

The derivative is

\[
\frac{dV}{dc}
=
-\frac{\pi^2\epsilon
(\epsilon^2c^2-10\epsilon c-15\epsilon^2+4)}
{4(1+\epsilon c)^4}.
\]

For \(\epsilon=0.15\), the bracket is bounded below by
\(4-10\epsilon-14\epsilon^2=2.185>0\). Thus \(dV/dc<0\), and because \(c=\cos(2\pi x)\) decreases on \(0<x<1/2\), the potential increases from the endpoint to the midpoint. Reflection symmetry gives the other half.

The resulting effective potential has two endpoint wells separated by a central barrier for this benchmark profile. This is a mathematical description of the transformed operator; it does not assign a real-time quantum capture process to the diffusion.

## 5. Mapping the modal-reversal criterion

The source manuscript's globally symmetric analysis defines the first half-interval DN eigenvalue \(\gamma\), the fundamental transfer solutions \(C,S\), and

\[
s_0=S_L(-\gamma)C_L(-\gamma).
\]

Its leading-flux criterion is

\[
\lambda_1>\gamma
\quad\Longleftrightarrow\quad
\frac1a+\frac1b<2s_0.
\]

For the cosine family, \(m'(1/2)=m'(1)=0\). Let \(\widetilde C,\widetilde S\) be the transformed Schrödinger fundamental solutions on the optical half interval \([0,\ell_h]\), initialized by

\[
\widetilde C(0)=1,\quad \widetilde C'(0)=0,
\qquad
\widetilde S(0)=0,\quad \widetilde S'(0)=1.
\]

At the DN eigenvalue \(\gamma\), the Liouville map gives

\[
s_0
=
\frac{\widetilde S(\ell_h)\widetilde C(\ell_h)}
{\sqrt{1+\epsilon}}.
\]

Since \(a_{\rm eff}=a/\sqrt{1+\epsilon}\) and
\(b_{\rm eff}=b/\sqrt{1+\epsilon}\), the criterion becomes

\[
\boxed{
\lambda_1>\gamma
\quad\Longleftrightarrow\quad
\frac1{a_{\rm eff}}+\frac1{b_{\rm eff}}
<
2\widetilde S(\ell_h)\widetilde C(\ell_h).
}
\]

This is the same spectral criterion expressed in the effective Schrödinger representation.

For \(a=M,\ b=2M\), define \(M_{\rm eff}=M/\sqrt{1+\epsilon}\). The source condition \(M>3/(4s_0)\) becomes

\[
M_{\rm eff}>
\frac{3}{4\widetilde s_0},
\qquad
\widetilde s_0=\widetilde S(\ell_h)\widetilde C(\ell_h).
\]

Using the source's weak-modulation result
\(s_0=\epsilon/4+O(\epsilon^2)\), one obtains

\[
\widetilde s_0
=\sqrt{1+\epsilon}\,s_0
=\frac{\epsilon}{4}+O(\epsilon^2),
\]

and hence

\[
M_{\rm eff,crit}=\frac{3}{\epsilon}+O(1).
\]

Thus the source's inverse-modulation scaling of the boundary reactivities is preserved in the effective quantum boundary parameters.


## 5A. Boundary-impedance form of the modal threshold

At the first DN eigenvalue \(\gamma\), let \(\widetilde C,\widetilde S\) be the effective Schrödinger fundamental solutions initialized at the midpoint by

\[
\widetilde C(0)=1,\quad \widetilde C'(0)=0,
\qquad
\widetilde S(0)=0,\quad \widetilde S'(0)=1.
\]

Their Wronskian is

\[
\widetilde C\,\widetilde S'
-\widetilde C'\,\widetilde S=1.
\]

At the DN eigenvalue, \(\widetilde S'(\ell_h)=0\), so

\[
-\widetilde C'(\ell_h)\widetilde S(\ell_h)=1.
\]

Define the Neumann-to-Dirichlet endpoint impedance

\[
\mathcal Z_N(\gamma)
=
\frac{\widetilde C(\ell_h,\gamma)}
{\widetilde C'(\ell_h,\gamma)}.
\]

The Wronskian identity gives

\[
\mathcal Z_N(\gamma)
=
-\widetilde S(\ell_h,\gamma)
 \widetilde C(\ell_h,\gamma).
\]

Consequently the leading-mode reversal threshold can be written as

\[
\boxed{
\frac1{a_{\rm eff}}+\frac1{b_{\rm eff}}
<
-2\mathcal Z_N(\gamma).
}
\]

This is a boundary-impedance representation of the source's modal criterion. It is derived from the source criterion and the transformed fundamental-solution Wronskian; it is not an independent new theorem.


## 6. What transfers and what remains diffusion-specific

**Exact transfer under the unitary map**
- eigenvalues and multiplicities;
- eigenfunction nodal structure;
- spectral ordering and gaps;
- min–max inequalities;
- resolvents and heat semigroups;
- the source's leading-mode spectral inequality, rewritten in transformed variables.

**Requires a separate observable map**
- wall-resolved capture probabilities;
- boundary capture fluxes;
- the sign of the cumulative capture difference as a physical probability statement.

The transformed operator gives an effective Schrödinger representation of the diffusion spectral problem. Its real-time self-adjoint quantum evolution has zero endpoint probability current, while the original diffusion has reactive boundary loss. The crossing theorem is therefore represented through the diffusion/imaginary-time semigroup and its boundary functionals, not as a real-time quantum capture theorem.

## 7. Important distinction: leading mode versus full recrossing

The source manuscript explicitly gives a second smooth symmetric profile for which the cumulative difference recrosses even though the leading late-time flux is positive. The source identifies a subleading spectral mode as responsible for the intermediate-time right-wall lead.

Therefore the transformed leading-mode threshold is a criterion for the leading flux sign. It is not a necessary-and-sufficient criterion for every intermediate-time recrossing. The full recrossing question depends on the complete spectral expansion and the corresponding transformed boundary functional.
