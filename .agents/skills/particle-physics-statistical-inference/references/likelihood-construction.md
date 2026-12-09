# Likelihood Construction for Particle-Physics Data

## 1. Likelihood is a probability model for the observed data

For observed data D and model parameters (theta, nu), write

\[
\mathcal L(\theta,\nu)=P(D|\theta,\nu),
\]

where theta denotes parameters of interest and nu nuisance parameters. The likelihood is a function of parameters with the observed data held fixed; it is not a posterior density for the parameters.

## 2. Binned Poisson likelihood

For independent analysis bins i, observed counts n_i and expected counts

\[
\mu_i(\theta,\nu)=s_i(\theta,\nu)+b_i(\nu),
\]

the data likelihood is

\[
\mathcal L_{\rm bins}(\theta,\nu)=
\prod_i\frac{\mu_i(\theta,\nu)^{n_i}
 e^{-\mu_i(\theta,\nu)}}{n_i!}.
\]

The log-likelihood is

\[
\ln\mathcal L_{\rm bins}=
\sum_i\left[n_i\ln\mu_i-\mu_i-\ln(n_i!)\right].
\]

For an empty bin, the contribution is \(-\mu_i\), since \(0\ln\mu_i\) is defined as zero. Keep the factorial term when an absolute likelihood value is needed; it cancels in parameter ratios only when the observed data are fixed.

## 3. Auxiliary constraints and nuisance parameters

Include control samples, calibration measurements, and external constraints through auxiliary likelihood terms:

\[
\mathcal L(\theta,\nu)=
\mathcal L_{\rm bins}(\theta,\nu)
\prod_a C_a(a_a|\nu).
\]

Examples include Gaussian constraints for approximately normal calibration measurements, log-normal constraints for positive multiplicative uncertainties, and Poisson terms for auxiliary event counts. Preserve covariance and shared nuisance parameters. A Gaussian penalty is not a generic replacement for a known non-Gaussian auxiliary measurement.

## 4. Extended unbinned likelihood

For event-level observables x_j and differential event intensity \(\lambda(x|\theta,\nu)\), the extended likelihood is, up to parameter-independent factors,

\[
\mathcal L_{\rm unbinned}(\theta,\nu)=
\exp[-\nu_{\rm tot}(\theta,\nu)]
\prod_{j=1}^{N}\lambda(x_j|\theta,\nu),
\qquad
\nu_{\rm tot}=\int_{\rm analysis\ region}dx\,\lambda(x|\theta,\nu).
\]

This includes both the total event yield and the shape information. If conditioning on the observed total count is intended, use the corresponding non-extended likelihood and state that choice.

## 5. Likelihood-ratio deviance for goodness of fit

For independent Poisson bins compared with a saturated model, the Poisson deviance is

\[
D=2\sum_i\left[\mu_i-n_i+n_i\ln\left(\frac{n_i}{\mu_i}\right)\right],
\]

where the logarithmic term is zero for n_i=0. Its asymptotic chi-square approximation requires suitable regularity and sufficiently informative data. For sparse counts, boundaries, or complex nuisance models, calibrate the goodness-of-fit statistic with pseudo-experiments or another justified method.

Do not confuse this saturated-model goodness-of-fit deviance with the profile-likelihood ratio used to construct a confidence region for a specified set of physical parameters.

## 6. Numerical and modeling checks

- Verify each expected count is nonnegative and dimensionless.
- Check that signal and background are added at the correct stage and in the correct categories.
- Check that efficiency, acceptance, and response are not double counted.
- Verify the likelihood is finite at the physical parameter boundaries.
- Check empty bins and zero-background limits explicitly.
- Preserve correlations among shared nuisance parameters.
- Distinguish fixed-total multinomial shape fits from extended Poisson fits that use rate information.
- Do not treat weighted histogram contents as Poisson counts without an appropriate statistical model.
