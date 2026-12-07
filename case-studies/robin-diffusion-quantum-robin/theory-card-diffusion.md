# Theory Card A — Homogeneous Robin Diffusion

## Identity and provenance

- Theory ID: \`TD-ROBIN-HOM\`
- Source: *Crossing and Recrossing of Cumulative Capture Probabilities in One-Dimensional Robin Diffusion*
- Source repository: \`lm846802297-bit/robin-capture-jsp\` (private)
- Author/version: user's archived 2026 JSP submission package
- Authoritative manuscript artifact: \`Robin_Capture_JSP.pdf\`
- PDF SHA-256: \`52b4865f78bee6a366690dfb787534c1a540d5e091120a84b8ed4d378f976f58\`
- Working TeX extraction SHA-256: \`5dd557ebc9e16af0aed12c4fac291adf5a03b0a90e8df73a91b744771b4aa7c9\`
- Relevant locations: manuscript §2, Theorem 1; source TeX lines 32–50.
- Related archive commit inspected: \`747e54eb182abdc384bd535901b1e2e8545db702\`

## Formal representation

For the positive-crossing theorem, restrict to homogeneous diffusion $D(x)=D>0$ on $I=(0,1)$. The backward generator is

\[
\mathcal A_D f=D f'',\qquad
D(\mathcal A_D)=\{f\in H^2(0,1): f'(0)=a f(0),\ f'(1)=-b f(1)\},
\]

with finite $0<a<b$. The killed diffusion is represented by a sub-Markov semigroup.

Define the positive Robin Laplacian

\[
L_{a,b}=-\frac{d^2}{dx^2}
\]

on the same operator domain. Then

\[
\mathcal A_D=-D L_{a,b},\qquad
K_D:=-\mathcal A_D=D L_{a,b}.
\]

For the homogeneous case, the speed-density Hilbert space $L^2((0,1),m\,dx)$, with $m=1/D$, differs from $L^2(0,1;dx)$ only by a constant weight.

## Theory-card fields

| Component | Record |
|---|---|
| Signature $\Sigma_T$ | Interval $I=(0,1)$; state $x$; diffusivity $D$; wall parameters $a,b$; backward generator $\mathcal A_D$; cumulative first-capture observables $A_L,A_R$ |
| Assumptions $A_T$ | $D>0$ constant; $0<a<b<\infty$; point release $y\in(0,1)$; independent exponential local-time thresholds at the two walls |
| Model class $\mathcal M_T$ | One-dimensional killed diffusion with homogeneous interior diffusivity and partially reactive endpoints |
| Observables $O_T$ | Wall-resolved cumulative first-capture probabilities $A_L(t,y), A_R(t,y)$; $\Delta=A_R-A_L$; $J=\partial_t\Delta$; terminal splitting probability |
| Interpretation $J_T$ | $A_L,A_R$ are probabilities of first capture at the respective reactive wall by time $t$ |
| Boundary/validity $B_T$ | Backward Robin domain $f'(0)=af(0)$, $f'(1)=-bf(1)$; finite positive wall reactivities; homogeneous theorem applies to constant $D$ |
| Provenance $P_T$ | Archived manuscript PDF and private repository; exact PDF hash above |

## Principal result relevant to this comparison

Let

\[
y_\infty=\frac{1-1/a+1/b}{2}.
\]

For $0<y<1/2$, Theorem 1 states that $\Delta(t,y)$ has exactly one positive-time zero if $y>y_\infty$, and the crossing is strictly upward ($J>0$). If $y\le y_\infty$, then $\Delta(t,y)<0$ for every positive finite time. If $y\ge 1/2$, then $\Delta(t,y)>0$ for every positive time.

## Explicit model distinction

The manuscript's nonuniform natural-scale generator is

\[
\mathcal A_{\rm NS}f=D(x)f''.
\]

It is distinct, for nonconstant $D$, from the Fick backward generator

\[
\mathcal A_{\rm Fick}f=\partial_x(D(x)f')
=D(x)f''+D'(x)f'.
\]

This distinction is part of the source theory's own model definition and is used as a negative control in the pilot.

## Unknowns / scope

- The comparison below deliberately concerns the homogeneous constant-$D$ theorem.
- No claim is made here about a quantum correspondence for the nonuniform natural-scale model.
- The physical interpretation of the boundary coefficients remains diffusion-specific even when their mathematical values are reused in a quantum operator domain.
