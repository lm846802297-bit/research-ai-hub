# Relationship Map — Robin Diffusion and Quantum Robin Hamiltonian

## Typed graph

\[
\text{Homogeneous Robin diffusion}
\longrightarrow
\text{Positive Robin Laplacian}
\longleftarrow
\text{Quantum Robin Hamiltonian}.
\]

The common Robin Laplacian generates two related evolutions:

\[
L_{a,b}
\longrightarrow
\begin{cases}
e^{-DtL_{a,b}} & \text{diffusion heat semigroup},\\
e^{-\tau H_{a,b}/\hbar} & \text{quantum imaginary-time semigroup}.
\end{cases}
\]

After unitary identification and the time scaling \(\tau=2M_qDt/\hbar\), these semigroups coincide. The real-time quantum group remains a distinct unitary evolution.

The diffusion capture observables branch separately:

\[
(A_L,A_R,\Delta)
\longrightarrow
\text{first-capture probabilities and boundary loss}.
\]

There is no corresponding real-time quantum capture observable for the same real self-adjoint Robin boundary condition, because the quantum endpoint current vanishes.

The negative-control branch is

\[
D(x)\partial_x^2
\quad\not\equiv\quad
\partial_x(D(x)\partial_x)
=D(x)\partial_x^2+D'(x)\partial_x
\]

for nonconstant \(D(x)\).

## Edge records

| Source | Target | Relation basis | Formal status | Direction | Status |
|---|---|---|---|---|---|
| Homogeneous Robin diffusion operator | Positive Robin Laplacian | Mathematical/operator | Same operator after sign and scale | Bidirectional | RELATION_ESTABLISHED |
| Positive Robin Laplacian | Quantum Robin Hamiltonian | Mathematical/operator | Unitary equivalence up to positive scalar | Bidirectional | TRANSFER_PROVED for spectral data |
| Diffusion heat semigroup | Quantum imaginary-time semigroup | Functional/spectral | Equality after unitary identification and time rescaling | Bidirectional | TRANSFER_PROVED |
| Diffusion first-capture probabilities | Real-time quantum probabilities | Observable/physical | No matching observable under real self-adjoint Robin dynamics | Not licensed | REJECTED |
| Natural-scale heterogeneous diffusion | Fick heterogeneous diffusion | Mathematical/model | Distinct generators when \(D'(x)\ne0\) | Not equivalent in general | NEGATIVE_CONTROL_CONFIRMED |

Solid relations in this map are supported by the explicit operator mapping or source equations. Rejected and negative-control edges are retained to prevent an unsupported transfer from being inferred from shared vocabulary.
