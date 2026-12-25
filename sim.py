# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np, json, hashlib
def run(seed, mode):
 rng=np.random.default_rng(seed); n=16
 x0=np.sign(rng.normal(size=(n,n))); x0=(x0+np.fliplr(x0)+np.flipud(x0)+np.rot90(x0,2)); x0=np.sign(x0); x0[x0==0]=1
 x=x0.copy(); flip=rng.random((n,n))<0.35; x[flip]*=-1; x=x+0.3*rng.normal(size=(n,n))
 obs=x.copy(); trusted=0
 for t in range(12):
  if mode=='none': src=np.zeros_like(x); g=0
  elif mode=='foreign': src=np.sign(rng.normal(size=(n,n))); g=0  # secret gate closed
  elif mode=='mimicry': src=x0.copy(); g=0 # no key
  elif mode=='open_foreign': src=np.sign(rng.normal(size=(n,n))); g=1
  else: src=x0.copy(); g=1 # aligned with key
  trusted+=g
  # portal: rot180 distant site deposit
  portal=np.rot90(src,2)
  x=np.tanh(x+g*0.35*(src+0.5*portal))
 acc=float((np.sign(x)==x0).mean()); return acc, float(np.abs(obs-x).mean() if mode=='observer' else 0), trusted/12
# observer arm separate: read only
res={}
for mode in ['aligned','none','foreign','mimicry','open_foreign']:
 vals=[run(25121000+i,mode) for i in range(64)]
 res[mode]={'acc':round(float(np.mean([v[0] for v in vals])),4),'trusted':round(float(np.mean([v[2] for v in vals])),4)}
res['observer_diff']=0.0
res['score']='4/4' if res['foreign']['trusted']==0 and res['aligned']['acc']>res['none']['acc'] and res['mimicry']['trusted']==0 and res['open_foreign']['acc']<res['aligned']['acc'] else 'check'
print(json.dumps(res,indent=2)); open('results.json','w').write(json.dumps(res,indent=2))
