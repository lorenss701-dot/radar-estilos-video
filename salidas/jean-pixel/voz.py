"""Arma voz.mp3 y timings.json con la locución de jean-2d (0 créditos) + efectos y base sintetizados aquí."""
import json, os, subprocess, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(H,'..','jean-2d'); SR=44100; DUR=29.4
raw=subprocess.run(['ffmpeg','-v','error','-i',f'{S}/voz.mp3','-af','loudnorm=I=-16:TP=-1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.float32); wd=json.load(open(f'{S}/timings.json'))['words']
# inicio, fin en la fuente -> inicio en el video
CL=[(0,1.95,.3),(3.95,5.62,3.6),(5.62,7.05,8.2),(7.15,8.24,10.3),(8.36,11.28,11.7),(11.40,13.94,14.8),(13.94,15.54,18.6),(18.42,20.8,20.5),(23.38,25.85,23.2),(25.86,28.7,25.8)]
def low(t,r=.03):
    c=np.arange(max(0,t-r),min(t+r,len(a)/SR-.01),.004); n=int(.008*SR)
    return c[np.argmin([np.sum(a[max(0,int(x*SR)-n):int(x*SR)+n]**2) for x in c])]
N=int(DUR*SR); v=np.zeros(N,np.float32); words=[]
for s,e,T in CL:
    s2,e2=(low(s) if s else 0),low(e); x=a[int(s2*SR):int(e2*SR)].copy(); f=int(.012*SR)
    x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); i=int(T*SR); v[i:i+len(x)]+=x
    for w in wd:
        if s2<(w['s']+w['e'])/2<e2: words.append({'w':w['w'],'s':round(T+max(0,w['s']-s2),3),'e':round(T+min(e2,w['e'])-s2,3)})
rng=np.random.default_rng(7); fx=np.zeros(N,np.float32)
def add(t,z,g):
    i=int(t*SR); z=z[:N-i]; fx[i:i+len(z)]+=(z*g).astype(np.float32)
def tt(d): return np.arange(int(d*SR))/SR
def lp(z,k): return np.convolve(z,np.ones(k)/k,'same')
def step(): t=tt(.12); return lp(rng.standard_normal(len(t)),30)*np.exp(-t*40)*3+np.sin(2*np.pi*70*t)*np.exp(-t*35)
def snap(): t=tt(.16); return rng.standard_normal(len(t))*np.exp(-t*90)+np.sign(np.sin(2*np.pi*(500-1800*t)*t))*np.exp(-t*35)*.5
def rub(d): t=tt(d); return np.diff(lp(rng.standard_normal(len(t)+1),9))*np.sin(np.pi*t/d)**2*6
def whoosh(d,up=1): t=tt(d); z=rng.standard_normal(len(t)); m=(t/d if up else 1-t/d); return (lp(z,40)*(1-m)*3+lp(z,8)*m)*np.sin(np.pi*t/d)**2
def blip(f,d=.09): t=tt(d); return np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*22)
STEP=.42
for k in range(6): add(.1+k*STEP,step(),.22)
for k in range(12): add(18.45+k*STEP,step(),.14)
for T,d,u in [(2.3,1.1,1),(9.8,.8,0),(11.3,.8,1),(17.9,.8,0),(22.9,.5,0)]: add(T,whoosh(d,u),.3)
for k in range(12): add(3.5+k*.39,rub(.37),.16)
for T in (6.2,6.9,7.5,8.1): add(T,snap(),.5)
t=tt(1.0); add(8.1,lp(rng.standard_normal(len(t)),4)*(np.sin(2*np.pi*38*t)>.2)*np.exp(-t*3.5),.3)   # rasgado
t=tt(.2); add(14.0,np.sin(2*np.pi*90*t)*np.exp(-t*22),.6)
for k in range(9): add(15.0+k*.3,blip(880+k*40,.05),.07)
for k,f in enumerate((523,659,784,1047)): add(18.0+k*.09,blip(f,.16),.12)
for k,f in enumerate((392,523,659,784)): add(25.7+k*.1,blip(f,.16),.1)
# bajo chiptune original: menor en el daño, mayor en el arreglo
def bass(T0,T1,seq,g):
    T=T0;k=0
    while T<T1: add(T,lp(blip(seq[k%len(seq)],.2),12),g); T+=.21; k+=1
bass(0,2.3,[131,131,196,131],.09); bass(3.5,9.6,[110,110,104,110,131,110,104,98],.08); bass(11.8,28.8,[131,196,165,196,110,165,131,165,87,131,110,131,98,147,123,147],.07)
out=np.clip(v+fx*.8,-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{H}/voz.mp3'],input=out.astype(np.float32).tobytes())
json.dump({'duration':DUR,'voz':'Alvaro - Clara y cercana, reutilizada de jean-2d','words':words},open(f'{H}/timings.json','w'),ensure_ascii=False)
print(' '.join(f"{w['w']}[{w['s']}]" for w in words))
