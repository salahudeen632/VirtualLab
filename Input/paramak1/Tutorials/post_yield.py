from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()

loop=0
loop1=15
loopcu=0
loopcu1=10
dpa=0
Sim.Name = 'microstructure'
Sim.AsterFile ='yieldstrength'
Sim.Mesh ='mono'
Sim.dpa=dpa
Sim.loop=loop
Sim.loop1=loop1
Sim.loopcu=loopcu
Sim.loopcu1=loopcu1
