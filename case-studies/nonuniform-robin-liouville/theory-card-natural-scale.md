# Theory Card A — Nonuniform Natural-Scale Robin Diffusion

## Identity and provenance

- Theory ID: \`TD-NS-ROBIN\`
- Source manuscript: *Crossing and Recrossing of Cumulative Capture Probabilities in One-Dimensional Robin Diffusion*
- Source repository: \`lm846802297-bit/robin-capture-jsp\` (private)
- Authoritative PDF SHA-256: \`52b4865f78bee6a366690dfb787534c1a540d5e091120a84b8ed4d378f976f58\`
- Working TeX SHA-256: \`5dd557ebc9e16af0aed12c4fac291adf5a03b0a90e8df73a91b744771b4aa7c9\`
- Source repository snapshot inspected: \`747e54eb182abdc384bd535901b1e2e8545db702\`
- Relevant source locations: §1–§3, Theorems 1–3, Proposition “Recrossing with positive leading flux”; see archived manuscript PDF/TeX.

## Formal representation

On \(I=(0,1)\), the source manuscript defines a natural-scale diffusion with smooth positive speed density \(m(x)\). Its backward generator is

\[
\mathcal A_m f=m(x)^{-1}f''.
\]

The killed generator has domain

\[
D(\mathcal A_m)=
\left\{f\in H^2(0,1):
f'(0)=af(0),\quad f'(1)=-bf(1)\right\},
\]

where \(0<a<b<\infty\). The associated positive operator is

\[
K_m=-\mathcal A_m=-m^{-1}\frac{d^2}{dx^2}
\]

on the weighted Hilbert space

\[
\mathcal H_m=L^2((0,1),m(x)\,dx).
\]

Its quadratic form is

\[
q_m[f]=
\int_0^1|f'(x)|^2\,dx
+a|f(0)|^2+b|f(1)|^2,
\qquad f\in H^1(0,1).
\]

For positive \(a,b\), this form is nonnegative.

## Theory-card fields

| Component | Record |
|---|---|
| Signature \(\Sigma_T\) | Interval \(I\), state \(x\), speed density \(m(x)\), wall reactivities \(a,b\), generator \(\mathcal A_m\), capture observables \(A_L,A_R\) |
| Assumptions \(A_T\) | \(m\in C^2([0,1])\), \(m(x)>0\); finite \(0<a<b\); interior point release \(y\); independent exponential local-time capture thresholds |
| Model class \(\mathcal M_T\) | One-dimensional diffusion in natural scale, with spatially varying speed density and partially reactive endpoints |
| Observables \(O_T\) | \(A_L(t,y)\), \(A_R(t,y)\), \(\Delta=A_R-A_L\), \(J=\partial_t\Delta\), terminal splitting probability |
| Interpretation \(J_T\) | Wall-resolved cumulative probabilities of first capture |
| Boundary/validity \(B_T\) | \(f'(0)=af(0)\), \(f'(1)=-bf(1)\); speed density is positive and smooth |
| Provenance \(P_T\) | Archived manuscript PDF and TeX with hashes above |

## Source results relevant to this comparison

1. **Theorem 1, homogeneous case:** for constant \(m\), the stronger-wall/ weaker-wall cumulative difference has an explicit release-position threshold; any crossing is unique and strictly upward.
2. **Theorem 2, symmetric nonuniform class:** the one-crossing theorem extends when \(m(x)=m(1-x)\), the right-half profile is even about its quarter point, and the contrast condition
   \[
   \sqrt{\frac{\min m}{\max m}}\ge 2\sqrt2-2
   \]
   holds.
3. **Theorem 3, cosine family:** for every \(0<\epsilon<1\), the globally symmetric profile
   \[
   m_\epsilon(x)=1+\epsilon\cos(2\pi x)
   \]
   admits finite \(0<a<b\) and an initial point \(y<y_\infty<1/2\) for which \(\Delta\) has successive signs \((-,+,-)\).
4. **Weak-modulation asymptotics:** for the cosine family, the source derives
   \[
   s_0=\frac{\epsilon}{4}+O(\epsilon^2),
   \qquad
   M_{\rm crit}=\frac{3}{4s_0}
   =\frac{3}{\epsilon}+O(1)
   \]
   for the choice \(a=M,\ b=2M\).
5. **Recrossing with positive leading flux:** the manuscript also gives a smooth positive symmetric speed-density example in which \(\Delta\) recrosses even though the leading late-time flux is positive. Thus the leading-mode reversal criterion is not a complete criterion for all intermediate-time recrossings.

## Scope

The Liouville comparison in this case study uses the cosine family. The general smooth positive \(m\) transformation is derived, but no claim is made that the cosine potential formula alone classifies every profile in the manuscript.
