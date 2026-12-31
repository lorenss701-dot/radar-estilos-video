"""Tiempos provisionales para maquetar mientras se graba la voz."""
import json,os
A="Compré un vestido por internet. En la foto se veía perfecto. Me llegó, me lo puse… ¡y parecía prestado! Ancho en la cintura y arrastrando por el piso. Devolverlo era un enredo, así que lo llevé a la sastrería María C. Don Ancízar me lo midió puesto y marcó con alfileres. María cosió los lados y subió el ruedo. Me lo volví a poner, y ahora sí: ¡quedó mejor que en la foto! ¿Te pasó lo mismo? No lo dejes guardado. Comparte este video con alguien que compre ropa por internet."
t=.3;W=[]
for w in A.split():
    d=.09+.055*len(w.strip('.,¿?¡!…:')); W.append({'w':w,'s':round(t,3),'e':round(t+d,3)}); t+=d+(.45 if w[-1] in '.?!…' else .2 if w[-1] in ',:' else .03)
json.dump({'duration':round(t+.6,2),'voz':'provisional','words':W},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timings.json'),'w'),ensure_ascii=False); print(t)
