from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()




dpa=[0]
Sim.Name = ['ParametricSim'+ str(x) for x in range(1)]

SZZ3=[]
for x in range(1):
    SZZ3.append('py1')



Sim.AsterFile = SZZ3
Sim.dpa=dpa


