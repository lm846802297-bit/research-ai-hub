#!/usr/bin/env python3
"""Interval-certify a negative TP3 minor of the homogeneous Robin smoothing CDF."""
import json
import platform
import sys
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parent
p=json.loads((ROOT/'interval-input.json').read_text())
a=mp.mpf(str(p['left_robin_a']))
b=mp.mpf(str(p['right_robin_b']))
L=mp.mpf(str(p['half_interval_length_L']))
d=mp.mpf(str(p['cut_distance_d']))
N=int(p['spectral_modes_retained'])
mp.mp.dps=int(p['working_precision_digits'])
mp.iv.dps=int(p['interval_precision_digits'])
A=a+b
B=a*b
C=a+b+a*b
Aiv=mp.iv.mpf(str(A)); Biv=mp.iv.mpf(str(B)); Civ=mp.iv.mpf(str(C))
Liv=mp.iv.mpf(str(L)); div=mp.iv.mpf(str(d))
delta=mp.mpf(p['root_bracket_half_width'])

def W(k):
    return A*mp.cos(k)+(B/k-k)*mp.sin(k)

def W_iv(k):
    return Aiv*mp.iv.cos(k)+(Biv/k-k)*mp.iv.sin(k)

def Wk_iv(k):
    return -Aiv*mp.iv.sin(k)+(-Biv/(k*k)-1)*mp.iv.sin(k)+(Biv/k-k)*mp.iv.cos(k)

def endpoint_string(x):
    return mp.nstr(x,90)

def interval_bounds(x):
    return (mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1]))

roots=[]
lambdas=[]
coefficients=[]
for n in range(1,N+1):
    m=n-1
    if n==1:
        lo0=mp.sqrt(B)+mp.mpf('1e-8')
        hi0=mp.pi/2-mp.mpf('1e-8')
    else:
        lo0=m*mp.pi+mp.mpf('1e-8')
        hi0=m*mp.pi+mp.pi/2-mp.mpf('1e-8')
    root=mp.findroot(W,((lo0+hi0)/2,hi0-mp.mpf('1e-5')))
    lo=root-delta
    hi=root+delta
    lo_s=endpoint_string(lo)
    hi_s=endpoint_string(hi)
    wlo=W_iv(mp.iv.mpf([lo_s,lo_s]))
    whi=W_iv(mp.iv.mpf([hi_s,hi_s]))
    if m%2==0:
        assert interval_bounds(wlo)[0]>0 and interval_bounds(whi)[1]<0
    else:
        assert interval_bounds(wlo)[1]<0 and interval_bounds(whi)[0]>0
    k=mp.iv.mpf([lo_s,hi_s])
    lam=k*k
    wk=Wk_iv(k)
    coeff=-2*Civ*mp.iv.cos(k*Liv)*mp.iv.cos(k*div)/(k*wk)
    roots.append({'n':n,'lower':lo_s,'upper':hi_s})
    lambdas.append(lam)
    coefficients.append(coeff)

# For n>=31, kappa_n>= (n-1)pi. With A=3,B=2 and kappa>=2pi,
# tan(kappa)=A*kappa/(kappa^2-B) <= 6pi/(4pi^2-2) < 0.504.
# The Wronskian derivative identity gives |W_k|>kappa/2, hence
# |d_n| <= 4C/kappa^2 = 20/((n-1)^2*pi^2).
ts=[mp.mpf(str(x)) for x in p['t_points']]
us=[mp.mpf(str(x)) for x in p['u_points']]
tmin=min(t-u for t in ts for u in us if t-u>0)
c=mp.pi**2*tmin
log10_tail=mp.log10(20/mp.pi**2)-900*c/mp.log(10)-mp.log10(900)-mp.log10(1-mp.e**(-61*c))
tail=mp.power(10,log10_tail)
tail_iv=mp.iv.mpf([mp.nstr(-tail,90),mp.nstr(tail,90)])

matrix=[]
for t in ts:
    row=[]
    for u in us:
        tau=t-u
        if tau<0:
            row.append(mp.iv.mpf(0))
        else:
            tau_iv=mp.iv.mpf(mp.nstr(tau,90))
            value=mp.iv.mpf(1)
            for lam,coef in zip(lambdas,coefficients):
                value -= coef*mp.iv.exp(-lam*tau_iv)
            value += tail_iv
            row.append(value)
    matrix.append(row)

det=(matrix[0][0]*(matrix[1][1]*matrix[2][2]-matrix[1][2]*matrix[2][1])
     -matrix[0][1]*(matrix[1][0]*matrix[2][2]-matrix[1][2]*matrix[2][0])
     +matrix[0][2]*(matrix[1][0]*matrix[2][1]-matrix[1][1]*matrix[2][0]))
det_lo,det_hi=interval_bounds(det)
mat_json=[]
for row in matrix:
    mat_json.append([[mp.nstr(x,60) for x in interval_bounds(v)] for v in row])
result={
  'model':'homogeneous Robin half-interval smoothing CDF',
  'a':float(a),'b':float(b),'L':float(L),'d':float(d),
  'spectral_modes_retained':N,
  't_points':[float(x) for x in ts],'u_points':[float(x) for x in us],
  'root_bracket_count':len(roots),
  'first_root_bracket':roots[0],
  'last_root_bracket':roots[-1],
  'matrix_interval_bounds':mat_json,
  'minimum_positive_time_difference':mp.nstr(tmin,30),
  'tail_bound_log10':mp.nstr(log10_tail,30),
  'tail_absolute_bound':mp.nstr(tail,20),
  'determinant_interval':[mp.nstr(det_lo,60),mp.nstr(det_hi,60)],
  'negative_determinant_certified':bool(det_hi<0),
  'python':sys.version,
  'platform':platform.platform(),
  'mpmath_interval_precision_digits':int(p['interval_precision_digits']),
  'mpmath_working_precision_digits':int(p['working_precision_digits']),
  'interpretation':'interval enclosure of the first 30 exact spectral residues plus an analytic absolute tail bound'
}
(ROOT/'interval-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
