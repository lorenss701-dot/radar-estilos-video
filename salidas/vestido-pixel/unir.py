"""Une clienta.mp3 + alvaro.mp3 (con sus tiempos .json) en voz_cruda.mp3 y timings.json."""
import json,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); SR=44100
def load(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{n}.mp3','-af','loudnorm=I=-16:TP=-1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
T=.25; out=[np.zeros(int(T*SR),np.float32)]; W=[]
for n,gap in (('clienta',.45),('alvaro',.9)):
    a=load(n); W+=[{'w':w,'s':round(T+s,3),'e':round(T+e,3)} for w,s,e in json.load(open(f'{H}/{n}.json'))]; out+=[a,np.zeros(int(gap*SR),np.float32)]; T+=len(a)/SR+gap
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'{H}/voz_cruda.mp3'],input=np.concatenate(out).tobytes())
json.dump({'duration':round(T,2),'voz':'Clienta: Lina (yfUfwZTRubVrsUZWqzwp). Cierre: Alvaro (RJ0iGGenyU51p7TKH6aT). eleven_v4','words':W},open(f'{H}/timings.json','w'),ensure_ascii=False); print(T)
