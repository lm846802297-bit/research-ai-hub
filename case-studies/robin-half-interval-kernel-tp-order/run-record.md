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
