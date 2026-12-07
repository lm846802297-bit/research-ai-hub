#!/usr/bin/env python3
"""Verify the Liouville map for the natural-scale Robin diffusion profile."""
from __future__ import annotations
import json
import platform
import sys
from pathlib import Path

import numpy as np
import scipy
import sympy as sp
from scipy.integrate import quad
from scipy.special import ellipe

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input.json"
params = json.loads(INPUT.read_text())
eps = float(params["epsilon"])
a = float(params["a"])
b = float(params["b"])

x, e, c = sp.symbols("x e c", positive=True, real=True)
m = 1 + e * sp.cos(2 * sp.pi * x)
mp = sp.diff(m, x)
mpp = sp.diff(m, x, 2)
Vx = sp.factor(mpp / (4 * m**2) - 5 * mp**2 / (16 * m**3))
Vc = sp.factor(sp.pi**2 * e * (-c - sp.Rational(5, 4) * e + sp.Rational(1, 4) * e * c**2) / (1 + e * c)**3)
dVdc = sp.factor(sp.diff(Vc, c))

V0 = sp.simplify(Vx.subs({x: 0, e: eps}))
Vmid = sp.simplify(Vx.subs({x: sp.Rational(1, 2), e: eps}))
Vfun = sp.lambdify((x, e), Vx, "numpy")
# Test the differential-operator conjugation on a smooth function satisfying
# the original Robin endpoint conditions f'(0)=a f(0), f'(1)=-b f(1).
f_expr = 1 + a * x + (b - 2 * a) * x**2 + (a - b) * x**3
psi_expr = m**sp.Rational(1, 4) * f_expr
psi_s_expr = sp.diff(psi_expr, x) / sp.sqrt(m)
psi_ss_expr = sp.diff(psi_s_expr, x) / sp.sqrt(m)
transformed_K_expr = m**sp.Rational(1, 4) * (-sp.diff(f_expr, x, 2) / m)
schrodinger_expr = -psi_ss_expr + Vx * psi_expr
operator_residual_expr = sp.trigsimp(sp.simplify(schrodinger_expr - transformed_K_expr))
residual_fun = sp.lambdify((x, e), operator_residual_expr, "numpy")
operator_residual = float(np.max(np.abs(residual_fun(np.linspace(0.0, 1.0, 1001), eps))))

left_log_derivative = float((psi_s_expr / psi_expr).subs({x: 0, e: eps}))
right_log_derivative = float((psi_s_expr / psi_expr).subs({x: 1, e: eps}))
effective_a = a / np.sqrt(1 + eps)
effective_b = b / np.sqrt(1 + eps)
boundary_left_residual = abs(left_log_derivative - effective_a)
boundary_right_residual = abs(right_log_derivative + effective_b)
xs = np.linspace(0.0, 0.5, 10001)
vs = np.asarray(Vfun(xs, eps), dtype=float)
monotone = bool(np.all(np.diff(vs) >= -1e-10))

k = np.sqrt(2 * eps / (1 + eps))
optical_length = 2 * np.sqrt(1 + eps) * ellipe(k * k) / np.pi
boundary_scale = 1 / np.sqrt(1 + eps)

# Test the exact unitary norm identity for a nontrivial smooth function.
f = lambda z: 1.0 + z + z * z
mfun = lambda z: 1.0 + eps * np.cos(2 * np.pi * z)
original_norm = quad(lambda z: mfun(z) * f(z) ** 2, 0, 1, epsabs=1e-13)[0]
transformed_norm = quad(
    lambda z: np.sqrt(mfun(z)) * (mfun(z) ** 0.25 * f(z)) ** 2,
    0,
    1,
    epsabs=1e-13,
)[0]

result = {
    "epsilon": eps,
    "profile": "m(x)=1+epsilon*cos(2*pi*x)",
    "liouville_coordinate": "s(x)=integral_0^x sqrt(m(u)) du",
    "liouville_interval_length": float(optical_length),
    "elliptic_modulus": float(k),
    "effective_boundary_scale": float(boundary_scale),
    "input_left_robin_a": a,
    "input_right_robin_b": b,
    "effective_left_robin_value": float(effective_a),
    "effective_right_robin_value": float(effective_b),
    "operator_conjugation_max_abs_residual": operator_residual,
    "left_boundary_condition_abs_residual": float(boundary_left_residual),
    "right_boundary_condition_abs_residual": float(boundary_right_residual),
    "effective_left_robin": "a_eff=a/sqrt(1+epsilon)",
    "effective_right_robin": "b_eff=b/sqrt(1+epsilon)",
    "effective_potential_x": str(Vx),
    "effective_potential_cosine_form": str(Vc),
    "dV_dc": str(dVdc),
    "V_at_endpoint": float(V0),
    "V_at_midpoint": float(Vmid),
    "potential_monotone_increasing_on_half_interval_sampled": monotone,
    "analytic_dVdc_bracket_lower_bound": float(4 - 10 * eps - 14 * eps**2),
    "potential_sample_points": int(xs.size),
    "original_weighted_norm": float(original_norm),
    "transformed_norm": float(transformed_norm),
    "unitary_norm_abs_error": float(abs(original_norm - transformed_norm)),
    "python": sys.version,
    "platform": platform.platform(),
    "numpy": np.__version__,
    "scipy": scipy.__version__,
    "sympy": sp.__version__,
}
(ROOT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
