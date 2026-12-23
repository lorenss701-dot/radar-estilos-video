"""Arma voz.mp3 y timings.json con fragmentos de locuciones ya existentes (0 créditos) + efecto de cremallera."""
import json, os, subprocess, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..'); SR=44100
src={'B':'cambio-bolsillos-v3','C':'closet-prioridades'}
au={}; wd={}
for k,f in src.items():
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{R}/{f}/voz.mp3','-af','loudnorm=I=-16:TP=-1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout
    au[k]=np.frombuffer(raw,np.float32); wd[k]=json.load(open(f'{R}/{f}/timings.json'))['words']
# fuente, inicio, fin, pausa posterior
CL=[('C',4.04,4.55,.03),('C',2.60,4.03,.12),('B',2.02,3.74,.22),('C',14.04,14.78,.0),('C',16.36,17.54,.25),
    ('B',3.96,6.36,.0),('B',6.60,7.24,.25),('B',7.48,8.36,.0),('B',9.46,10.28,.25),('B',10.52,13.86,.2),
    ('B',13.97,16.55,.3),('C',17.54,19.92,.15),('C',19.94,23.12,.9)]
def low(a,t,r=.03):   # corte en el punto de menor energía cercano
    c=np.arange(max(0,t-r),t+r,.004); n=int(.008*SR)
    return c[np.argmin([np.sum(a[max(0,int(x*SR)-n):int(x*SR)+n]**2) for x in c])]
out=[np.zeros(int(.12*SR),np.float32)]; T=.12; words=[]; segs=[]
for k,s,e,g in CL:
    a=au[k]; s2,e2=low(a,s),low(a,min(e,len(a)/SR-.05)); x=a[int(s2*SR):int(e2*SR)].copy(); f=int(.012*SR)
    x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    for w in wd[k]:
        m=(w['s']+w['e'])/2
        if s2<m<e2: words.append({'w':w['w'].replace('Ce,','C,'),'s':round(T+max(0,w['s']-s2),3),'e':round(T+min(e2,w['e'])-s2,3)})
    segs.append(round(T,2)); out+=[x,np.zeros(int(g*SR),np.float32)]; T+=(len(x)+int(g*SR))/SR
v=np.concatenate(out); rng=np.random.default_rng(3)
def zipfx(d,f0,f1,vol):
    n=int(d*SR); t=np.arange(n)/SR; ph=np.cumsum(np.linspace(f0,f1,n))/SR; env=np.exp(-(ph%1)*7)
    z=np.diff(rng.standard_normal(n+1)); return (z*env*np.minimum(1,np.minimum(t,d-t)/.03)*vol).astype(np.float32)
FX=json.load(open(f'{H}/fx.json')) if os.path.exists(f'{H}/fx.json') else []
for t,d,f0,f1,vol in FX:
    z=zipfx(d,f0,f1,vol); i=int(t*SR); z=z[:len(v)-i]; v[i:i+len(z)]+=z
v=np.clip(v,-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{H}/voz.mp3'],input=v.astype(np.float32).tobytes())
json.dump({'duration':round(T,2),'voz':'Alvaro - Clara y cercana, unión de cambio-bolsillos-v3 y closet-prioridades','words':words},open(f'{H}/timings.json','w'),ensure_ascii=False)
print('dur',round(T,2),'segs',segs); print(' '.join(f"{w['w']}[{w['s']}]" for w in words))
