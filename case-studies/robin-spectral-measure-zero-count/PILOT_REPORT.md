
## 9. Obstruction found in the homogeneous benchmark

For \(m=1\), \(0<a<b\), and an eigenfunction normalized positively at the left endpoint,

\[
\varphi_n(x)=N_n\left(\cos(k_nx)+\frac{a}{k_n}\sin(k_nx)\right),
\qquad
k_n=n\pi+O(n^{-1}).
\]

The right Robin condition gives

\[
b\varphi_n(1)-a\varphi_n(0)
=
N_n[b(-1)^n-a+O(n^{-2})].
\]

For fixed \(0<y<1\), this implies along subsequences bounded away from the zeros of the cosine,

\[
\operatorname{sgn}\beta_n(y)
=
\operatorname{sgn}\cos(n\pi(y+1)).
\]

The latter sequence takes both positive and negative values bounded away from zero infinitely often, whether \((y+1)/2\) is rational or irrational. Thus the raw spectral coefficient measure has infinitely many sign changes in the homogeneous model. This is consistent with the source's one-crossing theorem and shows that the raw coefficient sign-variation bound is not a sharp classification.

A finite numerical check at \(a=1,b=2,y=0.37\) found 125 sign changes among the first 200 nonzero modal coefficients. The numerical test is a finite witness; the asymptotic argument supplies the infinite-variation conclusion.

## 10. Improved route through the half-interval convolution

The source manuscript's near-midpoint symmetric factorization is

\[
\Delta=F*dB,
\qquad
dB=-2a\delta_0+
[(a+b)f(t)-2abv(t)]\,dt.
\]

The source proves \(F\) log-concave in its one-crossing regime. The translation kernel \(K_F(t,u)=F(t-u)\) is then TP\(_2\). Karlin's variation-diminishing theorem explains the one-sign-change mechanism. The source's strict-slope lemma upgrades the zero-crossing statement to a strictly upward crossing.

A multiple-crossing extension would require higher-order total positivity of \(K_F\) and a bound on \(V(dB)\). TP\(_3\) would control inputs with at most two sign changes; TP\(_r\) would control up to \(r-1\). Establishing these properties for the first-passage smoothing CDF \(F\) is the more promising route than using the full raw eigenmode coefficient sequence.

