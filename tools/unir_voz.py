"""Une fragmentos de locuciones ya existentes: unir(carpeta, [(origen, inicio, fin, pausa)]) -> voz.mp3 + timings.json"""
import json, os, subprocess, numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','salidas'); SR=44100
def unir(dest, clips):
    au,wd={},{}
    for f in {c[0] for c in clips}:
        raw=subprocess.run(['ffmpeg','-v','error','-i',f'{R}/{f}/voz.mp3','-af','loudnorm=I=-16:TP=-1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
        au[f]=np.frombuffer(raw,np.float32); wd[f]=json.load(open(f'{R}/{f}/timings.json'))['words']
    def low(a,t,r=.03):
        n=int(.008*SR); c=np.arange(max(0,t-r),t+r,.004); return c[np.argmin([np.sum(a[max(0,int(x*SR)-n):int(x*SR)+n]**2) for x in c])]
    out=[np.zeros(int(.12*SR),np.float32)]; T=.12; words=[]
    for k,s,e,g in clips:
        a=au[k]; s2,e2=low(a,s),low(a,min(e,len(a)/SR-.05)); x=a[int(s2*SR):int(e2*SR)].copy(); f=int(.012*SR)
        x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
        words+=[{'w':w['w'],'s':round(T+max(0,w['s']-s2),3),'e':round(T+min(e2,w['e'])-s2,3)} for w in wd[k] if s2<(w['s']+w['e'])/2<e2]
        out+=[x,np.zeros(int(g*SR),np.float32)]; T+=(len(x)+int(g*SR))/SR
    v=np.clip(np.concatenate(out),-.97,.97)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{R}/{dest}/voz.mp3'],input=v.tobytes(),check=True)
    json.dump({'duration':round(T,2),'voz':'Alvaro - Clara y cercana, unión de '+', '.join(sorted(au)),'words':words},open(f'{R}/{dest}/timings.json','w'),ensure_ascii=False)
    print(round(T,2),' '.join(f"{w['w']}[{w['s']}]" for w in words))
