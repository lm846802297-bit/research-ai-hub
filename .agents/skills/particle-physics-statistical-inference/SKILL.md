---
name: particle-physics-statistical-inference
description: Use for particle-physics or astroparticle tasks that connect a theoretical prediction to experimental event data, including detector response, efficiency, binned or unbinned Poisson likelihoods, nuisance parameters, profile-likelihood ratios, confidence regions, discovery significance, upper limits, CLs, Asimov data, and experimental reinterpretation. For a short conceptual explanation, use the lightweight path only.
---

# Particle-Physics Statistical Inference

## Objective

Connect a particle-physics model to experimentally interpretable predictions and statistically calibrated conclusions. The core chain is

**Lagrangian -> amplitudes and cross sections -> differential event rate -> detector response and efficiency -> expected event counts -> likelihood -> profile-likelihood inference -> calibrated confidence regions, tests, limits, and predictions.**

The physical prediction and the statistical inference are distinct stages. A fitted parameter region is only as well-defined as the event model, detector response, data, and statistical construction supplied to the likelihood.

## Routing and task-complexity gate

Use this specialist when the task requires one or more of:

- converting a predicted cross section or spectrum into detector-level event counts;
- constructing or auditing a Poisson, extended unbinned, or combined likelihood;
- treating background, efficiency, calibration, response, or theory uncertainties as nuisance parameters;
- profiling nuisance parameters and constructing likelihood-ratio contours;
- computing p-values, discovery significance, confidence intervals, upper limits, or CLs exclusions;
- reproducing an experiment-facing parameter scan or reinterpretation.

The `high-energy-theory-research` skill owns the QFT model, amplitudes, cross sections, and particle-physics conventions. This skill owns the mapping from predicted observables to data and the statistical inference. Use `scientific-computing` for substantive numerical integration, scans, fitting, or pseudo-experiments, and `physics-validation` for independent physical checks. Do not load the full workflow for a self-contained definition or a short conceptual question.

- **Quick statistical question:** explain the relevant concept or derive a short identity; no fit, scan, manifest, or archive is required.
- **Focused likelihood task:** inspect the experiment's primary statistical prescription and construct or audit only the relevant likelihood component.
- **Numerical inference task:** define the likelihood, parameterization, numerical tolerances, scan or optimizer, calibration, and acceptance criteria before execution.
- **Experimental reinterpretation or project task:** follow the full workflow and preserve data, response, source, environment, fit, and validation provenance.

## Core workflow

### 1. Define the inferential question

State whether the task is:

- parameter estimation;
- goodness-of-fit assessment;
- a discovery test (background-only versus signal-plus-background);
- an upper limit or exclusion test;
- a confidence region for one or more parameters of interest;
- a comparison of specified models;
- an expected-sensitivity calculation.

Record the data release, observed variables, binning or event-level data, control regions, exposure, selection, background model, and official statistical prescription. Distinguish observed from expected results and frequentist confidence regions from Bayesian credible regions.

### 2. Establish the theory-to-rate map

Start from the model and conventions. Derive or retrieve the matrix element, differential cross section, and target-level rate. For a detector with isotope or channel index T, a common direct-detection rate convention is

\[
\frac{dR}{dE_{\rm true}}
=\sum_T \frac{\xi_T}{m_T}\frac{\rho_\chi}{m_\chi}
\int d^3v\,f_{\rm lab}(\mathbf v)\,v\,
\frac{d\sigma_T}{dE_{\rm true}},
\]

where \(\xi_T\) is the detector mass fraction, \(m_T\) the target mass, \(\rho_\chi\) the local dark-matter density, and \(f_{\rm lab}\) the normalized laboratory-frame velocity distribution. Adapt the expression to the experiment's normalization and units; do not assume this convention if the source defines the rate differently.

Check dimensions, isotope sums, exposure normalization, form factors, thresholds, and whether the reported rate is per target, detector mass, or detector mass-time. Preserve the exact map from model parameters to the predicted spectrum.

### 3. Fold in detector response

Distinguish true observables from reconstructed observables. For reconstructed bin i, write the expected signal count in a form such as

\[
s_i(\theta,\nu)=\mathcal E\int dE_{\rm true}
\frac{dR}{dE_{\rm true}}(\theta,\nu)
P_i(E_{\rm true};\nu),
\]

where \(\mathcal E\) is exposure and \(P_i\) is the probability that an event with true value \(E_{\rm true}\) passes the selection and is reconstructed in bin i. If the response is factorized, one possible convention is

\[
P_i(E_{\rm true};\nu)=\int_{x_i^-}^{x_i^+}dx_{\rm obs}\,
\epsilon(x_{\rm obs};\nu)\,
K(x_{\rm obs}|E_{\rm true};\nu).
\]

Use the experiment's actual convention. If efficiency is already included in K or P_i, do not multiply it a second time. If the experiment reports true-energy efficiencies without smearing, use the corresponding simpler integral. Include energy resolution, acceptance, thresholds, event categorization, and migration between bins when relevant.

### 4. Construct the likelihood

For independent binned counts, use

\[
\mathcal L_{\rm data}(\theta,\nu)
=\prod_i \operatorname{Pois}\!\left(n_i\mid
\mu_i(\theta,\nu)\right),\qquad
\mu_i=s_i(\theta,\nu)+b_i(\nu).
\]

Auxiliary measurements or calibration constraints enter as additional likelihood factors:

\[
\mathcal L(\theta,\nu)
=\mathcal L_{\rm data}(\theta,\nu)
\prod_a C_a(a_a\mid\nu).
\]

Choose Poisson, Gaussian, log-normal, binomial, or other constraint terms according to the actual auxiliary measurement. Preserve correlations between nuisance parameters. For event-level data, use an extended unbinned likelihood with the intensity function and its total expected yield; do not replace event-level information by arbitrary bins unless justified.

Do not invent background counts, efficiencies, nuisance constraints, or covariance matrices. If the experiment supplies a likelihood or statistical model, reproduce that model rather than reconstructing an inferior approximation from a plot.

### 5. Profile nuisance parameters

Separate parameters of interest \(\psi\) from nuisance parameters \(\eta\). The profile-likelihood ratio is

\[
\lambda_p(\psi)=
\frac{\mathcal L(\psi,\widehat{\widehat\eta}(\psi))}
{\mathcal L(\widehat\psi,\widehat\eta)},
\qquad
q(\psi)=-2\ln\lambda_p(\psi),
\]

where the double-hat estimate maximizes the likelihood at fixed \(\psi\), and the denominator is the global maximum. Re-optimize nuisance parameters at each tested point unless the experiment's prescription states otherwise.

Record parameter bounds, transformations, optimizer, convergence criteria, starting points, and treatment of nuisance constraints. Distinguish profiling (maximization) from Bayesian marginalization (integration); they are not interchangeable.

### 6. Choose the test statistic for the question

Use a statistic matched to the inferential target:

- parameter confidence regions: profile-likelihood ratio for the parameters of interest;
- discovery: a one-sided statistic such as \(q_0\), testing the background-only point against a positive signal;
- upper limits: a one-sided statistic such as \(q_\mu\), with the correct physical boundary and ordering;
- model exclusion: the experiment's stated test statistic and, where specified, CLs;
- goodness of fit: a deviance or other calibrated goodness-of-fit statistic, not the parameter-estimation contour statistic by default.

For a one-sided discovery test, the physical signal-strength boundary (often \(\mu\geq0\)) matters. A negative unconstrained signal-strength estimate is not evidence for a negative physical signal. Use the statistic definition from the experiment or a documented reference; do not silently substitute a two-sided likelihood ratio.

### 7. Calibrate the statistic and construct intervals

Wilks' theorem gives an asymptotic chi-square distribution for \(-2\ln\lambda_p\) with degrees of freedom equal to the number of parameters of interest, under its regularity and large-sample conditions. For reference, the common two-sided likelihood-contour thresholds are:

| Parameters of interest | 68.27% | 90% | 95% | 99% |
|---|---:|---:|---:|---:|
| 1 | 1.00 | 2.71 | 3.84 | 6.63 |
| 2 | 2.30 | 4.61 | 5.99 | 9.21 |

These are chi-square quantiles for the stated number of parameters. They are not universal thresholds for one-sided upper limits, discovery tests, CLs, goodness-of-fit tests, or non-regular problems. State the number of parameters of interest and the construction used whenever quoting a contour.

Use Monte Carlo pseudo-experiments or a Neyman/Feldman-Cousins construction when low counts, parameter boundaries, weak identification, non-nested hypotheses, discrete nuisance parameters, or other violations make the asymptotic calibration unreliable. A parameter scan must not assume Wilks thresholds merely because a likelihood ratio was computed.

For CLs, follow the experiment's test-statistic and tail convention. In the common convention,

\[
CL_s=\frac{p_{s+b}}{CL_b}
=\frac{p_\mu}{1-p_b},
\]

and a point is excluded at level \(1-\alpha\) when \(CL_s\leq\alpha\). Define the tail probabilities explicitly and reproduce the experiment's convention.

Use an Asimov data set for median expected sensitivity when its asymptotic assumptions are appropriate. Use pseudo-experiments to validate expected bands, coverage, or the statistic distribution when needed. If a mass, energy window, or signal location was scanned after examining data, assess the look-elsewhere effect for a discovery claim.

### 8. Scan and present parameter space

For every scan, state:

- parameters of interest and profiled nuisance parameters;
- scan ranges, transformations (linear/log), grid or sampling strategy;
- global best fit and local minima;
- test statistic and calibration;
- confidence thresholds and number of degrees of freedom;
- expected versus observed contours;
- physical, theoretical, and experimental validity conditions;
- whether allowed regions are connected or disconnected.

Do not label a contour simply "90% CL" without stating whether it is a one-parameter interval, a joint two-parameter region, a one-sided upper limit, or a CLs exclusion. In figures, distinguish likelihood contours from event-yield heat maps, detector efficiencies, and theoretical validity regions.

### 9. Validate the inference

Predeclare the checks that matter for the claim. Typical checks include:

- benchmark event yields and units reproduce the experiment's published example;
- detector response probabilities are normalized and efficiencies are applied exactly once;
- bin expectations sum consistently to the total accepted yield;
- Poisson likelihood reduces correctly in empty-bin and large-count limits;
- nuisance constraints and correlations match the source data;
- optimizer convergence is stable under multiple starts and parameter scaling;
- profile contours are stable under scan refinement;
- pseudo-experiment coverage or test-statistic distributions validate the chosen asymptotic approximation where needed;
- independent calculation or implementation reproduces the key likelihood values and contours.

Keep computed, archived, numerically validated, independently cross-checked, and physically validated statuses separate. A best-fit point or a smooth contour is not by itself evidence that the detector model or statistical calibration is correct.

## Required deliverables

For a substantive inference task, provide:

1. theory-to-observable mapping and conventions;
2. differential rate and detector-response definition;
3. observed data, binning, signal and background expectations;
4. complete likelihood, auxiliary constraints, and nuisance parameter definitions;
5. parameter-of-interest definition and profiling prescription;
6. test statistic, asymptotic or toy calibration, and confidence construction;
7. best-fit values, confidence regions or limits, goodness-of-fit, and expected predictions;
8. convergence, coverage, and independent-validation results as appropriate;
9. source/data hashes, exact code revision, environment, run settings, native outputs, and archive record for substantive computations.

Stop when the predeclared acceptance criteria pass. Do not add scans or statistical procedures that do not answer the stated inferential question.

## Primary references

- G. Cowan, K. Cranmer, E. Gross, and O. Vitells, "Asymptotic formulae for likelihood-based tests of new physics," Eur. Phys. J. C 71, 1554 (2011), arXiv:1007.1727.
- Particle Data Group, Review of Particle Physics, 2025 update, Sec. 40: Statistics (G. Cowan and L. Lista).
- G. J. Feldman and R. D. Cousins, "A Unified Approach to the Classical Statistical Analysis of Small Signals," Phys. Rev. D 57, 3873 (1998), arXiv:physics/9711021.
- E. Gross and O. Vitells, "Trial factors for the look elsewhere effect in high energy physics," Eur. Phys. J. C 70, 525 (2010), arXiv:1005.1891.
