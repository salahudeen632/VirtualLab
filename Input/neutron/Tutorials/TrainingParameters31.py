from types import SimpleNamespace as Namespace

##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()
Sim.Name = 'Single5'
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
Sim.AsterFile = 'py1' # The CodeAster command file can be found in Scripts/$SIMULATION/Aster
Sim.Mesh = 'Mesh_21' # The mesh used in the simulation
Sim.Force = 1000000
Sim.Displacement = 0.01
# Material type(s) for analysis, the properties of which can be found in the 'Materials' directory
Sim.Materials = 'Copper'

#############
# PostAster #
#############
