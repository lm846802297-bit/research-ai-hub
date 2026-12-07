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
