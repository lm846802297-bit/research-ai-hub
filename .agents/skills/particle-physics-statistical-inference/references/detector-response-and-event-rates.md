# Detector Response and Event-Rate Construction

## Purpose

This reference specifies the bridge from a theoretical differential rate to the expected data recorded by an experiment. Keep the true physical observable, reconstructed observable, selection efficiency, and exposure distinct.

## 1. From cross section to rate

For a target species T, a common rate per unit detector mass and time is

\[
\frac{dR_T}{dE_{\rm true}}=
\frac{\rho_\chi}{m_\chi m_T}
\int d^3v\,f_{\rm lab}(\mathbf v)\,v\,
\frac{d\sigma_T}{dE_{\rm true}}.
\]

For a mixture of target isotopes with mass fractions \(\xi_T\), sum \(\xi_T dR_T/dE\). State whether the rate is per target, per detector mass, or per detector mass-time. Verify normalization of the velocity distribution, target number, isotope abundance, form factors, and units.

The formula is a convention, not a substitute for the experiment's published rate definition. Adapt it for multiple channels, recoil species, directional observables, time dependence, or nonstandard halo models.

## 2. Exposure and bin migration

Let \(\mathcal E=M_{\rm det}T_{\rm live}\) be the detector mass-time exposure. Define \(P_i(E_{\rm true};\nu)\) as the probability that an event with true observable \(E_{\rm true}\) is accepted and reconstructed in analysis bin i. Then

\[
s_i(\theta,\nu)=\mathcal E\int dE_{\rm true}
\frac{dR}{dE_{\rm true}}(\theta,\nu)P_i(E_{\rm true};\nu).
\]

A factorized response may be written

\[
P_i(E_{\rm true};\nu)=\int_{x_i^-}^{x_i^+}dx_{\rm obs}
\,\epsilon(x_{\rm obs};\nu)
K(x_{\rm obs}|E_{\rm true};\nu),
\]

where K is a conditional resolution/migration density. Some experiments define efficiency at true energy, some at reconstructed energy, and some absorb it into the response matrix. Follow the source convention and apply each efficiency exactly once.

If there is no energy smearing and the published efficiency is defined on true recoil energy, the expression may reduce to

\[
s_i=\mathcal E\int_{E_i^-}^{E_i^+}dE_R\,
\epsilon(E_R)\frac{dR}{dE_R}.
\]

Do not use this simplified form when migration across analysis-bin boundaries is material.

## 3. Response normalization checks

For each true-energy point, verify

\[
0\le P_i(E_{\rm true})\le1,
\qquad
\sum_{i\in\mathrm{selected}}P_i(E_{\rm true})
\le \epsilon_{\rm total}(E_{\rm true})\le1.
\]

The difference between total accepted probability and the sum over selected bins must correspond to explicitly modeled overflow, sidebands, or unselected categories. If the response kernel is normalized conditional on reconstruction, document that convention separately from the acceptance probability.

## 4. Multiple channels and correlated responses

For categories c and target species T, sum contributions before constructing the likelihood:

\[
s_i=\mathcal E\sum_{c,T}\int dE_{\rm true}
\frac{dR_{cT}}{dE_{\rm true}}P_{i,cT}(E_{\rm true};\nu).
\]

Share nuisance parameters across bins or channels when the underlying calibration, exposure, background, or response uncertainty is correlated. Do not independently vary a common systematic in each bin unless the experiment's covariance model says so.

## 5. Data requirements

Record the exact experimental release and source for:

- observed event counts or event-level observables;
- analysis bin edges and event selections;
- exposure and live-time definitions;
- detection efficiency and response matrices;
- background estimates and control-region data;
- nuisance constraints and covariance information;
- energy calibration, resolution, and systematic uncertainties.

A plot digitized from a paper is not equivalent to an official likelihood or event-level data release. If only binned counts are available, state the resulting likelihood approximation and its inputs.
