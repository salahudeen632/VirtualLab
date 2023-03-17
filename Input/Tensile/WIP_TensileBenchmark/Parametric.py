from types import SimpleNamespace as Namespace
from Parameters import Mesh, Sim, DA
Sample = Mesh.Sample
Create_Method = Mesh.Create
Sample_Name = f'{Sample}_{Create_Method}'
##########################
######## Meshing #########
##########################
Mesh = Namespace() # Resets the namespace so call in fixed values from Parameters before here.

# Discretisation along edges (1D)
Mesh.Length1D = [0.0006, 0.0008, 0.001] #Default 0.001 (SI units) could be np.array for x intervals between 2 values.
# Discretisation on faces (2D)
Mesh.Length2D = [0.0006, 0.0008, 0.001] #Default 0.001 (SI units)
# Discretisation on volumes (3D)
Mesh.Length3D = [0.0006, 0.0008, 0.001]#Default 0.001 (SI units)

Mesh.Params = []
Sub_Path = []
Mesh.Name = []

for i in range(len(Mesh.Length1D)):
    temp = f'{Mesh.Length1D[i]}_{Mesh.Length2D[i]}_{Mesh.Length3D[i]}'
    Mesh.Params.append(temp)
    temp2 = f'{Sample}/{Create_Method}/{Mesh.Params[i]}'
    Sub_Path.append(temp2)
    temp3 = f'{Sub_Path[i]}/{Sample_Name}'
    Mesh.Name.append(temp3)


#print(Mesh.Params)
# print(Sub_Path)
# print(Mesh.Name)

##########################
####### Simulation #######
##########################
###### S_ prefix denotes usage in Sim stage.
AsterFile = Sim.AsterFile
SolverControl = Sim.SolverControl
StopPoint = Sim.StopPoint
Sim_Mesh = Sim.Mesh
##### If you'd like to run batch simulations on pre-existing mesh
##### Ensure all S_ prefixed variables are updated correctly.
##### This allows the script to find meshes providing they have been stored correctly.
S_Sample = '' or Sample
S_Create_Method = '' or Create_Method
##### Can vary mesh params and Timestepping currently. Meshes must exist or be made by above.
TimeStep = [5,10,15] or [50] # 100 is default more may required depending on load.
S_Mesh_Params = ['0.001_0.001_0.001','0.0008_0.0008_0.0008'] or Mesh.Params  # Mesh params can be reset here if meshes already exist.
# Format above is ['Length1D_Length2D_Length3D'] for CAD, ['+/- 50'] IBSim (currently). 
# To call from meshing ensure [] or ''  not [''].
S_Sample_Name = f'{S_Sample}_{S_Create_Method}'

####### RESET Sim. Namespace ensure everything to be called from parameters.py is assigned before here
Sim = Namespace() # Resets all Sim variables from parameters after this.
#### Functions to create correct naming and allows combination of Timesteps and mesh parameters
S_Sub_Path = []
for i in range(len(TimeStep)):
    for x in range(len(S_Mesh_Params)):
        temp6 = f'{S_Sample}/{S_Create_Method}/{S_Mesh_Params[x]}'
        S_Sub_Path.append(temp6)
print("Subpath1",S_Sub_Path)
print('subpath1',len(S_Sub_Path))

Sim.TimeStep = []
for i in range(len(S_Mesh_Params)):
    for x in range(len(TimeStep)):
        Sim.TimeStep.append(TimeStep[x])
Sim.TimeStep.sort()
print('timesteps',Sim.TimeStep)
print('timesteps',len(Sim.TimeStep))

Mesh_Name = []
for i in range(len(S_Sub_Path)):
    temp7 = f'{S_Sub_Path[i]}/{S_Sample_Name}'
    Mesh_Name.append(temp7)
print('Mesh name',Mesh_Name)
print('mesh name',len(Mesh_Name))

Sim.Mesh = []

for x in range(len(Mesh_Name)):
    Sim.Mesh.append(Mesh_Name[x])
print('sim mesh',Sim.Mesh)
print('sim mesh',len(Sim.Mesh))

Sim.Name = []
for i in range(len(Sim.TimeStep)):
    temp8 = f'Sim_Results/{S_Sub_Path[i]}/{AsterFile}/{Sim.TimeStep[i]}_{SolverControl}_{StopPoint}'
    Sim.Name.append(temp8)
print('sim name',Sim.Name)
print('sim name',len(Sim.Name))
#############
## Post-Sim #
#############
DA = Namespace()
DA.Name = []
