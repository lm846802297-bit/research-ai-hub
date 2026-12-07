# Spectral-Measure Representation of Robin Capture Crossings

## 1. Source spectral expansion

For the one-dimensional Robin capture model, the manuscript writes

\[
\Delta(t,y)=\Delta_\infty(y)
-\sum_{n\ge1}
\frac{\varphi_n(y)
[b\varphi_n(1)-a\varphi_n(0)]}{\lambda_n}
e^{-\lambda_n t},
\qquad t>0,
\]

where \(\lambda_n>0\) are the ordered eigenvalues of the positive killed generator and \(\varphi_n\) are the corresponding eigenfunctions normalized in the speed-measure Hilbert space.

Define

\[
\beta_n(y)=
\frac{\varphi_n(y)
[b\varphi_n(1)-a\varphi_n(0)]}{\lambda_n}.
\]

Then

\[
\Delta(t,y)=\Delta_\infty(y)-\sum_{n\ge1}\beta_n(y)e^{-\lambda_n t}.
\]

## 2. Signed spectral measure

Introduce the signed discrete measure on \([0,\infty)\)

\[
\boxed{
\mu_y
=
\Delta_\infty(y)\delta_0
-\sum_{n\ge1}\beta_n(y)\delta_{\lambda_n}.
}
\]

Whenever the spectral series converges absolutely,

\[
\boxed{
\Delta(t,y)=\int_{[0,\infty)}e^{-\lambda t}\,d\mu_y(\lambda).
}
\]

Thus every positive-time crossing of the cumulative capture difference is a zero of the Laplace transform of a signed spectral measure.

The atom at zero stores the terminal splitting difference. Each positive spectral atom stores one eigenmode's signed contribution.

## 3. Variation of the spectral measure

For an ordered signed discrete measure

\[
\mu=c_0\delta_0+\sum_{n\ge1}c_n\delta_{\lambda_n},
\qquad 0<\lambda_1<\lambda_2<\cdots,
\]

define \(V(\mu)\) as the number of sign changes in the ordered nonzero coefficient sequence \((c_0,c_1,c_2,\ldots)\), with zero coefficients omitted. For an infinite sequence, \(V(\mu)\) may be infinite.

For the Robin capture problem, the coefficient sequence is

\[
\left(
\Delta_\infty(y),
-\beta_1(y),
-\beta_2(y),\ldots
\right).
\]

## 4. Exponential kernel and extended total positivity

Push \(\mu\) forward under \(z=-\lambda\), obtaining a signed measure \(\nu\) on \((-\infty,0]\). Then

\[
\Delta(t,y)=\int_{(-\infty,0]}e^{tz}\,d\nu(z).
\]

For \(t>0\) and ordered distinct \(z_1<\cdots<z_m\), the confluent determinant of the kernel \(K(t,z)=e^{tz}\), with derivatives in \(t\), is

\[
\det\left[
\partial_t^{i-1}e^{tz_j}
\right]_{i,j=1}^m
=
e^{t\sum_{j=1}^m z_j}
\prod_{1\le i<j\le m}(z_j-z_i)>0.
\]

Hence \(e^{tz}\) is extended totally positive of every order in the \(t\)-variable. Karlin's variation-diminishing theorem for ETP kernels bounds the number of zeros, counting multiplicities, of the transform by the sign variation of the input signed measure, under the required absolute-convergence and differentiability hypotheses.

## 5. Conditional zero-count theorem

**Proposition (spectral sign-variation bound).** Suppose:

1. \(0<\lambda_1<\lambda_2<\cdots\) and \(\lambda_n\to\infty\);
2. \(\Delta(t)=c_0+\sum_{n\ge1}c_ne^{-\lambda_nt}\) converges absolutely and locally uniformly for every \(t>0\), together with the differentiability needed by the ETP variation-diminishing theorem;
3. the ordered coefficient sequence \((c_0,c_1,c_2,\ldots)\) has finite sign variation \(V<\infty\).

Then the number of positive zeros of \(\Delta\), counted with multiplicity on every interval \((t_0,\infty)\), is at most \(V\). If the source short-time asymptotics establish a fixed nonzero sign on \((0,t_*)\), the same bound holds on all \(t>0\).

**Proof.** Let \(z_n=-\lambda_n\), \(z_0=0\), and push the signed coefficient measure forward under \(\lambda\mapsto-\lambda\). The function is an integral transform with kernel \(K(t,z)=e^{tz}\). The confluent determinant above proves ETP of every order in \(t\). The ETP variation-diminishing zero theorem therefore gives \(Z(\Delta)\le V(\nu)=V(\mu)\), counting multiplicities. If the measure is only locally exponentially integrable, fix \(t_0>0\) and absorb the positive factor \(e^{t_0z}\) into the measure; this does not change its sign variation. Apply the theorem to \(\Delta(t_0+u)\), \(u>0\). A fixed-sign interval near zero then extends the bound to the full positive-time axis. \(\square\)

## 6. What the proposition establishes

- It converts a spectral sign-pattern statement into a rigorous upper bound on the number of cumulative capture crossings.
- The bound counts tangential zeros as well as sign-changing zeros.
- It applies to any model whose observable has the stated discrete exponential representation, not only the Robin diffusion example.
- It is conditional on finite sign variation of the spectral coefficient measure.

## 7. What remains to be established for the Robin model

The current manuscript gives explicit finite-time recrossing certificates and identifies a subleading mode that produces the intermediate-time reversal in one smooth example. It does not establish a finite global sign-variation bound for the complete sequence

\[
\left(
\Delta_\infty(y),
-\beta_1(y),-\beta_2(y),\ldots
\right).
\]

Therefore the proposition is currently a conditional structural bound, not a finite universal crossing bound for all Robin profiles and release points.

The decisive next question is the asymptotic sign structure of \(\beta_n(y)\) as \(n\to\infty\), followed by a search for profile/release regimes in which the coefficient measure has finite variation or admits a better finite-variation representation.
