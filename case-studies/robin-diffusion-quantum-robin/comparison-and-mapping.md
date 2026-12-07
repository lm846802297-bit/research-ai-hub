# Comparative Analysis — Robin Diffusion and Quantum Robin Hamiltonian

## 1. Comparison question

Which mathematical and physical claims from homogeneous Robin diffusion can be transferred to a one-dimensional quantum Hamiltonian with the same real Robin boundary domain?

The comparison separates:
1. the common self-adjoint differential operator and its spectrum;
2. the diffusion and quantum time evolutions;
3. the wall-capture observables and their physical meanings.

## 2. Common comparison matrix

| Dimension | Homogeneous Robin diffusion | Quantum Robin Hamiltonian | Comparison |
|---|---|---|---|
| Spatial domain | $0<x<1$ | $0<x<1$ | Identical |
| Differential expression | $D\partial_x^2$ as backward generator | $-\hbar^2(2M_q)^{-1}\partial_x^2$ | Same second derivative up to sign and scale |
| Positive operator | $K_D=-D\partial_x^2$ | $H=-(\hbar^2/2M_q)\partial_x^2$ | Positive scalar multiples of the same $L_{a,b}$ |
| Boundary domain | $f'(0)=af(0),\ f'(1)=-bf(1)$ | $\psi'(0)=a\psi(0),\ \psi'(1)=-b\psi(1)$ | Identical formal domain |
| Hilbert space | $L^2((0,1),D^{-1}dx)$ for constant speed density | $L^2((0,1),dx)$ | Unitarily identified by a constant rescaling |
| Generator / evolution | Sub-Markov heat semigroup | Real-time unitary Schrödinger group | Different evolution law and physical role |
| Imaginary-time evolution | $e^{-DtL_{a,b}}$ | $e^{-\tau H/\hbar}$ | Exactly equal after unitary identification and time rescaling |
| Spectral data | Decay rates and eigenfunctions | Energies and stationary states | Same eigenfunctions; eigenvalues differ by a positive scale |
| Boundary meaning | Partial capture / killing through local-time thresholds | Self-adjoint boundary condition with zero probability current | Physical meanings differ |
| Main observable | Cumulative first-capture probabilities $A_L,A_R$ | Norm, amplitudes, current, energy | No direct observable identity |
| Positivity / conservation | Positive, mass-losing sub-Markov evolution | Norm-preserving real-time evolution | Not interchangeable |

## 3. Explicit operator mapping

Let

\[
L_{a,b}=-\frac{d^2}{dx^2}
\]

on

\[
D(L_{a,b})=
\{u\in H^2(0,1):u'(0)=au(0),\ u'(1)=-bu(1)\}.
\]

For constant $D>0$, the diffusion Hilbert space is

\[
\mathcal H_D=L^2((0,1),D^{-1}dx).
\]

Define

\[
U:\mathcal H_D\to L^2(0,1),\qquad
(Uf)(x)=D^{-1/2}f(x).
\]

Then $U$ is unitary because

\[
\|Uf\|_{L^2(dx)}^2
=\int_0^1D^{-1}|f(x)|^2dx
=\|f\|_{\mathcal H_D}^2.
\]

The positive diffusion operator is

\[
K_D=-\mathcal A_D=D L_{a,b}.
\]

The quantum Hamiltonian is

\[
H_{a,b}=\frac{\hbar^2}{2M_q}L_{a,b}.
\]

Since $U$ is a constant multiplication operator, it commutes with the spatial differential expression and preserves the Robin domain. Therefore

\[
\boxed{
H_{a,b}
=\frac{\hbar^2}{2M_qD}
\,U K_D U^{-1}.
}
\]

This is a unitary equivalence up to a positive scalar factor. It is an exact operator-level relation in the stated homogeneous setting.

## 4. Spectral transfer

If

\[
L_{a,b}\phi_n=\lambda_n\phi_n,
\]

then the diffusion decay rates and quantum energies are

\[
\gamma_n=D\lambda_n,
\qquad
E_n=\frac{\hbar^2}{2M_q}\lambda_n.
\]

Consequently,

\[
\boxed{
E_n=\frac{\hbar^2}{2M_qD}\gamma_n.
}
\]

The following properties transfer within this operator correspondence:
- eigenfunctions and their nodal structure;
- eigenvalue ordering and multiplicities;
- spectral gaps and ratios after the known common scaling;
- min–max and variational eigenvalue inequalities;
- positivity of the Robin quadratic form for $a,b\ge0$;
- compact-resolvent discreteness on the bounded interval.

A spectral inequality proved for $L_{a,b}$ can therefore be rewritten as an energy inequality after multiplication by $\hbar^2/(2M_q)$, with the same boundary parameters and hypotheses.

## 5. Semigroup mapping

The diffusion semigroup is

\[
P_t=e^{t\mathcal A_D}=e^{-DtL_{a,b}}.
\]

The imaginary-time quantum semigroup is

\[
Q_\tau=e^{-\tau H_{a,b}/\hbar}
=e^{-\tau\hbar L_{a,b}/(2M_q)}.
\]

With

\[
\boxed{\tau=\frac{2M_qD}{\hbar}t,}
\]

the semigroups coincide after the unitary identification:

\[
\boxed{U P_t U^{-1}=Q_{\tau(t)}.}
\]

This equality is an imaginary-time heat-semigroup correspondence. The real-time quantum group $e^{-itH/\hbar}$ is unitary and is not the diffusion semigroup.

## 6. Physical interpretation and non-transfer

In the diffusion model, the cumulative observables $A_L(t,y)$ and $A_R(t,y)$ are probabilities of first capture at the left and right wall. Their derivatives are wall-resolved capture fluxes, and total surviving probability decreases through boundary reaction.

For the real-Robin quantum Hamiltonian,

\[
j(x,t)=\frac{\hbar}{M_q}
\operatorname{Im}(\overline\psi\,\partial_x\psi).
\]

The real endpoint conditions imply $j(0,t)=j(1,t)=0$. The quantum system has no absorbing boundary probability loss.

Therefore:
- the common spectrum and imaginary-time kernel transfer;
- the diffusion wall-capture probabilities do not become real-time quantum capture probabilities;
- the one-crossing theorem for $\Delta(t,y)=A_R(t,y)-A_L(t,y)$ is not licensed as a physical quantum theorem by the operator mapping alone;
- a quantum absorption model would require a different, generally non-self-adjoint boundary model and a new proof.

## 7. Negative control: natural-scale versus Fick heterogeneous diffusion

The source manuscript distinguishes two variable-diffusivity generators:

\[
\mathcal A_{\rm NS}f=D(x)f'',
\]

and

\[
\mathcal A_{\rm Fick}f
=\partial_x(D(x)f')
=D(x)f''+D'(x)f'.
\]

For nonconstant $D(x)$,

\[
\mathcal A_{\rm Fick}-\mathcal A_{\rm NS}
=D'(x)\partial_x\ne0
\]

in general. They coincide when $D$ is constant, but the variable-coefficient theories have different backward generators and different path laws. The shared phrase “heterogeneous Robin diffusion” and the shared endpoint vocabulary do not establish equivalence. A splitting-probability theorem from one model cannot be transferred to the other without a separate mapping and proof.

This is a negative-control success: the workflow detects a first-order drift term that changes the model.

## 8. Multi-axis relation classification

| Facet | Classification | Evidence |
|---|---|---|
| Basis | Mathematical / operator-theoretic | Identical differential domain and explicit unitary map |
| Formal status | Unitary equivalence up to positive scalar | Explicit $U$ and scale factor |
| Theory-level relation | Shared operator realization; partial correspondence of full physical theories | Spectrum and imaginary-time semigroup coincide; physical observables differ |
| Direction | Bidirectional for spectral data and imaginary-time semigroup | Positive scalar factor is invertible |
| Scope | Constant $D>0$, finite interval, same real Robin parameters, $a,b\ge0$ | Exact hypotheses stated above |
| Historical genealogy | Not assessed | No historical dependence claim is made |
| Evidence status | Mapping checked; formal operator facts source-supported; derivation checked | No new empirical or numerical test needed |

## 9. Disposition

- **Established:** the homogeneous Robin diffusion generator and the real-Robin Schrödinger Hamiltonian are the same Robin Laplacian up to unitary identification and a positive scale.
- **Authorized:** transfer of spectral quantities and min–max inequalities under the stated mapping.
- **Not authorized:** direct transfer of wall-capture probabilities or the one-crossing physical theorem to real-time quantum mechanics.
- **Negative control passed:** natural-scale and Fick heterogeneous diffusion are distinguished by the $D'(x)f'(x)$ term.
- **Not claimed:** a new mathematical theorem, a new physical prediction, or an empirical discovery.
