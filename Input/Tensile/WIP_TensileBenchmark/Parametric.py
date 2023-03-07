from types import SimpleNamespace as Namespace
from Parameters import Mesh, Sim, DA
Sample = Mesh.Sample
Create_Method = Mesh.Create_Method
Name_Prefix = Mesh.Prename
##########################
######## Meshing #########
##########################
Mesh = Namespace() # Resets the namespace so call in fixed values from Parameters before here.

# Mesh.Rad_a = [0.0, 0.0005, 0.00075, 0.001, 0.0005,  0.0005, 0.00075, 0.00075, 0.001, 0.001]
# Mesh.Rad_b = [0.0, 0.0005, 0.00075, 0.001, 0.00075, 0.001, 0.0005, 0.001, 0.0005, 0.00075]
# Discretisation along edges (1D)
Mesh.Length1D = [0.0006, 0.0008, 0.001] #Default 0.001 (SI units) could be np.array for x intervals between 2 values.
# Discretisation on faces (2D)
Mesh.Length2D = [0.0006, 0.0008, 0.001] #Default 0.001 (SI units)
# Discretisation on volumes (3D)
Mesh.Length3D = [0.0006, 0.0008, 0.001]#Default 0.001 (SI units)

Mesh.Name = list()

for i in range(len(Mesh.Length1D)):
    temp = f'{Sample}/{Create_Method}/{Name_Prefix}_{Mesh.Length1D[i]}_{Mesh.Length2D[i]}_{Mesh.Length3D[i]}'
    Mesh.Name.append(temp)



##########################
####### Simulation #######
##########################
Sim = Namespace()
Sim.Name = ['ParametricSim1', 'ParametricSim2', 'ParametricSim3', 'ParametricSim4', 'ParametricSim5', 'ParametricSim6', 'ParametricSim7', 'ParametricSim8', 'ParametricSim9', 'ParametricSim10']
#############
## Pre-Sim ##
#############

#############
### Aster ###
#############
Sim.Mesh = ['Case1','Case2','Case3','Case4','Case5','Case6','Case7','Case8','Case9', 'Case10']

#############
## Post-Sim #
#############
