# Transfer Certificate — Robin Diffusion to Quantum Robin Hamiltonian

## A. Claim identity

- Certificate ID: \`TC-ROBIN-QM-001\`
- Project: Research OS v1.1.0 pilot
- Source theory: \`TD-ROBIN-HOM\`
- Target theory: \`TQ-ROBIN-HAM\`
- Responsible researcher: project owner
- Independent reviewer: pending separate human review

## B. Source and target

### Source

- Manuscript: *Crossing and Recrossing of Cumulative Capture Probabilities in One-Dimensional Robin Diffusion*
- Repository: \`lm846802297-bit/robin-capture-jsp\` (private)
- Authoritative PDF SHA-256: \`52b4865f78bee6a366690dfb787534c1a540d5e091120a84b8ed4d378f976f58\`
- Relevant statement: §2, Theorem 1
- Working TeX SHA-256: \`5dd557ebc9e16af0aed12c4fac291adf5a03b0a90e8df73a91b744771b4aa7c9\`

### Target

- Arendt, *Evolution Equations Governed by Elliptic Operators*, §3.4, Theorem 3.4.8.
- Frank & Geisinger, *Semi-classical analysis of the Laplace operator with Robin boundary conditions*, arXiv:1208.2327v1, DOI: 10.1007/s13373-012-0028-5, §1, equations (1.1)–(1.2).

## C. Transfer statement

### Authorized source claim

The positive Robin Laplacian $L_{a,b}$ on $L^2(0,1)$, with

\[
D(L_{a,b})=
\{u\in H^2(0,1):u'(0)=au(0),\ u'(1)=-bu(1)\},
\]

has the same operator domain in the homogeneous diffusion and quantum models.

### Mapping

\[
U:L^2((0,1),D^{-1}dx)\to L^2(0,1),
\qquad Uf=D^{-1/2}f.
\]

### Relation

Unitary equivalence up to positive scaling:

\[
H_{a,b}
=\frac{\hbar^2}{2M_qD}\,U K_D U^{-1},
\qquad K_D=-\mathcal A_D.
\]

### Authorized conclusion

If $K_D$ has eigenvalue $\gamma_n$, then the corresponding quantum energy is

\[
E_n=\frac{\hbar^2}{2M_qD}\gamma_n.
\]

Eigenfunctions, multiplicities, ordering, spectral gaps after scaling, and min–max inequalities transfer.

## D. Explicitly rejected transfer

The diffusion theorem about the unique upward crossing of cumulative first-capture probabilities is not transferred as a real-time quantum probability theorem.

Reason:
- the diffusion observables are wall-resolved first-capture probabilities for a killed Markov process;
- real-Robin quantum evolution is unitary;
- real Robin boundary conditions imply zero quantum probability current at both endpoints;
- the target model has no absorbing wall-capture observable matching $A_L,A_R$.

The common operator spectrum does not preserve the physical meaning of the boundary observables.

## E. Proof obligations and status

| Obligation | Status | Evidence |
|---|---|---|
| Exact source Robin domain recovered | SOURCE_CHECKED | Source manuscript §2 |
| Target Robin operator and quadratic form recovered | SOURCE_CHECKED | Arendt Theorem 3.4.8 |
| Unitary map $U$ verified | MAPPING_CHECKED | Norm identity |
| Operator scaling verified | RELATION_ESTABLISHED | Direct substitution |
| Imaginary-time semigroup scaling verified | RELATION_ESTABLISHED | Exponent identity |
| Spectral transfer derived | TRANSFER_PROVED | Eigenvalue relation |
| Real-time capture-probability transfer | REJECTED | Observable and current mismatch |
| Independent human review | OPEN | Not yet performed |
| Numerical/empirical replication | NOT REQUIRED for this exact analytic mapping | No numerical claim is made |

## F. Counterexample / negative control

For variable diffusivity, natural-scale diffusion has $\mathcal A_{NS}=D(x)\partial_x^2$, while Fick diffusion has $\mathcal A_F=\partial_x(D(x)\partial_x)=D(x)\partial_x^2+D'(x)\partial_x$. The additional first-order term invalidates a blanket identification when $D'\ne0$.

## G. Final disposition

- Relation: established for the homogeneous operator/spectral problem.
- Transfer: proved for spectral data and imaginary-time semigroup after scaling.
- Physical crossing theorem: not authorized for real-time quantum mechanics.
- Evidence grade: E3 for the analytic operator mapping; no E4/E5 claim.
