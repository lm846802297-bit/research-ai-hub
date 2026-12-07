# Interval Certificate — Complete Robin Smoothing CDF Fails TP3

## Claim

For the homogeneous Robin model with

\[
a=1,\qquad b=2,\qquad L=\frac12,\qquad d=\frac1{10},
\]

the translation kernel \(K_F(t,u)=F(t-u)\) of the complete half-interval smoothing CDF is not TP3.

The source hypotheses for the log-concavity result hold: \(m=1\), \(q=1\), and \(d=0.1\le Lq/2=0.25\). Thus \(K_F\) is TP2. This certificate establishes that its exact TP order is two for this parameter set.

## 1. Exact transform

The source half-interval factorization has smoothing transform

\[
G(p)=\frac{S'_L(p)C_d(p)}{W(p)}.
\]

For constant speed density \(m=1\),

\[
S'_L(p)=\cosh(\sqrt p\,L),\qquad
C_d(p)=\cosh(\sqrt p\,d),
\]

and

\[
W(p)=3\cosh\sqrt p+
\left(\sqrt p+\frac2{\sqrt p}\right)\sinh\sqrt p.
\]

Since \(G(0)=1/5\), the normalized smoothing CDF has Laplace transform

\[
\widehat F(p)=\frac{G(p)}{G(0)p}
=
\frac{5\cosh(\sqrt p/2)\cosh(\sqrt p/10)}
{p[3\cosh\sqrt p+(\sqrt p+2/\sqrt p)\sinh\sqrt p]}.
\]

The positive Robin eigenvalues are \(\lambda_n=\kappa_n^2\), where

\[
W(\kappa)=3\cos\kappa+
\left(\frac2\kappa-\kappa\right)\sin\kappa=0.
\]

The inverse-Laplace residue at \(-\lambda_n\) gives

\[
F(t)=1-\sum_{n\ge1}d_ne^{-\kappa_n^2t},
\qquad
d_n=-\frac{10\cos(\kappa_n/2)\cos(\kappa_n/10)}
{\kappa_n W'(\kappa_n)}.
\]

The residue series is valid for \(t>0\); the explicit transform decays in the right half-plane because \(L+d<1\).

## 2. Rigorous residue tail

For roots \(\kappa_n\) with \(n\ge3\), \(\kappa_n\ge2\pi\) and

\[
\tan\kappa_n=\frac{3\kappa_n}{\kappa_n^2-2}
\le\frac{6\pi}{4\pi^2-2}<0.504.
\]

At a root,

\[
W'(\kappa_n)=
-\cos\kappa_n\left[
\frac{3\kappa_n(4+2/\kappa_n^2)}{\kappa_n^2-2}
+\frac{\kappa_n^2-2}{\kappa_n}
\right].
\]

Hence \(|W'(\kappa_n)|>\kappa_n/2\), so

\[
|d_n|\le\frac{20}{\kappa_n^2}
\le\frac{20}{(n-1)^2\pi^2}.
\]

The smallest positive argument in the chosen 3-by-3 minor is

\[
t_{\min}=2.79046882-2.21492145=0.57554737.
\]

Therefore

\[
\begin{aligned}
\sum_{n\ge31}|d_n|e^{-\kappa_n^2t_{\min}}
&\le \frac{20}{\pi^2}
\sum_{j\ge30}\frac{e^{-\pi^2j^2t_{\min}}}{j^2}\\
&\le
\frac{20}{900\pi^2}
\frac{e^{-900\pi^2t_{\min}}}
{1-e^{-61\pi^2t_{\min}}}\\
&<1.184\times10^{-2223}.
\end{aligned}
\]

## 3. Root and matrix interval enclosure

The first 30 roots were bracketed with width \(2\times10^{-60}\). Endpoint signs were checked using outward-rounded interval arithmetic at 80 digits; root uniqueness follows from the monotonicity of \(\tan\kappa\) and \(3\kappa/(\kappa^2-2)\) on each root interval.

For

\[
t=(2.79046882,4.10200854,4.90647683),
\quad
u=(0.81803785,1.93449879,2.21492145),
\]

the 3-by-3 matrix \(M_{ij}=F(t_i-u_j)\) is enclosed entrywise in \`interval-result.json\`. The analytic residue tail above is included in each entry interval.

The determinant interval is

\[
\boxed{
\det M\in
[-1.534080650447504\times10^{-7},
 -1.534080650447503\times10^{-7}]<0.
}
\]

Thus \(K_F\) has a negative ordered 3-by-3 minor and fails TP3.

## 4. Reproducibility

- Input: \`interval-input.json\`.
- Script: \`certify_fullF_tp3.py\`.
- Native output: \`interval-result.json\`.
- Input SHA-256: \`4dfd2be46d40cf271383731351fb8b506872d952bf3008de715a134b3fbbc286\`.
- Script SHA-256: \`02b46e95119e7e9e7326eed789c89bf85e42f3b752b7b774aa16de9dbd2cca1f\`.
- Output SHA-256: \`3ea52053ce4539cbbcc977726d058608009cfce18bb2f28e0bae619395aa5301\`.
- Runtime: Python 3.13.5, mpmath interval precision 80 digits, working precision 100 digits.

## 5. Consequence for the crossing-count programme

The complete smoothing kernel is TP2 but not TP3 in this homogeneous example. The source's one-crossing mechanism remains explained by TP2 plus a one-sign-change convolution input. A general two-sign-change / multiple-crossing bound cannot be obtained by assuming TP3 of this same smoothing kernel.

The source manuscript's smoothing function is (G(0)F_{\\rm norm}) with (G(0)=1/5>0). Multiplication by this positive constant multiplies every 3-by-3 minor by (G(0)^3), so the negative sign applies to the source-normalized smoothing kernel as well.
