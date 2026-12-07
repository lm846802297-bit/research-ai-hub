# Scientific Computing Run Record — Liouville Robin Pilot

## Run identity

- Run ID: \`ROBIN-LIOUVILLE-VERIFY-001\`
- Repository: \`lm846802297-bit/research-ai-hub\`
- Branch: \`case-study/nonuniform-robin-liouville\`
- Task: verify cosine-profile Liouville potential, unitary norm, transformed Robin endpoints, and operator conjugation on a test function.
- Execution: ChatGPT Linux container.
- Date: 2026-12-08.

## Prompt provenance

- Exact prompt file: `pilot-prompt.md`.
- Prompt SHA-256: `9392d670db0574ba177abb43ae9862be853e00904b39a44fe8268e1e46569dfe`.

## Exact inputs

- Input file: \`input.json\`
- Input SHA-256: \`277ec295c013dd881ee5063016d8ff62c904d440100a27de76dab39e3aff266b\`
- Profile: \(m(x)=1+0.15\cos(2\pi x)\).
- Robin parameters: \(a=1.2\), \(b=2.1\).
- Test function: \(f(x)=1+ax+(b-2a)x^2+(a-b)x^3\).
- The test function satisfies \(f'(0)=af(0)\) and \(f'(1)=-bf(1)\).

## Exact source inputs

- Source manuscript PDF SHA-256: \`52b4865f78bee6a366690dfb787534c1a540d5e091120a84b8ed4d378f976f58\`.
- Working TeX SHA-256: \`5dd557ebc9e16af0aed12c4fac291adf5a03b0a90e8df73a91b744771b4aa7c9\`.
- Liouville reference: Karjanto–Sadhani (2024), DOI 10.3390/math12091329.

## Source code

- Script: \`verify_liouville_robin.py\`
- SHA-256: \`34cb41e3946614ccbc716b43c887ec0f08178d927ba630d857691dcb4c3c11a9\`
- Command: \`python verify_liouville_robin.py\`

## Environment

- OS: Linux 6.18.64, x86_64, glibc 2.41.
- Python: 3.13.5.
- NumPy: 2.3.5.
- SciPy: 1.17.0.
- SymPy: 1.14.0.
- Visible logical CPUs: 5.
- RAM: 6,236,819,456 bytes.
- CPU model: not exposed.
- GPU: not used.

## Results

- Output file SHA-256: \`307259e6bb1a15e4db9d61529587cf15e9b607fad4d8c19bd4f883681a9ea9b7\`.
- Optical interval length: 0.9985862602986687.
- Effective boundary parameters: \(a_{\rm eff}=1.1190057698883764\), \(b_{\rm eff}=1.9582600973046589\).
- Maximum operator-conjugation residual on 1001 points: \(9.072455658252574\times10^{-18}\).
- Left boundary residual: \(2.220446049250313\times10^{-16}\).
- Right boundary residual: \(6.661338147750939\times10^{-16}\).
- Weighted norm identity absolute error: 0.
- Potential monotonicity sample: passed on 10001 points.
- Analytic lower bound for the derivative bracket: 2.185.

## Status

- Computed: yes.
- Source/input/script hashes recorded: yes.
- Sample operator identity checked numerically: yes.
- Sample Robin boundary map checked numerically: yes.
- General Liouville identity: established by analytic derivation and supported by the primary transform reference.
- Numerical convergence study: not applicable to this symbolic/numerical identity check.
- Independent physical validation: not applicable to this exact operator conjugation test.
- Native output archived: yes, \`result.json\`.
