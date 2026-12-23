import os,sys; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../tools'))
from unir_voz import unir
T,F,P='te-recordamos','fecha-cumplida','padre-hijo'
unir('app-2d',[(T,0,3.3,.15),(T,3.4,7.36,.25),(F,0,4.98,.25),(P,3.24,5.78,.18),(P,13.88,16.96,.25),(F,13.16,15.4,.25),(T,15.64,17.62,.3),(F,18.28,21.52,.9)])
