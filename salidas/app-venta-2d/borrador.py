"""Tiempos estimados mientras no haya locución: al llegar voz.mp3 con sus tiempos reales, timings.json se reemplaza y el video se sincroniza solo."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); t=.12; o=[]
for w in open(H+'/guion.txt').read().split():
    d=.07+.043*len(w); o.append({'w':w,'s':round(t,3),'e':round(t+d,3)}); t+=d+.03+(.36 if w[-1] in '.?' else .2 if w[-1]==',' else 0)
json.dump({'duration':round(t+.8,2),'voz':'BORRADOR SIN VOZ (tiempos estimados)','words':o},open(H+'/timings.json','w'),ensure_ascii=False); print(round(t+.8,2))
