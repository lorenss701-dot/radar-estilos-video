"""Intercala cliente.mp3 y alvaro.mp3 (con sus tiempos .json): historia, dato y equipo, cliente otra vez, cierre.
Sin cliente.mp3 usa tiempos provisionales y deja esos tramos en silencio."""
import json,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); SR=44100
PROV=[["¡Mucho",0,.3],["gusto!",.35,.9],["Perdón…",1.1,1.7],["la",1.8,1.9],["mano",1.95,2.3],["está",2.35,2.6],["adentro.",2.65,3.2],["¡Esta",3.4,3.65],["manga",3.7,4],["ya",4.05,4.15],["se",4.2,4.3],["tomó",4.35,4.65],["hasta",4.7,4.95],["la",5,5.05],["sopa!",5.1,5.6],["¡Mucho",6.3,6.6],["gusto!",6.65,7.2],["¡Ahora",7.4,7.7],["sí,",7.75,7.95],["con",8,8.15],["mano!",8.2,8.7]]
def load(n):
    if not os.path.exists(f'{H}/{n}.mp3'): return np.zeros(int(9*SR),np.float32),PROV
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{n}.mp3','-af','loudnorm=I=-16:TP=-1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32),json.load(open(f'{H}/{n}.json'))
def partir(n,i):
    a,w=load(n); x,y=w[i-1][2],w[i][1]; x,y=min(x,y)-.06,max(x,y)+.03; k=int(.012*SR); c=np.arange(x,y,.004); e=[float(np.sqrt(np.mean(a[int(q*SR)-k:int(q*SR)+k]**2))) for q in c]; t=c[int(np.argmin(e))]; print(n,'corte',round(float(t),3),'nivel',round(min(e),4)); j=int(t*SR); f=int(.01*SR)
    p,q=a[:j].copy(),a[j:].copy(); p[-f:]*=np.linspace(1,0,f); q[:f]*=np.linspace(0,1,f)
    return (p,w[:i]),(q,[[s,u-t,v-t] for s,u,v in w[i:]])
c1,c2=partir('cliente',15); a1,a2=partir('alvaro',next(i for i,q in enumerate(json.load(open(f'{H}/alvaro.json'))) if q[0]=='Guarda'))
T=.15; out=[np.zeros(int(T*SR),np.float32)]; W=[]
for (a,ws),gap in ((c1,.25),(a1,.25),(c2,.3),(a2,.7)):
    u=ws[-1][2]; a=a[:int((u+.25)*SR)] if len(a)/SR>u+.25 else a
    s0=max(0,ws[0][1]-.08); a=a[int(s0*SR):]; W+=[{'w':w,'s':round(T+s-s0,3),'e':round(T+e-s0,3)} for w,s,e in ws]; out+=[a,np.zeros(int(gap*SR),np.float32)]; T+=len(a)/SR+gap
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'{H}/voz_cruda.mp3'],input=np.concatenate(out).tobytes())
json.dump({'duration':round(T,2),'voz':'Cliente: Andrés Vargas (2u74tRTxgueHr7BSFG8j). Dato y cierre: Alvaro (RJ0iGGenyU51p7TKH6aT). eleven_v4','words':W},open(f'{H}/timings.json','w'),ensure_ascii=False); print('dura',round(T,2))
