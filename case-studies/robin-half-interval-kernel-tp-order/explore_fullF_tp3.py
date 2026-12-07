#!/usr/bin/env python3
"""Explore TP3 minors of finite truncations of the Robin smoothing CDF product."""
import json
import platform
import sys
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.optimize import brentq

root=Path(__file__).resolve().parent
p=json.loads((root/'fullF-input.json').read_text())
a=float(p['left_robin_a']); b=float(p['right_robin_b'])
L=float(p['half_interval_length_L']); d=float(p['cut_distance_d'])
mp.mp.dps=int(p['precision_digits'])
ts=[float(x) for x in p['t_points']]
us=[float(x) for x in p['u_points']]

def build_cdf(M):
    def W(k):
        return (a+b)*np.cos(k)+(a*b/k-k)*np.sin(k)
    ks=[brentq(W,1e-9,np.pi-1e-9)]
    for n in range(1,M):
        ks.append(brentq(W,n*np.pi+1e-8,(n+1)*np.pi-1e-8))
    lam=np.asarray(ks)**2
    nd=np.asarray([((n+0.5)*np.pi/L)**2 for n in range(M)])
    cd=np.asarray([((n+0.5)*np.pi/d)**2 for n in range(M)])
    nu=np.sort(np.concatenate([nd,cd]))[:M]
    if not np.all(nu>=lam):
        raise RuntimeError('source ordering nu_n >= lambda_n failed')
    lam_mp=[mp.mpf(str(x)) for x in lam]
    nu_mp=[mp.mpf(str(x)) for x in nu]
    def laplace(s):
        out=mp.mpf(1)
        for l,v in zip(lam_mp,nu_mp):
            out *= (1+s/v)/(1+s/l)
        return out
    def cdf(t):
        return mp.invertlaplace(lambda s: laplace(s)/s,mp.mpf(str(t)),method='dehoog')
    return cdf

rows=[]
for M in p['product_truncations']:
    cdf=build_cdf(int(M))
    matrix=[]
    for t in ts:
        row=[]
        for u in us:
            tau=t-u
            row.append(mp.mpf(0) if tau<0 else cdf(tau))
        matrix.append(row)
    determinant=mp.det(mp.matrix(matrix))
    rows.append({
      'truncation_M':int(M),
      'matrix':[[mp.nstr(v,25) for v in row] for row in matrix],
      'determinant':mp.nstr(determinant,35),
      'negative_minor':bool(determinant<0)
    })
result={
  'model':'homogeneous Robin half-interval smoothing CDF product',
  'a':a,'b':b,'L':L,'d':d,
  't_points':ts,'u_points':us,
  'results':rows,
  'python':sys.version,'platform':platform.platform(),
  'numpy':np.__version__,'scipy':__import__('scipy').__version__,'mpmath':mp.__version__,
  'interpretation':'finite-product numerical exploration only; convergence to the infinite product and sign of the limiting minor require a separate tail enclosure'
}
(root/'fullF-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
