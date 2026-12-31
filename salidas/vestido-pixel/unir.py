"""Une clienta.mp3 + alvaro.mp3 (con sus tiempos .json) en voz_cruda.mp3 y timings.json."""
import json,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); SR=44100
def load(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{n}.mp3','-af','loudnorm=I=-16:TP=-1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
PAUSA={'clienta':[(18.82,.3),(20.2,.75),(21.54,.25)]}  # aire extra para que se alcance a ver la costura
def pausas(n,a,w):
    for t0,g in reversed(PAUSA.get(n,[])):
        c=np.arange(t0-.07,t0+.07,.004); k=int(.01*SR); t=c[np.argmin([np.sum(a[int(x*SR)-k:int(x*SR)+k]**2) for x in c])]; i=int(t*SR); f=int(.01*SR)
        x,y=a[:i].copy(),a[i:].copy(); x[-f:]*=np.linspace(1,0,f); y[:f]*=np.linspace(0,1,f); print('corte',t0,round(float(np.sqrt(np.mean(a[i-k:i+k]**2))),4)); a=np.concatenate([x,np.zeros(int(g*SR),np.float32),y])
        w=[[q,s+g,e+g] if (s+e)/2>t else [q,s,min(e,t)] for q,s,e in w]
    return a,w
T=.25; out=[np.zeros(int(T*SR),np.float32)]; W=[]
for n,gap in (('clienta',.45),('alvaro',.9)):
    a,ws=pausas(n,load(n),json.load(open(f'{H}/{n}.json'))); W+=[{'w':w,'s':round(T+s,3),'e':round(T+e,3)} for w,s,e in ws]; out+=[a,np.zeros(int(gap*SR),np.float32)]; T+=len(a)/SR+gap
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'{H}/voz_cruda.mp3'],input=np.concatenate(out).tobytes())
json.dump({'duration':round(T,2),'voz':'Clienta: Lina (yfUfwZTRubVrsUZWqzwp). Cierre: Alvaro (RJ0iGGenyU51p7TKH6aT). eleven_v4','words':W},open(f'{H}/timings.json','w'),ensure_ascii=False); print(T)
