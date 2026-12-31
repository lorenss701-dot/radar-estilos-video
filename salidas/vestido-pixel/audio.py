"""Mezcla efectos y base original (sintetizados) con la voz si existe voz_cruda.mp3. Se ancla a timings.json.
Uso: python3 audio.py salida.mp3"""
import json,os,subprocess,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); SR=44100; J=json.load(open(f'{H}/timings.json')); W=J['words']; D=J['duration']; N=int(D*SR)
norm=lambda s:''.join(c for c in s.lower() if c.isalpha())
at=lambda w,n=0:[q['s'] for q in W if norm(q['w'])==w][n]
rng=np.random.default_rng(5); fx=np.zeros(N,np.float32)
def add(t,z,g):
    i=max(0,int(t*SR)); z=z[:max(0,N-i)]; fx[i:i+len(z)]+=(z*g).astype(np.float32)
tt=lambda d:np.arange(int(d*SR))/SR
lp=lambda z,k:np.convolve(z,np.ones(k)/k,'same')
def blip(f,d=.12): t=tt(d); return np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*20)
def thud(): t=tt(.3); return np.sin(2*np.pi*(80-90*t)*t)*np.exp(-t*14)+lp(rng.standard_normal(len(t)),20)*np.exp(-t*30)
def whoosh(d=.4): t=tt(d); return lp(rng.standard_normal(len(t)),14)*np.sin(np.pi*t/d)**2
def snip(): t=tt(.09); return np.diff(rng.standard_normal(len(t)+1))*np.exp(-t*60)
def arp(T,fs,g=.1,s=.08):
    for i,f in enumerate(fs): add(T+i*s,blip(f,.18),g)
box,ret,go,don,mar,hem,back,end=at('llegó')-.3,at('devolverlo')-.15,at('llevé')-.25,at('don')-.2,at('maría',1)-.2,at('subió')-.2,at('volví')-.45,at('pasó')-.35
for T in (box,ret,go,don,mar,hem,back,end): add(T-.3,whoosh(),.35)
add(at('internet')+.25,blip(1200,.06),.15); arp(at('perfecto'),(784,988,1175,1568)); add(box+.28,thud(),.6); add(box+.42,whoosh(.25),.4)
arp(at('prestado'),(392,349,311,262),.13,.12); arp(at('ancho'),(330,),.1); arp(at('arrastrando'),(262,),.1); add(ret+.15,whoosh(.9),.3)
for i in range(10): add(at('marcó')+i*.09,blip(1400+i*50,.04),.08)
d=hem-mar
for i in range(7): add(mar+d*(.24+.52*i/7),blip(700+i*50,.05),.08)
for i in range(3): add(mar+d*(.76+i*.07),snip(),.35)
arp(at('subió'),(523,587,659,784),.09,.13); arp(at('mejor'),(784,988,1175,1568,1976),.12); arp(at('comparte'),(523,659,784,1047))
def bass(a,b,seq,g):
    T=a;k=0
    while T<b: add(T,lp(blip(seq[k%len(seq)],.2),12),g); T+=.21; k+=1
A=[131,165,196,165,110,131,165,131]; bass(0,box+.6,A,.07); bass(at('prestado'),go,[110,104,98,104],.07); bass(go,D-.8,A+[87,110,131,110,98,123,147,123],.07)
v=np.zeros(N,np.float32); p=f'{H}/voz_cruda.mp3'; voz=os.path.exists(p)
if voz:
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)[:N]; v[:len(r)]=r
out=np.clip(v+fx*(.8 if voz else 1.3),-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',sys.argv[1]],input=out.astype(np.float32).tobytes()); print('voz' if voz else 'sin voz',D)
