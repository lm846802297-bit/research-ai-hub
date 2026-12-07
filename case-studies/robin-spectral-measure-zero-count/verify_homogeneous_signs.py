#!/usr/bin/env python3
"""Numerically inspect high-mode Robin spectral coefficient signs."""
import json
import platform
import sys
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import brentq

root = Path(__file__).resolve().parent
p = json.loads((root / "input.json").read_text())
a = float(p["left_robin_a"])
b = float(p["right_robin_b"])
y = float(p["release_position_y"])
N = int(p["eigenmodes"])
threshold = float(p["zero_threshold"])

# For m=1, k_n solves (a+b)cos(k)+(ab/k-k)sin(k)=0.
def characteristic(k):
    return (a+b)*np.cos(k) + (a*b/k-k)*np.sin(k)

ks=[]
for n in range(1,N+1):
    lo=n*np.pi-0.45*np.pi
    hi=n*np.pi+0.45*np.pi
    ks.append(brentq(characteristic, lo, hi))
ks=np.asarray(ks)
# The positive eigenfunction normalization cancels from the sign.
phi_y=np.cos(ks*y)+(a/ks)*np.sin(ks*y)
phi_0=np.ones_like(ks)
phi_1=np.cos(ks)+(a/ks)*np.sin(ks)
boundary=b*phi_1-a*phi_0
raw=phi_y*boundary
signs=np.sign(raw)
nonzero=signs[np.abs(raw)>threshold]
changes=int(np.count_nonzero(nonzero[1:]*nonzero[:-1]<0))

result={
    "model":"homogeneous natural-scale Robin diffusion, m(x)=1",
    "a":a,"b":b,"y":y,"eigenmodes":N,
    "sign_changes_in_computed_nonzero_beta_coefficients":changes,
    "nonzero_coefficients":int(nonzero.size),
    "first_30_signs":"".join("+" if s>0 else "-" for s in signs[:30]),
    "last_30_signs":"".join("+" if s>0 else "-" for s in signs[-30:]),
    "max_abs_k_minus_npi_last_50":float(np.max(np.abs(ks[-50:]-np.arange(N-49,N+1)*np.pi))),
    "threshold":threshold,
    "python":sys.version,
    "platform":platform.platform(),
    "numpy":np.__version__,
    "scipy":scipy.__version__,
    "interpretation":"finite numerical witness of oscillatory coefficient signs; not a proof of infinite sign variation"
}
(root/"result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
