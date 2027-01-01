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
perd,soup,sip,data,wash,fib,shr,corta,shop,care,son,chk,don,mark,mar,back,hand,end=at('perdón')-.12,at('esta')-.15,at('tomó')-.1,at('un')-.2,at('lávala')-.05,at('el')-.15,at('encoger')-.15,at('te')-.15,at('en')-.2,at('cuidamos')-.1,at('santiago')-.2,at('agenda')-.05,at('don')-.2,at('marca')-.05,at('maría')-.25,at('mucho',1)-.2,at('ahora')-.1,at('guarda')-.2
def slide(f0,f1,d): t=tt(d); f=f0+(f1-f0)*t/d; return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.minimum(1,(d-t)/.05)
def agua(d): t=tt(d); return lp(rng.standard_normal(len(t)),9)*(.6+.4*np.sin(2*np.pi*1.6*t))*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
for i in range(4): add(.05+i*.21,whoosh(.18),.3); add(back+.1+i*.21,whoosh(.18),.25)
add(perd,slide(620,180,.4),.1); add(soup+.4,thud(),.5)
for i in range(8): add(sip+i*.09,slide(260+i*30,420+i*40,.07),.06)
add(sip,agua(.8),.35); arp(data+.05,(784,1175),.12,.1); add(wash,agua(fib-wash),.3); add(shr,slide(900,350,.6),.07); add(shr+.6,thud(),.4); add(corta,slide(300,950,.28),.1)
for T in (soup,data,fib,corta,shop,son,don,mar,back,end): add(T-.25,whoosh(),.33)
arp(care,(659,784,988),.1,.09); add(chk,blip(988),.1); add(chk+.1,blip(1318),.1)
for i in range(3): add(mark+i*.1,snip(),.3)
for i in range(10): add(mar+.55+i*.12,blip(650+i*50,.05),.07)
arp(hand,(784,988,1175,1568,1976),.11); arp(end+.1,(988,1319),.12,.1); arp(at('tráenos'),(523,659,784,1047))
def bass(a,b,seq,g):
    T=a;k=0
    while T<b: add(T,lp(blip(seq[k%len(seq)],.2),12),g); T+=.21; k+=1
A=[131,165,196,165,110,131,165,131]; bass(0,perd,A,.06); bass(perd,data,[98,104,110,104],.07); bass(data,shop,[147,175,220,175],.05); bass(shop,D-.6,A+[87,110,131,110,98,123,147,123],.065)
v=np.zeros(N,np.float32); p=f'{H}/voz_cruda.mp3'; voz=os.path.exists(p)
if voz:
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)[:N]; v[:len(r)]=r
out=np.clip(v+fx*(.8 if voz else 1.3),-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',sys.argv[1]],input=out.astype(np.float32).tobytes()); print('voz' if voz else 'sin voz',D)
