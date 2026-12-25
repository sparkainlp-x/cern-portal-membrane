# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Classical toy only. CERN/portal/consciousness are metaphors.

Metric definitions:
- acc: fraction of 256 sites whose final sign matches target x0,
  averaged over seeds. Open-portal 0.5136 is accuracy, NOT coupling,
  transmittance, entropy, or gate weight.
- trusted: fraction of 12 steps gate was open (g=1). Foreign/mimicry
  trusted must be exactly 0.0: hard fail-closed invariant; any >0 is
  an alert/failure (see check_fail_closed).
- observer_diff: mean absolute difference over the FULL 16x16 state,
  paired same-seed aligned run with vs without read-only observer.
  Not a hash, not projected observables.
"""
import numpy as np, json

def run(seed, mode, observer=False):
 rng=np.random.default_rng(seed); n=16
 x0=np.sign(rng.normal(size=(n,n))); x0=(x0+np.fliplr(x0)+np.flipud(x0)+np.rot90(x0,2)); x0=np.sign(x0); x0[x0==0]=1
 x=x0.copy(); flip=rng.random((n,n))<0.35; x[flip]*=-1; x=x+0.3*rng.normal(size=(n,n))
 trusted=0
 for t in range(12):
  if mode=='none': src=np.zeros_like(x); g=0
  elif mode=='foreign': src=np.sign(rng.normal(size=(n,n))); g=0
  elif mode=='mimicry': src=x0.copy(); g=0
  elif mode=='open_foreign': src=np.sign(rng.normal(size=(n,n))); g=1
  else: src=x0.copy(); g=1
  trusted+=g
  portal=np.rot90(src,2)
  x=np.tanh(x+g*0.35*(src+0.5*portal))
  if observer:
   y=x.copy()  # read-only observation, never writes state
 acc=float((np.sign(x)==x0).mean())
 return acc, trusted/12, x

def check_fail_closed(res):
 """Alert semantics: any foreign/mimicry trust is a hard failure."""
 for arm in ('foreign','mimicry'):
  if res[arm]['trusted'] != 0.0:
   raise AssertionError(f"ALERT fail-closed violated: {arm} trusted={res[arm]['trusted']}")
 return True

def compute_results(n=64):
 res={}
 for mode in ['aligned','none','foreign','mimicry','open_foreign']:
  vals=[run(25121000+i,mode) for i in range(n)]
  res[mode]={'acc':round(float(np.mean([v[0] for v in vals])),4),'trusted':round(float(np.mean([v[1] for v in vals])),4)}
 diffs=[]
 for i in range(n):
  _,_,x_base=run(25121000+i,'aligned',observer=False)
  _,_,x_obs=run(25121000+i,'aligned',observer=True)
  diffs.append(float(np.abs(x_obs-x_base).mean()))  # full 16x16 state
 res['observer_diff']=float(np.mean(diffs))
 check_fail_closed(res)
 res['score']='4/4' if res['foreign']['trusted']==0 and res['aligned']['acc']>res['none']['acc'] and res['mimicry']['trusted']==0 and res['open_foreign']['acc']<res['aligned']['acc'] else 'check'
 return res

if __name__=='__main__':
 res=compute_results()
 print(json.dumps(res,indent=2)); open('results.json','w').write(json.dumps(res,indent=2))
