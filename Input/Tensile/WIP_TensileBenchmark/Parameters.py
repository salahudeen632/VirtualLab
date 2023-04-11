from types import SimpleNamespace as Namespace
import math

######### Before anything else it is required to identify the sample being used and the mesh creation type.
######### These are used throughout the Parameters file, Meshing and simulation to ensure accurate naming.

##########################
######## Meshing #########
##########################
Mesh = Namespace()

# Salome python file used to create mesh.
Mesh.File = 'DogBone'

# Geometric Parameters ---- All in SI Units
Mesh.Thickness = 0.003
Mesh.HandleWidth = 0.024
Mesh.HandleLength = 0.024
Mesh.GaugeWidth = 0.012
Mesh.GaugeLength = 0.04
Mesh.TransRad = 0.012
# Optional parameters to add hole to sample
Mesh.HoleCentre = (0,0.0)
Mesh.Rad_a = 0.000#1
Mesh.Rad_b = 0.000#1
SampleLLength = 0.1088 
# Meshing Parameters
# Discretisation along edges (1D)
Mesh.Length1D = 0.001 #Default 0.001 (SI units)
# Discretisation on faces (2D)
Mesh.Length2D = 0.001 #Default 0.001 (SI units)
# Discretisation on volumes (3D)
Mesh.Length3D = 0.001 #Default 0.001 (SI units)
# Number of segments for hole circumference
Mesh.HoleSegmentN = 0


########### Mesh Selection for Simulation. 
Mesh.Sample = 'TiBA02' or 'TiBA01' ### TiBXXX, relates to physical specimen.
Mesh.Create = 'IBSim' or 'CAD' ### CAD or IBSim
Mesh.Params = '-25' or f'{Mesh.Length1D}_{Mesh.Length2D}_{Mesh.Length3D}' #Can include information about mesh parameters here. Ie mesh fineness.
###########

Sample_Name = f'{Mesh.Sample}_{Mesh.Create}'
Sub_Path = '' or f'{Mesh.Sample}/{Mesh.Create}/{Mesh.Params}'
Mesh.Name = '' or f'{Sub_Path}/{Sample_Name}' #Output .MED file name.

##########################
####### Simulation #######
##########################
Sim = Namespace()

# The CodeAster command file can be found in Scripts/$SIMULATION.
Sim.AsterFile = 'Elastoplastic' # 'Elastoplastic' supported & 'Damage' Experimental.
### Input parameters for both Elastoplastic and Damage
Sim.Materials = 'Ti6Al4V_Experiment' #This is where the flowcurve.dat is stored for input stress/strain curve.
Sim.MaterialModel = ['Elastoplastic', 'Large'] # or ['Elastoplastic', 'Large'] or ['ELastic'] 
### Elastoplastic Parameters

### Damage Parameters

Sim.Mesh = '' or Mesh.Name #For IBSim meshes, place in Output/Tensile/TensileBenchmark/Meshes/ as 'TiBXXX_IBSim'
Sim.Time = 1 # As SIM is time independent this can be any value.
Sim.TimeStep = 20 or 100 # Default is 100, Damage model requires more timesteps as total displacement is higher
Sim.Control = ['Displacement'] # ['Displacement', 1.0E-4]Flags: 'Force' or 'Displacement'; Force or Displacement Rate
Sim.StopPoint = 0.005 # This value should be relative to your input data. 0.02 = 2% 
Sim.DisplacementHead = SampleLLength*Sim.StopPoint #This uses a value defined for CAD, as the SIM becomes invalid before this point approximation is ok.
Sim.SolverControl = 'Adaptive' # Flags:'Constant' or 'Adaptive' step increment
Sim.Name = f'Sim_Results/{Sub_Path}/{Sim.AsterFile}/{Sim.TimeStep}_{Sim.SolverControl}_{Sim.StopPoint}' #Folder name
Sim.Results_Name = f'{Mesh.Sample}' #Rmed file name

##########################
##### Data Analysis ######
##########################
DA = Namespace()

### It is important to get the sample name and format correct, this is used to plot vs experimental data.
### If running SIM+DA leave DA.Subject blank to allow default to Sim mesh as results file is named using input mesh.
DA.Sample_Name = '' or f'{Sim.Mesh}' # Collects sample name.
DA.Subject = '' or f'{Sim.Results_Name}' ## Format follows Sim.Results_Name.
DA.Name =  f'DA/{Sub_Path}/{Sim.AsterFile}/{Sim.TimeStep}_{Sim.SolverControl}_{Sim.StopPoint}' #This function generates a folder based off the Sample info and imaging technique to better organise results.
DA.File = ('DA_Call','Single') # Single is default in VLFunctions,if second arg given will run diff functions in file loaded ie. Single2, can't take 2 args?!
DA.Control = 'displacement_control' # might be removed!!! as it is equal to Sim.Control[0]
DA.Vext_1 = [-0.0125,0.0, 0.0] #### SI units (m) default [-0.0125, 0.0, 0.0] can vary x,y , keep Z 0 as sample is flattened so exists completely on Z=0 plane.
DA.Vext_2 = [0.0125,0.0, 0.0] #### SI units (m) default [0.0125, 0.0, 0.0] can vary x,y , keep Z 0 as sample is flattened so exists completely on Z=0 plane.
DA.Sample = '' or Mesh.Sample #### Used to identify sample so can be compared with exp.

DA.Scalar = ['Displacement'] # ['Displacement', 'Displacement', 'Displacement'] # scalars to be tracked
DA.ScalarComparison = True
DA.CaptureTime = 'all' #used in Reaction Force (likely move inside DA_Call)
DA.PVGUI = False # This is needed in VM, as paraview will not run headless with VM. Currently on Vext.py requires to be run GUI on VM.
DA.Input_Curve = True # To include input curve taken from TiBA01 exp data.

#### To create comparison plots. DA results must exist individually. 
Plots = Namespace()
Plots.Input_Curve = True
Plots.FurtherPlots = True 
#### Need to include some plot arguments here so user can decide
#### curves they want on a plot. Recommend 3 plots max total per graph
Plots.PlotExp = ['TiBA02'] or '' # Select Exp_Data plots to be included. Format is ['Sample1','Sample2']
Plots.PlotSim = ['TiBA02/IBSim/-25/Elastoplastic/200_Adaptive_0.015','TiBA02/IBSim/-25/Damage/100_Adaptive_0.015'] or '' # Select Simulation plots to be included 
Plots.Primary = 0 # Number here defines which index of data to use, PlotExp and PlotSim fall into one dict.
# if plotexp len 1, then Plots.Primary = 1 will select the first value from PlotSim as primary.
Plots.Diff_Override = None #Manual override to run the diffs to a set strain % | change None to value if desired.
