# Run Record — TP3 Test for an Elementary Robin Delay Factor

## Run identity

- Run ID: \`ROBIN-DELAY-TP3-001\`
- Purpose: test whether the CDF of a single atom-plus-exponential delay is TP3.
- Model: \(G(t)=0\) for \(t<0\), \(G(t)=1-\tfrac12e^{-t}\) for \(t\ge0\).
- Kernel: \(K_G(t,u)=G(t-u)\).
- Ordered test points: \(t=(3,4,4.5)\), \(u=(1,2.5,3.5)\).
- Execution: ChatGPT Linux container.
- Python: 3.13.5.
- NumPy: 2.3.5.
- SciPy: 1.17.0.

## Matrix

\[
M=
\begin{pmatrix}
1-\frac12e^{-2}&1-\frac12e^{-1/2}&0\\
1-\frac12e^{-3}&1-\frac12e^{-3/2}&1-\frac12e^{-1/2}\\
1-\frac12e^{-7/2}&1-\frac12e^{-2}&1-\frac12e^{-1}
\end{pmatrix}.
\]

## Result

- Determinant: \(-0.005989758291391553\).
- TP3 status for this elementary factor: **failed**.
- TP2 status: follows analytically from log-concavity of \(G\) on its support.
- Scope: this is a counterexample for one delay factor, not a counterexample for the complete smoothing CDF \(F\) in the Robin manuscript.

## Interpretation

The complete \(F\) is a convolutional combination of multiple factors and a reflected first-passage component. The factor-level TP3 failure means that higher-order total positivity of \(F\) must be proved from its full structure; it does not follow factor by factor.


## Exact provenance

- Input: \`input.json\`
- Input SHA-256: \`0f34dc548d5f45cfb513b9c03677c68602f19fc1202cd4bfcaa44e03a8d5adbf\`
- Script: \`check_tp3.py\`
- Script SHA-256: \`f343c0d2905c21db1ba61f94f77afd98c93baf590e588c74c99fc25418f45017\`
- Native output: \`result.json\`
- Output SHA-256: \`da7c3a9f7cac66695d97b18de818714eca86b18eb2f9a2c4e2f6ef3e0f6a87d0\`
- Command: \`python check_tp3.py\`
- OS: Linux x86_64, glibc 2.41.
- Python: 3.13.5.
- NumPy: 2.3.5.
- CPU: 5 visible logical CPUs.
- GPU: not used.


## Exploratory full-CDF product test

The source product representation was also tested for the complete homogeneous smoothing CDF with \(a=1\), \(b=2\), \(L=0.5\), and \(d=0.1\). The numerator zeros are the merged half-interval ND and \(C_d\) zero sequences; the denominator poles are the full Robin eigenvalues. For each truncation \(M\), the CDF was evaluated by numerical inverse Laplace transform of

\[
\widehat G_M(p)/p
=
\frac1p\prod_{n=1}^{M}\frac{1+p/\nu_n}{1+p/\lambda_n}.
\]

The same ordered \(3\times3\) minor was evaluated for \(M=160,240,320\). The determinants were \(-1.5233317762\times10^{-7}\), \(-1.5269178969\times10^{-7}\), and \(-1.5287098435\times10^{-7}\), respectively.

This is finite-product numerical evidence only. A rigorous tail enclosure is still required to establish the sign of the determinant for the infinite-product CDF.

### Full-CDF exploration files

- Input: \`fullF-input.json\`
- Input SHA-256: \`5da3dcc1c844e91b0ab86bca303189118e35f0fdb12be3b5fa162dfb5433f0c5\`
- Script: \`explore_fullF_tp3.py\`
- Script SHA-256: \`8442939e2ef1067f0f0545646088cca72e33a28ed8b57385a9d53d6429f83b43\`
- Native output: \`fullF-result.json\`
- Output SHA-256: \`f35d6b922e38d1f6492e9fbee7e5069b16a93b2e86a6f46f9d8e2549e33340ea\`
- Runtime: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0.


## Residue-based full-CDF exploration

A second representation uses the closed homogeneous transform

\[
\widehat F_{\rm norm}(p)
=
\frac{(a+b+ab)\cosh(\sqrt p\,L)\cosh(\sqrt p\,d)}
{p[(a+b)\cosh\sqrt p+(\sqrt p+ab/\sqrt p)\sinh\sqrt p]}.
\]

The residues at the full Robin poles were computed using the first \(J=500\) zeros in the product formula, retaining the first 30 spectral terms in the time-domain series. The resulting 3-by-3 determinant is

\[
-1.5306441794588681954\times10^{-7}.
\]

This agrees in sign and scale with the finite-product inverse-Laplace exploration. The spectral residue tail is not yet rigorously bounded.

### Exact files and hashes

- Input: \`residue-input.json\`
- Input SHA-256: \`224a3b6712d8d8f4a335d31d3a33b05d68581d3ffa5c702f7178486aaef76e74\`
- Script: \`residue_tp3.py\`
- Script SHA-256: \`69fddf64c4d068174476bf00f68898dbd98f05f6cd749615d44d58eaa162be99\`
- Output: \`residue-result.json\`
- Output SHA-256: \`20270d4924cea650e06a2c73de45f9950922296f263c419f9d9e1ad778dc21a9\`
- Runtime: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0.


## Interval-certified full homogeneous CDF TP3 failure

The closed homogeneous transform was used to compute exact spectral residues. The first 30 roots were bracketed with width \(2\times10^{-60}\); endpoint signs were verified with outward-rounded interval arithmetic at 80 digits. The residue formula was evaluated over these root intervals. The omitted modes were bounded analytically using \(|d_n|\le20/[(n-1)^2\pi^2]\).

For the nine positive arguments in the fixed 3-by-3 minor, the smallest time difference is \(t_{\min}=0.57554737\). The absolute tail is bounded by \(1.184\times10^{-2223}\). The determinant interval is strictly negative:

\[
[-1.534080650447504\times10^{-7},
 -1.534080650447503\times10^{-7}].
\]

This certifies that the complete homogeneous smoothing CDF is not TP3 for \(a=1,b=2,L=0.5,d=0.1\). Combined with the source's log-concavity/TP2 result, its translation kernel has exact TP order two for this parameter set.

### Exact interval-certification files

- Input: \`interval-input.json\`
- Input SHA-256: \`4dfd2be46d40cf271383731351fb8b506872d952bf3008de715a134b3fbbc286\`
- Script: \`certify_fullF_tp3.py\`
- Script SHA-256: \`d67d15dcb113ec52f961a2ea4c60264e951573521571d02271d1864dae6580507\`
- Native output: \`interval-result.json\`
- Output SHA-256: \`3ea52053ce4539cbbcc977726d058608009cfce18bb2f28e0bae619395aa5301\`
- Environment: Python 3.13.5, Linux x86_64, mpmath interval precision 80 digits, working precision 100 digits.


## Final certification status

The earlier finite-product and finite-residue explorations have been superseded by the interval certificate in \`interval-input.json\`, \`certify_fullF_tp3.py\`, and \`interval-result.json\`. The exact homogeneous transform gives the spectral residues directly; the first 30 roots are interval-enclosed and the remaining residue tail is bounded analytically by \(1.184\times10^{-2223}\) at the smallest matrix argument. The determinant interval is strictly negative. The complete homogeneous smoothing CDF is therefore certified not TP3 for the stated parameters.

