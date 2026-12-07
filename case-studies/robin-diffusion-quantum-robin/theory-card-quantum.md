# Theory Card B — Quantum Robin Hamiltonian

## Identity and provenance

- Theory ID: \`TQ-ROBIN-HAM\`
- Mathematical object: one-dimensional Schrödinger Hamiltonian with real Robin boundary conditions.
- Primary mathematical source 1: Wolfgang Arendt, *Evolution Equations Governed by Elliptic Operators*, §3.4, Theorem 3.4.8.
- Source URL: https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.020/arendt/downloads/Evolution_Equations_Governed_by_Elliptic_Operators.pdf
- Exact source location: Theorem 3.4.8 and its quadratic-form proof, printed pp. 43–44 (PDF lines 1710–1756).
- Primary mathematical source 2: Rupert L. Frank and Leander Geisinger, *Semi-classical analysis of the Laplace operator with Robin boundary conditions*, arXiv:1208.2327v1 (2012), DOI: 10.1007/s13373-012-0028-5.
- Exact source location: §1, equations (1.1)–(1.2); the Robin quadratic form induces a self-adjoint operator with discrete spectrum on a bounded regular domain.

## Formal representation

On $I=(0,1)$, let $M_q>0$ denote the quantum particle mass and define

\[
H_{a,b}=\frac{\hbar^2}{2M_q}L_{a,b}
=-\frac{\hbar^2}{2M_q}\frac{d^2}{dx^2},
\]

with domain

\[
D(H_{a,b})=
\{\psi\in H^2(0,1):
\psi'(0)=a\psi(0),\
\psi'(1)=-b\psi(1)\},
\]

where $a,b\ge0$ are real.

The associated quadratic form is

\[
q_{a,b}[\psi]
=\frac{\hbar^2}{2M_q}
\left(
\int_0^1|\psi'(x)|^2\,dx
+a|\psi(0)|^2+b|\psi(1)|^2
\right),
\qquad D(q)=H^1(0,1).
\]

For $a,b\ge0$, this form is nonnegative and closed; on the bounded interval it defines a self-adjoint operator with compact resolvent and discrete spectrum.

## Theory-card fields

| Component | Record |
|---|---|
| Signature $\Sigma_T$ | Interval $I$; wavefunction $\psi$; mass $M_q$; Planck constant $\hbar$; Hamiltonian $H_{a,b}$; energy eigenvalues $E_n$ |
| Assumptions $A_T$ | $M_q>0$; real $a,b\ge0$; no interior potential; fixed interval; self-adjoint boundary domain |
| Model class $\mathcal M_T$ | One-dimensional Schrödinger operator with real separated Robin boundary conditions |
| Observables $O_T$ | Energy spectrum, eigenfunctions, transition amplitudes, unitary evolution, probability current |
| Interpretation $J_T$ | The real Robin parameters specify a self-adjoint boundary domain; the resulting real-time evolution is unitary |
| Boundary/validity $B_T$ | $\psi'(0)=a\psi(0)$, $\psi'(1)=-b\psi(1)$; real coefficients; compact interval |
| Provenance $P_T$ | Arendt §3.4, Theorem 3.4.8; Frank–Geisinger §1, equations (1.1)–(1.2) |

## Boundary-current property

For real $a,b$, the one-dimensional quantum probability current is

\[
j(x,t)=\frac{\hbar}{M_q}
\operatorname{Im}\big(\overline{\psi(x,t)}\,\partial_x\psi(x,t)\big).
\]

At either endpoint the Robin condition makes $\overline\psi\,\partial_x\psi$ real, hence

\[
j(0,t)=j(1,t)=0.
\]

Thus this self-adjoint real-Robin Hamiltonian describes a closed quantum system with no probability loss through either endpoint.

## Unknowns / scope

- The comparison uses the same real Robin domain as the homogeneous diffusion operator.
- The quantum boundary coefficients are mathematical boundary parameters; their physical interpretation is not identified with diffusion reaction rates.
- Complex or dissipative quantum boundary conditions are outside this card and would require a different operator and validation.
