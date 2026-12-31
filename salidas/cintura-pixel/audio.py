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
slip,fall,belt,bag,don,op,rec,mar,sew,mire,toss,jump,end=0,at('cae')-.12,at('y')-.1,at('parece')-.1,at('don')-.25,at('abrió')-.05,at('recogió')-.1,at('maría')-.25,at('cosió')-.25,at('mire')-.25,at('correa',2)-.05,at('y',2)-.05,at('te')-.25
def slide(f0,f1,d): t=tt(d); f=f0+(f1-f0)*t/d; return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.minimum(1,(d-t)/.05)
add(slip,slide(620,430,.7),.05); add(fall,slide(900,160,.38),.12); add(fall+.36,thud(),.9); arp(fall+.45,(392,330,262),.1,.1)
for T in (belt,don,mar,mire,end): add(T-.25,whoosh(),.35)
add(belt+.15,snip(),.5); add(bag,slide(150,520,.8),.07); add(at('bolsa'),thud(),.7)
for i in range(6): add(op+i*.13,snip(),.36)
add(rec,slide(300,760,.6),.06); add(rec+.62,thud(),.35)
for i in range(12): add(mar+.3+i*.11,blip(650+i*45,.05),.08)
add(toss,whoosh(.6),.5); add(jump,slide(300,900,.25),.09); add(jump+.62,thud(),.6); arp(at('cae',1),(784,988,1175,1568,1976),.11); arp(at('guarda'),(988,1319),.12,.1); arp(at('tráelo'),(523,659,784,1047))
def bass(a,b,seq,g):
    T=a;k=0
    while T<b: add(T,lp(blip(seq[k%len(seq)],.2),12),g); T+=.21; k+=1
A=[131,165,196,165,110,131,165,131]; bass(0,belt,[110,131,98,110],.07); bass(belt,don,[98,104,110,104],.07); bass(don,D-.6,A+[87,110,131,110,98,123,147,123],.07)
v=np.zeros(N,np.float32); p=f'{H}/voz_cruda.mp3'; voz=os.path.exists(p)
if voz:
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)[:N]; v[:len(r)]=r
out=np.clip(v+fx*(.8 if voz else 1.3),-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',sys.argv[1]],input=out.astype(np.float32).tobytes()); print('voz' if voz else 'sin voz',D)
