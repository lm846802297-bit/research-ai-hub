# Literature and Originality Assessment — Spectral Zero Counts

## 1. Closest established mathematical framework

### Samuel Karlin (1964)

Samuel Karlin, “Total Positivity, Absorption Probabilities and Applications,” *Transactions of the American Mathematical Society* 111 (1964), 33–107.

- DOI: 10.1090/S0002-9947-1964-0168010-2
- Primary source: https://www.ams.org/tran/1964-111-01/S0002-9947-1964-0168010-2/S0002-9947-1964-0168010-2.pdf
- Relevant locations: pp. 33–35, definitions of TP and sign regularity and the variation-diminishing property; pp. 39–41, ETP definitions and the zero-count refinement \(Z(g)\le V(h)\); §5, continuous diffusion processes and first-passage functions.
- Relevance: establishes the exact general mathematical principle that an ETP integral kernel controls zero counts by sign variation of the input.

### M. Voorhoeve (1979)

M. Voorhoeve, “A Generalization of Descartes' Rule,” *Journal of the London Mathematical Society* s2-20 (1979), 446–456.

- DOI: 10.1112/jlms/s2-20.3.446
- Primary source: https://ir.cwi.nl/pub/6828/6828D.pdf
- Relevance: studies zeros of exponential sums and extends zero-count estimates to exponential integrals. It is an adjacent direct predecessor for Laplace-transform zero counting.

### Weyl–Titchmarsh spectral theory

- Dmitry Chelkak and Evgeny Korotyaev, “Weyl–Titchmarsh functions of vector-valued Sturm–Liouville operators on the unit interval,” *Journal of Functional Analysis* 257 (2009), 1546–1588, DOI 10.1016/j.jfa.2009.05.010.
- Relevance: spectral data of Sturm–Liouville systems are encoded by Weyl–Titchmarsh functions and residues. This supports a complementary boundary-response representation, but it does not by itself give a Robin capture-crossing count.

## 2. Source manuscript result

The user's Robin capture manuscript gives the spectral expansion

\[
\Delta(t,y)=\Delta_\infty(y)
-\sum_{n\ge1}
\frac{\varphi_n(y)[b\varphi_n(1)-a\varphi_n(0)]}{\lambda_n}
e^{-\lambda_n t}.
\]

It also gives:
- an analytic one-crossing theorem in the homogeneous case;
- a symmetric nonuniform one-crossing theorem under a contrast condition;
- a cosine-profile recrossing theorem;
- a smooth recrossing example with positive leading late-time flux, where a subleading mode causes the intermediate-time reversal.

The source therefore already demonstrates why the sign of the leading mode alone cannot classify the full crossing pattern.

## 3. Claim-by-claim originality boundary

| Claim | Status | Basis |
|---|---|---|
| Laplace-transform representation of the capture difference | Directly source-derived | Spectral expansion in the manuscript |
| ETP variation-diminishing zero bound | Established theorem | Karlin 1964, ETP zero-count refinement |
| Zero count bounded by sign changes of the Robin spectral coefficients | Direct application / model-specific corollary | Substitute the manuscript's coefficient measure into Karlin's theorem |
| Finite sign variation for all Robin speed densities and release points | Open | Not established by the source manuscript or this pilot |
| Explicit asymptotic sign pattern of \(\beta_n(y)\) | Open | Requires Sturm eigenfunction and boundary-functional asymptotics |
| A sharper bound using Weyl boundary response or grouped spectral coefficients | Candidate research contribution | Requires new derivation and comparison with existing theory |

## 4. Originality decision

The general zero-count mechanism is established mathematics. The Robin-specific statement is an immediate conditional application once the spectral coefficient measure has finite sign variation and the transform hypotheses hold.

No new theorem or universal crossing bound is claimed in this pilot.

The research opportunity is to determine the spectral coefficient sign structure for the Robin capture functional, or to construct a boundary-response representation with a finite and physically interpretable sign-variation count.
