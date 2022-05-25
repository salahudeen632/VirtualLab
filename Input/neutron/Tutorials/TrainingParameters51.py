from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########


Sim = Namespace()
Sim.Name = 'Single1'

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
Sim.AsterFile = 'py3'# The CodeAster command file can be found in Scripts/$SIMULATION/Aster
Sim.Mesh =  'Mesh_1' # The mesh used in the simulation

Sim.Displacement = 0.01
# Material type(s) for analysis, the properties of which can be found in the 'Materials' directory
Sim.Materials = 'Copper'
Sim.bc1=1
Sim.epma=3
Sim.te=3
Sim.epgpoint=3
Sim.eppoint=4
Sim.bc2=1
Sim.bc3=1
Sim.bc11=1
Sim.epma22=5
Sim.bc21=1
Sim.bc31=1
#############
# PostAster #
#############
