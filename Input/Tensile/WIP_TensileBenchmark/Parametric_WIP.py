from types import SimpleNamespace as Namespace
from Parameters import Mesh, Sim, DA
import numpy as np
Sample = Mesh.Sample
Create_Method = Mesh.Create
Sample_Name = f'{Sample}_{Create_Method}'

##########################
######## Meshing #########
##########################
Mesh = Namespace() # Resets the namespace so call in fixed values from Parameters before here.
num_meshes = 3
Mesh.Hole_X = tuple(round(value, 4) for value in np.linspace(-0.008,0.008,num_meshes))
Mesh.Hole_Y = tuple(round(value, 4) for value in np.linspace(0,0,num_meshes))

Mesh.HoleCentre = list(zip(Mesh.Hole_X,Mesh.Hole_Y))

Mesh.Rad_a = tuple(round(value, 4) for value in np.linspace(0.001,0.001,num_meshes))#1
Mesh.Rad_b = tuple(round(value, 4) for value in np.linspace(0.0005,0.0005,num_meshes))#1

Mesh.Length1D = tuple(round(value, 4) for value in np.linspace(0.001, 0.001, num_meshes))
Mesh.Length2D = tuple(round(value, 4) for value in np.linspace(0.001, 0.001, num_meshes))
Mesh.Length3D = tuple(round(value, 4) for value in np.linspace(0.001, 0.001, num_meshes))

Mesh.HoleSegmentN = tuple(value for value in np.linspace(30,30,num_meshes).astype(int))

Mesh.Params = []
Sub_Path = []
Mesh.Name = []

for i in range(num_meshes):
    temp0 = f'{Mesh.Rad_a[i]}_{Mesh.Rad_b[i]}_{Mesh.Hole_X[i]}_{Mesh.Hole_Y[i]}_{Mesh.HoleSegmentN[i]}'
    temp1 = f'1D_{Mesh.Length1D[i]}_2D_{Mesh.Length2D[i]}_3D_{Mesh.Length3D[i]}'
    paramtemp = f'{temp1}/{temp0}'
    Mesh.Params.append(paramtemp)
    temp2 = f'{Sample}/{Create_Method}/{Mesh.Params[i]}'
    Sub_Path.append(temp2)
    temp3 = f'{Sub_Path[i]}/{Sample_Name}'
    Mesh.Name.append(temp3)


##########################
####### Simulation #######
##########################
AsterFile = Sim.AsterFile
MaterialModel = Sim.MaterialModel
TimeStep = Sim.TimeStep
SolverControl = Sim.SolverControl
StopPoint = Sim.StopPoint

Sim = Namespace()
sim_mesh_holder = []
sim_name_holder = []
for i in range(num_meshes):
    temp0 = Mesh.Name[i]
    sim_mesh_holder.append(temp0)
    temp1 = f'Sim_Results/{Sub_Path[i]}/{AsterFile}_{MaterialModel[1]}/{TimeStep}_{SolverControl}_{StopPoint}'
    sim_name_holder.append(temp1)

Sim.Mesh = sim_mesh_holder
Sim.Name = sim_name_holder

sim_results_holder = []
for i in range(num_meshes):
    temp = Sample
    sim_results_holder.append(temp)

Sim.Results_Name = sim_results_holder

#############
## Post-Sim #
#############

DA = Namespace()
DA.Sim_Name = Sim.Name
DA.Sample_Name = Sim.Mesh
DA.Subject = Sim.Results_Name
DA.Mesh_SubPath = Sub_Path
DA_name_holder = []
for i in range(num_meshes):
    temp = f'DA/{Sub_Path[i]}/{AsterFile}_{MaterialModel[1]}/{TimeStep}_{SolverControl}_{StopPoint}'
    DA_name_holder.append(temp)

DA.Name = DA_name_holder