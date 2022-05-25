from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########


Sim = Namespace()
Sim.Name = 'homog1'

#############
# PreAster ##
#############

#############
### Aster ###
#############
'''
A tensile test can be conducted either by constant force or constant displacement.
The key(s) in the 'Load' dictionary will dictate the type of loading used.
Force is measured in N, Displacement in M.
'''
Sim.AsterFile = 'py21'# The CodeAster command file can be found in Scripts/$SIMULATION/Aster
Sim.Mesh =  'Mesh_1r' # The mesh used in the simulation
Sim.Force = 0.01
Sim.Displacement = 0.01
# Material type(s) for analysis, the properties of which can be found in the 'Materials' directory
Sim.Materials = 'Copper'
Sim.epma=1
Sim.epgpoint=1
Sim.eppoint=1

Sim.l=1

Sim.m=1
Sim.n=1

Sim.m1=1
Sim.n1=1

Sim.n2=1




