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
zp,no,tr,boss,laugh,menu,go,shop,don,mar,win,end=at('se')-.15,at('no')-.05,at('le')-.15,at('y',1)-.15,at('feliz'),at('ya')-.15,at('llevé')-.1,at('sastrería')-.05,at('don')-.2,at('maría',1)-.2,at('ahora')-.3,at('tu')-.3
rain=lp(rng.standard_normal(N),6); env=np.zeros(N,np.float32); k=np.arange(N)/SR
for q,r in ((0,zp),(tr,menu),(win,end)): env=np.maximum(env,np.clip(np.minimum((k-q)/.2+(q==0),(r-k)/.3),0,1))
fx+=(rain*env*.05).astype(np.float32)
def motor(d): t=tt(d); return lp(np.sign(np.sin(2*np.pi*(62+5*np.sin(9*t))*t)),30)*np.minimum(1,np.minimum(t/.1,(d-t)/.2))
add(0,motor(zp),.09); add(shop-.1,motor(1.),.1); add(win,motor(end-win),.08)
arp(.05,(523,659,784,1047),.1,.09)
for T in (zp,tr,shop,don,win,end): add(T-.2,sweep(300,900,.2),.05)
for i in range(16): add(zp+.15+i*(no-zp-.45)/16,blip(300+i*22,.03),.06)
add(no-.2,sweep(800,120,.35),.14); add(no,thud(),.5)
for w in ('ganchos','cinta','hasta'): add(at(w)-.1,blip(880,.06),.1); add(at(w)-.02,blip(1175,.12),.1)
for q in (at('cinta')-.4,at('hasta')-.4,boss-.3): add(q,sweep(500,130,.28),.11)
for i in range(3): add(laugh+i*.2,sweep(260-i*30,150,.16),.1)
for q in (laugh-.1,laugh+.22): z=tt(.7); add(q,lp(rng.standard_normal(len(z)),30)*np.exp(-z*5),1.1)
for i in range(3): add(menu+.25+i*.35,blip(660,.05),.07)
add(go,blip(880,.06),.12); add(go+.09,blip(1320,.15),.12); arp(shop+.2,(523,659,784),.1,.1)
for i in range(7): add(at('quitó')+i*.27,snip(),.32)
sw=at('cosió')-.05; up=at('nueva')+.1
for i in range(9): add(sw+i*(up-sw)/9,blip(600+i*50,.05),.08)
add(up,sweep(300,1400,.45),.07); arp(up+.45,(784,988,1175,1568),.11,.09)
arp(at('voy')-.1,(523,659,784,1047,784,1047,1319),.11,.1)
for i in range(6): add(at('comparte')+i*.13,blip(988+165*(i%3),.1),.08)
def loop(a,b,ba,me,g,st=.15):
    T=a;k=0
    while T<b-.05:
        if k%2==0: add(T,lp(blip(ba[(k//2)%len(ba)],.24),14),g)
        if me[k%len(me)]: add(T,lp(blip(me[k%len(me)],.12),5),g*.45)
        if k%4==2: add(T,np.diff(rng.standard_normal(1500),append=0)*np.exp(-np.arange(1500)/260),g*.35)
        T+=st;k+=1
loop(.45,zp-.1,[110,110,131,147,110,110,98,104],[440,0,523,440,0,392,440,0],.08); loop(zp+.1,no-.3,[131,196,165,196],[523,0,659,0],.05)
loop(tr+.1,boss-.1,[110,131,147,131],[440,523,587,0,523,440,0,392],.07); loop(boss+.05,menu-.1,[82,87,82,78],[330,0,349,0,330,0,311,0],.07)
loop(go+.3,win,[131,131,175,196],[659,0,784,0,880,784,659,0,698,0,784,0,587,0,659,0],.06); loop(win+.1,D-.7,[131,196,165,196,175,262,196,247],[784,0,1047,784,880,0,1047,0,698,0,880,698,784,0,988,0],.075)
v=np.zeros(N,np.float32); p=f'{H}/voz_cruda.mp3'; voz=os.path.exists(p)
if voz:
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)[:N]; v[:len(r)]=r
out=np.clip(v+fx*(.8 if voz else 1.3),-.97,.97)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',sys.argv[1]],input=out.astype(np.float32).tobytes()); print('voz' if voz else 'sin voz',D)
