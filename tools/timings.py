"""Uso: python3 tools/timings.py salida.json "Palabra s e|Palabra s e|..." [duracion]"""
import json, sys
w=[{"w":a,"s":float(b),"e":float(c)} for a,b,c in (x.rsplit(' ',2) for x in sys.argv[2].split('|'))]
json.dump({"duration":w[-1]["e"],"voz":"Alvaro - Clara y cercana (RJ0iGGenyU51p7TKH6aT), eleven_v4","words":w},open(sys.argv[1],'w'),ensure_ascii=False)
print(len(w))
