#!/usr/bin/env python3
"""Evaluate a finite spectral-residue approximation to the homogeneous Robin smoothing CDF."""
import json, platform, sys
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.optimize import brentq

root=Path(__file__).resolve().parent
p=json.loads((root/'residue-input.json').read_text())
a=float(p['left_robin_a']); b=float(p['right_robin_b'])
L=float(p['half_interval_length_L']); d=float(p['cut_distance_d'])
J=int(p['zero_product_cutoff_J']); R=int(p['spectral_residues_retained'])
mp.mp.dps=int(p['precision_digits'])

def W(k): return (a+b)*np.cos(k)+(a*b/k-k)*np.sin(k)
ks=[brentq(W,1e-9,np.pi-1e-9)]
for n in range(1,J): ks.append(brentq(W,n*np.pi+1e-8,(n+1)*np.pi-1e-8))
lam=np.asarray(ks)**2
nd=np.asarray([((n+0.5)*np.pi/L)**2 for n in range(J)])
cd=np.asarray([((n+0.5)*np.pi/d)**2 for n in range(J)])
nu=np.sort(np.concatenate([nd,cd]))[:J]
LM=[mp.mpf(str(x)) for x in lam]
NM=[mp.mpf(str(x)) for x in nu]
res=[]
for n in range(R):
    ln=LM[n]
    coeff=1-ln/NM[n]
    for j in range(J):
        if j!=n:
            coeff *= (1-ln/NM[j])/(1-ln/LM[j])
    res.append(coeff)

ts=[float(x) for x in p['t_points']]; us=[float(x) for x in p['u_points']]
mat=[]
for t in ts:
    row=[]
    for u in us:
        tau=t-u
        if tau<0: row.append(mp.mpf(0))
        else: row.append(1-sum(res[n]*mp.e**(-LM[n]*tau) for n in range(R)))
    mat.append(row)
det=mp.det(mp.matrix(mat))
result={
  'a':a,'b':b,'L':L,'d':d,'zero_product_cutoff_J':J,'spectral_residues_retained':R,
  't_points':ts,'u_points':us,
  'matrix':[[mp.nstr(v,25) for v in row] for row in mat],
  'determinant':mp.nstr(det,35),
  'python':sys.version,'platform':platform.platform(),
  'numpy':np.__version__,'scipy':__import__('scipy').__version__,'mpmath':mp.__version__,
  'interpretation':'finite residue approximation; rigorous tail enclosure remains open'
}
(root/'residue-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
