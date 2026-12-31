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
def sweep(f0,f1,d): t=tt(d); f=np.linspace(f0,f1,len(t)); return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.linspace(1,0,len(t))
ene,over,menu,go,shop,don,mar,win,end=at('en',1)-.25,at('nada',1)-.1,at('casi')-.2,at('llevé')-.1,at('sastrería')-.05,at('don')-.2,at('maría',1)-.15,at('ahora')-.3,at('diciembre',1)-.3
arp(.05,(523,659,784,1047),.1,.09)
for w in ('natilla','buñuelos','lechona'): add(at(w)+.02,blip(988,.07),.12); add(at(w)+.09,blip(1319,.25),.12)
for T in (ene,shop,don,win,end): add(T-.2,sweep(300,900,.2),.05)
add(at('cerró'),sweep(900,120,.35),.16); add(at('cerró'),thud(),.6); add(at('metí'),sweep(200,420,.5),.05)
for i in range(3): add(at('salté')-.1+i*.42,sweep(300,700,.16),.07); add(at('salté')+.3+i*.42,thud(),.3)
add(at('acosté')+.1,thud(),.5); arp(over,(392,370,349,330,262),.12,.15)
for i in range(3): add(menu+.25+i*.35,blip(660,.05),.07)
add(go,blip(880,.06),.12); add(go+.09,blip(1320,.15),.12); arp(shop+.2,(523,659,784),.1,.1)
for i in range(4): add(at('abrió')-.02+i*.14,snip(),.35)
arp(at('encontró'),(784,831,880,932,988,1319),.11,.1); add(at('soltó'),sweep(260,780,.6),.06)
for i in range(12): add(at('cosió')-.1+i*.075,blip(600+i*60,.05),.08)
arp(at('cierra'),(523,659,784,1047,784,1047,1319),.12,.1); add(at('respirar'),whoosh(.9),.3); add(at('tráelo'),blip(1047,.2),.1)
for i in range(6): add(at('comparte')+i*.13,blip(988+165*(i%3),.1),.08)
def loop(a,b,ba,me,g,st=.15):
    T=a;k=0
    while T<b-.05:
        if k%2==0: add(T,lp(blip(ba[(k//2)%len(ba)],.24),14),g)
        if me[k%len(me)]: add(T,lp(blip(me[k%len(me)],.12),5),g*.45)
        if k%4==2: add(T,np.diff(rng.standard_normal(1500),append=0)*np.exp(-np.arange(1500)/260),g*.35)
        T+=st;k+=1
loop(.45,ene-.1,[131,196,165,196,110,165,131,165],[523,0,659,784,0,659,587,0,523,0,440,523,0,587,659,0],.08)
loop(ene+.1,at('cerró'),[175,175,220,262],[698,0,880,0,784,0,698,0],.07); loop(at('metí')-.1,over,[110,104,98,104],[440,0,415,0,392,0,415,0],.07)
loop(go+.3,win,[131,131,175,196],[659,0,784,0,880,784,659,0,698,0,784,0,587,0,659,0],.06); loop(at('cierra')+.7,D-.7,[131,196,165,196,175,262,196,247],[784,0,1047,784,880,0,1047,0,698,0,880,698,784,0,988,0],.08)
v=np.zeros(N,np.float32); p=f'{H}/voz_cruda.mp3'; voz=os.path.exists(p)
if voz:
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)[:N]; v[:len(r)]=r
out=np.clip(v+fx*(.8 if voz else 1.3),-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',sys.argv[1]],input=out.astype(np.float32).tobytes()); print('voz' if voz else 'sin voz',D)
