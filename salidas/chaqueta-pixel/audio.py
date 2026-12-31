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
zp,no,tr,boss,laugh,buy,go,don,mar,up,win,end=at('se')-.15,at('no')-.12,at('le')-.15,at('y',1)-.15,at('feliz'),at('ya')-.15,at('pero')-.1,at('don')-.2,at('maría',1)-.25,at('nueva')+.1,at('ahora')-.3,at('tu')-.3
rain=lp(rng.standard_normal(N),6); env=np.zeros(N,np.float32); k=np.arange(N)/SR
for q,r in ((0,zp),(tr,buy),(win,end)): env=np.maximum(env,np.clip(np.minimum((k-q)/.2+(q==0),(r-k)/.3),0,1))
fx+=(rain*env*.07).astype(np.float32)
def motor(d): t=tt(d); return lp(np.sign(np.sin(2*np.pi*(62+5*np.sin(9*t))*t)),30)*np.minimum(1,np.minimum(t/.1,(d-t)/.2))
def zipz(a,b,f0,f1,g):
    n=int((b-a)/.045)
    for i in range(n): z=tt(.035); add(a+i*.045,np.diff(rng.standard_normal(len(z)+1))*np.exp(-z*130)*g+blip(f0+(f1-f0)*i/n,.035)*g*.12,1)
add(0,motor(zp),.1); add(go+.1,motor(1.5),.1); add(win,motor(end-win),.09)
for T in (zp,no,tr,boss,buy,go,don,mar,win,end): add(T-.3,whoosh(),.35)
zipz(zp+.15,no-.35,300,700,.3); add(no,thud(),.6)
for i in range(9): add(no+.3+i*.06,blip(900-i*70,.05),.09); add(no+.3+i*.08,snip(),.3)
for w in ('ganchos','cinta','hasta'): add(at(w)-.1,thud(),.4); arp(at(w)-.05,(523,659),.09,.08)
for q in (at('cinta')-.3,at('hasta')-.3,boss-.2): add(q,snip(),.4); arp(q,(392,311),.1,.09)
for q in (laugh-.08,laugh+.25): z=tt(.8); add(q,lp(rng.standard_normal(len(z)),30)*np.exp(-z*4.5),1.2)
arp(buy+.4,(784,740,698),.09,.1); arp(go,(523,659,784),.1,.09)
for i in range(8): add(at('quitó')+i*.24,snip(),.34)
sw=at('cosió')-.1
for i in range(8): add(sw+i*(up-sw)/8,blip(700+i*50,.05),.08)
zipz(up,up+.7,400,1300,.34); arp(up+.65,(784,988,1175,1568),.12,.08); arp(at('voy')-.1,(784,988,1175,1568,1976),.11); arp(at('comparte'),(523,659,784,1047))
def bass(a,b,seq,g):
    T=a;k=0
    while T<b: add(T,lp(blip(seq[k%len(seq)],.2),12),g); T+=.21; k+=1
A=[131,165,196,165,110,131,165,131]; bass(0,zp,[110,131,98,110],.07); bass(zp,no,A,.05); bass(tr,buy,[110,104,98,104],.07); bass(go,D-.8,A+[87,110,131,110,98,123,147,123],.07)
v=np.zeros(N,np.float32); p=f'{H}/voz_cruda.mp3'; voz=os.path.exists(p)
if voz:
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)[:N]; v[:len(r)]=r
out=np.clip(v+fx*(.8 if voz else 1.3),-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',sys.argv[1]],input=out.astype(np.float32).tobytes()); print('voz' if voz else 'sin voz',D)
