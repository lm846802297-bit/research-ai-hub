#!/usr/bin/env python3
"""Evaluate a 3x3 minor of an atom-plus-exponential CDF translation kernel."""
import json
import platform
import sys
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parent
p=json.loads((root/'input.json').read_text())
r=float(p['atom_mass'])
lam=float(p['exponential_rate'])
t=np.asarray(p['t_points'],dtype=float)
u=np.asarray(p['u_points'],dtype=float)
c=1.0-r

def cdf(x):
    return np.where(x<0.0,0.0,1.0-c*np.exp(-lam*np.maximum(x,0.0)))

M=cdf(t[:,None]-u[None,:])
det=float(np.linalg.det(M))
result={
  'atom_mass':r,
  'exponential_rate':lam,
  't_points':t.tolist(),
  'u_points':u.tolist(),
  'kernel_matrix':M.tolist(),
  'determinant':det,
  'TP3_at_test_minor':bool(det>=-1e-14),
  'python':sys.version,
  'platform':platform.platform(),
  'numpy':np.__version__,
  'interpretation':'negative ordered 3x3 minor disproves TP3 for this elementary delay CDF'
}
(root/'result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
