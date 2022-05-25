from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()


loop=[0,15]
loop1=[15,30]
loopcu=[0,10]
loopcu1=[10,20]
dpa=[0,1]
Sim.Name = ['ParametricSim'+ str(x) for x in range(2)]

SZZ3=[]
for x in range(2):
    SZZ3.append('py3_final_yieldstress')



Sim.AsterFile = SZZ3
Sim.dpa=dpa
Sim.loop=loop
Sim.loop1=loop1
Sim.loopcu=loopcu
Sim.loopcu1=loopcu1
