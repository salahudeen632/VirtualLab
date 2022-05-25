from types import SimpleNamespace as Namespace

##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()
Sim.Name = 'Single3'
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
Sim.AsterFile = 'py4' # The CodeAster command file can be found in Scripts/$SIMULATION/Aster
Sim.Mesh = 'Mesh_2' # The mesh used in the simulation


#############
# PostAster #
#############
