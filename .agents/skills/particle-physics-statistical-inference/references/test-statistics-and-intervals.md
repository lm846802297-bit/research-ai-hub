# Likelihood-Ratio Tests, Confidence Regions, and Limits

## 1. Profile-likelihood ratio

For parameters of interest psi and nuisance parameters eta,

\[
\lambda_p(\psi)=
\frac{\mathcal L(\psi,\widehat{\widehat\eta}(\psi))}
{\mathcal L(\widehat\psi,\widehat\eta)},
\qquad
q(\psi)=-2\ln\lambda_p(\psi).
\]

At each tested psi, re-fit eta while holding psi fixed. The denominator is the global maximum. The statistic is nonnegative and equals zero at the global maximum.

## 2. Wilks calibration for likelihood contours

Under large-sample regularity conditions, q(psi) approaches a chi-square distribution with degrees of freedom equal to the number k of parameters of interest. Common two-sided contour thresholds are:

| k | 68.27% | 90% | 95% | 99% |
|---|---:|---:|---:|---:|
| 1 | 1.00 | 2.71 | 3.84 | 6.63 |
| 2 | 2.30 | 4.61 | 5.99 | 9.21 |

These thresholds describe the stated likelihood-contour construction. Do not transfer a one-parameter threshold to a joint two-parameter contour. Do not use these generic thresholds as automatic critical values for one-sided upper limits, discovery tests, CLs, goodness-of-fit, or a model comparison with nonstandard asymptotics.

Regularity issues include parameters on physical boundaries, weakly identified parameters, very low event counts, discrete nuisance parameters, non-nested models, and nuisance parameters present only under the alternative. In these cases use a justified test-statistic distribution, Monte Carlo pseudo-experiments, a Neyman construction, or a suitable experiment-provided calibration.

## 3. Discovery and upper-limit statistics

For a nonnegative signal-strength parameter mu, a discovery test compares the background-only point mu=0 with mu>0. A one-sided statistic q0 is constructed so that downward fluctuations or a negative unconstrained signal estimate do not count as positive discovery evidence. The p-value is the background-only probability of obtaining a statistic at least as signal-like as observed.

For an upper limit, use a one-sided statistic q_mu and its sampling distribution under the tested mu. The ordering, physical boundary, and treatment of negative unconstrained estimates must match the adopted prescription. State whether the result is a one-sided upper limit or a two-sided interval.

For a one-sided p-value p, the Gaussian-equivalent significance is

\[
Z=\Phi^{-1}(1-p),
\]

where Phi is the standard-normal cumulative distribution. A discovery claim must also account for any look-elsewhere effect from scanning an unknown mass, position, energy, or other signal-location parameter.

## 4. CLs exclusion

In the common convention,

\[
CL_s=\frac{p_{s+b}}{CL_b}
=\frac{p_\mu}{1-p_b},
\]

where the p-values are computed from the same test statistic and specified tail convention. A parameter point is excluded at level 1-alpha when CLs <= alpha. Record the statistic, tail ordering, and definitions of p_mu and p_b; CLs conventions should be copied from the experiment's analysis rather than reconstructed from notation alone.

CLs is designed to reduce exclusion of parameter points to which the experiment has little sensitivity. It is not the same object as a Wilks likelihood contour or a Bayesian credible region.

## 5. Asimov data and expected sensitivity

The Asimov data set replaces observed counts by their expectation under a specified hypothesis. For bin i, n_i,A=mu_i(theta_true,nu_true). It can provide the median expected test statistic, significance, or limit in an appropriate asymptotic treatment. State the generating hypothesis and nuisance settings. Validate the approximation with pseudo-experiments when low counts, boundaries, or non-Gaussian behavior are important.

## 6. Pseudo-experiments and coverage

Generate pseudo-data under specified parameter points, refit each sample using the same fitting procedure, and build the empirical distribution of the statistic or interval coverage. Record random seeds, number of toys, nuisance-generation prescription, fit failures, and Monte Carlo uncertainty. Use toys to check:

- the null distribution of q0 or q_mu;
- coverage of reported confidence intervals or contours;
- the accuracy of Wilks/Wald approximations;
- expected-limit bands and the effect of nuisance parameters.

A toy study must reproduce the data-generation and fitting prescription. Do not generate nuisance parameters from a prior in a frequentist ensemble unless that hybrid construction is explicitly intended.

## 7. Expected and observed results

- **Observed**: calculated from the actual measured data.
- **Expected**: calculated under a stated generating hypothesis, often using Asimov data or pseudo-experiments.

Report both when the experiment's sensitivity or a possible data fluctuation matters. For expected bands, specify the quantiles and whether they are Gaussian-equivalent or empirical toy quantiles.

## 8. Frequentist and Bayesian outputs

A frequentist confidence interval is constructed by a procedure with a specified long-run coverage property. It does not assign a posterior probability to the fixed parameter after observing the data. A Bayesian credible interval is obtained from the posterior and depends on the likelihood and prior. Do not label one as the other.

## 9. Primary references

- G. Cowan, K. Cranmer, E. Gross, and O. Vitells, Eur. Phys. J. C 71, 1554 (2011), arXiv:1007.1727.
- Particle Data Group, Review of Particle Physics, 2025 update, Sec. 40: Statistics.
- G. J. Feldman and R. D. Cousins, Phys. Rev. D 57, 3873 (1998), arXiv:physics/9711021.
- E. Gross and O. Vitells, Eur. Phys. J. C 70, 525 (2010), arXiv:1005.1891.
