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
Mesh.Length1D = [0.001, 0.001, 0.001] #Default 0.001 (SI units) could be np.array for x intervals between 2 values.
# Discretisation on faces (2D)
Mesh.Length2D = [0.001, 0.001, 0.001] #Default 0.001 (SI units)
# Discretisation on volumes (3D)
Mesh.Length3D = [0.001, 0.001, 0.001]#Default 0.001 (SI units)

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
S1_T = [115.0E+06, 120.0E+06, 125.0E+06]
S_Mesh_Params = ['0.001_0.001_0.001'] # Mesh params can be reset here if meshes already exist.
# Format above is ['Length1D_Length2D_Length3D'] for CAD, ['+/- 50'] IBSim (currently). 
# To call from meshing ensure [] or ''  not [''].
S_Sample_Name = f'{S_Sample}_{S_Create_Method}'

####### RESET Sim. Namespace ensure everything to be called from parameters.py is assigned before here
Sim = Namespace() # Resets all Sim variables from parameters after this.
#### Functions to create correct naming and allows combination of Timesteps and mesh parameters
S_Sub_Path = []
for i in range(len(S1_T)):
    for x in range(len(S_Mesh_Params)):
        temp6 = f'{S_Sample}/{S_Create_Method}/{S_Mesh_Params[x]}_ref5'
        S_Sub_Path.append(temp6)
print("Subpath1",S_Sub_Path)
print('subpath1',len(S_Sub_Path))

Sim.S1_T = []
for i in range(len(S_Mesh_Params)):
    for x in range(len(S1_T)):
        Sim.S1_T.append(S1_T[x])
Sim.S1_T.sort()
print('timesteps',Sim.S1_T)
print('timesteps',len(Sim.S1_T))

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
for i in range(len(Sim.S1_T)):
    temp8 = f'Sim_Results/{S_Sub_Path[i]}/{AsterFile}/{Sim.S1_T[i]}_{SolverControl}_{StopPoint}'
    Sim.Name.append(temp8)
print('sim name',Sim.Name)
print('sim name',len(Sim.Name))
#############
## Post-Sim #
#############
DA = Namespace()

#DA.Sample_Name = '' or f'{Sim.Mesh}' # Collects sample name.
#print(len(DA.Sample_Name))
#DA.Subject = '' or [f'{Sample}', f'{Sample}', f'{Sample}', f'{Sample}', f'{Sample}'] ## Format follows Sim.Results_Name.
#print(len(DA.Subject))

DA.Name = []
for i in range(len(Sim.S1_T)):
    temp9 = f'DA/{S_Sub_Path[i]}/{AsterFile}/{Sim.S1_T[i]}_{SolverControl}_{StopPoint}'
    DA.Name.append(temp9)
print('DA name',DA.Name)
print('DA name',len(DA.Name))

#DA.File = ('DA_Call','Single') # Single is default in VLFunctions,if second arg given will run diff functions in file loaded ie. Single2, can't take 2 args?!
#DA.Control = 'displacement_control' # might be removed!!! as it is equal to Sim.Control[0]
#DA.Vext_1 = [-0.0125,0.0, 0.0] #### SI units (m) default [-0.0125, 0.0, 0.0] can vary x,y , keep Z 0 as sample is flattened so exists completely on Z=0 plane.
#DA.Vext_2 = [0.0125,0.0, 0.0] #### SI units (m) default [0.0125, 0.0, 0.0] can vary x,y , keep Z 0 as sample is flattened so exists completely on Z=0 plane.
#DA.Sample = '' or Sample #### Used to identify sample so can be compared with exp.

#DA.Scalar = ['Displacement'] # ['Displacement', 'Displacement', 'Displacement'] # scalars to be tracked
#DA.ScalarComparison = True
#DA.CaptureTime = 'all' #used in Reaction Force (likely move inside DA_Call)
#DA.PVGUI = False # This is needed in VM, as paraview will not run headless with VM. Currently on Vext.py requires to be run GUI on VM.

#### Further plot to include more curves.
#DA.FurtherPlots = False
#### Need to include some plot arguments here so user can decide
#### curves they want on a plot. Recommend 3 plots max total per graph
#DA.PlotSim = ['DA/TiBA01/CAD/0.001_0.001_0.001/Elastoplastic/10_Adaptive_0.005','DA/TiBA01/CAD/0.001_0.001_0.001/Elastoplastic/10_Adaptive_0.005'] or DA.Name # Select Simulation plots to be included 
#DA.PlotExp = ['TiBA02','TiBA03'] or Sample # Select Exp_Data plots to be included. Format is ['Sample1','Sample2']
#DA.Input_Curve = True # To include input curve taken from TiBA01 exp data.