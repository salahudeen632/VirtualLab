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
SampleLLength = 0.109
# Feature location
Mesh.Hole_X = 0.0
Mesh.Hole_Y = 0.0
Mesh.Hole_Z = 0.0015
Mesh.HoleCentre = (Mesh.Hole_X,Mesh.Hole_Y)
Mesh.HoleCentre_Sph = (Mesh.Hole_X,Mesh.Hole_Y,Mesh.Hole_Z)
Mesh.FeatureType = 'Sphere' # Hole or Sphere
#Cylindrical hole geometry
Mesh.Rad_a = 0.0#1
Mesh.Rad_b = 0.0#1

# Internal spherical feature radius.
Mesh.Sph_Rad = 0.0005 or ''


# Meshing Parameters
# Discretisation along edges (1D)
Mesh.Length1D = 0.001 #Default 0.001 (SI units)
# Discretisation on faces (2D)
Mesh.Length2D = 0.001 #Default 0.001 (SI units)
# Discretisation on volumes (3D)
Mesh.Length3D = 0.001 #Default 0.001 (SI units)
# Number of segments for hole circumference
Mesh.HoleSegmentN = 10
Mesh.SphereSegmentN = 2


#### Local mesh refinement size in the middle of the testpiece
Mesh.mid_ref = 0 or 0 #4
Mesh.growth_rate = 0 or 0
if Mesh.mid_ref == 0:
    cad_params = f'1D_{Mesh.Length1D}_2D_{Mesh.Length2D}_3D_{Mesh.Length3D}'
else:
    cad_params = f'Ref_{Mesh.mid_ref}_GR_{Mesh.growth_rate}_1D_{Mesh.Length1D}_2D_{Mesh.Length2D}_3D_{Mesh.Length3D}'

defect_params = f'{Mesh.Rad_a}_{Mesh.Rad_b}_{Mesh.Hole_X}_{Mesh.Hole_Y}_{Mesh.HoleSegmentN}'

########### Mesh Selection for Simulation. Leave blank if running Mesh + Sim
Mesh.Sample = '' or defect_params ### TiBXXX, relates to physical specimen.
Mesh.Create = '' or 'CAD' ### CAD or IBSim
Mesh.Params = '' or f'{cad_params}/{defect_params}'#Can include information about mesh parameters here. Ie mesh fineness.
###########

Sample_Name = f'{Mesh.Sample}_{Mesh.Create}'
Mesh.Sub_Path = '' or f'{Mesh.Sample}/{Mesh.Create}/{Mesh.Params}'
Mesh.Name = '' or f'{Mesh.Sub_Path}/{Sample_Name}' #Output .MED file name.

##########################
####### Simulation #######
##########################
Sim = Namespace()
# The CodeAster command file can be found in Scripts/$SIMULATION.
Sim.AsterFile = 'Elastoplastic' # 'Elastoplastic' supported & 'Damage' Experimental.
### Input parameters for both Elastoplastic and Damage
Sim.AsterSettings = {'ncpus':4}
Sim.Materials = 'Ti6Al4V_Experiment' #This is folder where material values are stored.
Sim.MaterialModel = ['Elastoplastic', 'SIMO_MIEHE'] # or ['Elastoplastic', 'Large'] or ['Elastic'] 

### Damage Parameters
Sim.D_T = 2.1 # D can be considered as material-independent and for most materials D = 2
Sim.S1_T = 121.0E+06 #200.0E+06
Sim.F0_T = 0.001 # initial void volume fraction
Sim.poro_crit = 0.15 # critical porosity beyond which the growth of the voids is accelerated
Sim.poro_limi = 1.0 # porosity limit beyond which the material is considered broken
Damage_Params = f'DT_{Sim.D_T}_S1T_{Sim.S1_T}_F0T_{Sim.F0_T}_PoreCrit_{Sim.poro_crit}_PoreLim_{Sim.poro_limi}'

#### General Simulation Parameters
Sim.Mesh = '' or Mesh.Name #For IBSim meshes, place in Output/Tensile/TensileBenchmark/Meshes/ as 'TiBXXX_IBSim'
Sim.Time = 100 or None# As SIM is time independent this can be any value.
Sim.TimeStep = 200 or None # Default is 100, Damage model requires more timesteps as total displacement is higher
Sim.Control = ['Displacement'] # ['Displacement', 1.0E-4]Flags: 'Force' or 'Displacement'; Force or Displacement Rate
Sim.StopPoint = 0.01 # This value should be relative to your input data. 0.02 = 2% 
Sim.DisplacementHead = SampleLLength*Sim.StopPoint #This uses a value defined for CAD, as the SIM becomes invalid before this point approximation is ok.
Sim.SolverControl = 'Adaptive' # Flags:'Constant' or 'Adaptive' step increment
if Sim.AsterFile == 'Damage':
    Sim.Name = f'Sim_Results/{Mesh.Sub_Path}/{Sim.AsterFile}/{Damage_Params}/{Sim.TimeStep}_{Sim.SolverControl}_{Sim.StopPoint}' #Folder name
else:
    Sim.Name = f'Sim_Results/{Mesh.Sub_Path}/{Sim.AsterFile}_{Sim.MaterialModel[1]}/{Sim.TimeStep}_{Sim.SolverControl}_{Sim.StopPoint}'
Sim.Results_Name = f'{Mesh.Sample}' #Rmed file name

##########################
##### Data Analysis ######
##########################
DA = Namespace()

### It is important to get the sample name and format correct, this is used to plot vs experimental data.
### If running SIM+DA leave DA.Subject blank to allow default to Sim mesh as results file is named using input mesh.
DA.Sample_Name = '' or f'{Sim.Mesh}' # Collects sample name.
DA.Subject = '' or f'{Sim.Results_Name}' ## Format follows Sim.Results_Name.
DA.Sim_Name = Sim.Name
DA.Mesh_SubPath = Mesh.Sub_Path
#This function generates a folder based off the Sample info and imaging technique to better organise results.
if Sim.AsterFile == 'Damage':
    DA.Name =  f'DA/{Mesh.Sub_Path}/{Sim.AsterFile}/{Damage_Params}/{Sim.TimeStep}_{Sim.SolverControl}_{Sim.StopPoint}'
else:
    DA.Name =  f'DA/{Mesh.Sub_Path}/{Sim.AsterFile}_{Sim.MaterialModel[1]}/{Sim.TimeStep}_{Sim.SolverControl}_{Sim.StopPoint}' 
DA.File = ('DA_Call','Single') # Single is default in VLFunctions,if second arg given will run diff functions in file loaded ie. Single2, can't take 2 args?!
DA.Control = 'displacement_control' # might be removed!!! as it is equal to Sim.Control[0]
DA.Vext_1 = [-0.0125,0.0, 0.0] #### SI units (m) default [-0.0125, 0.0, 0.0] can vary x,y , keep Z 0 as sample is flattened so exists completely on Z=0 plane.
DA.Vext_2 = [0.0125,0.0, 0.0] #### SI units (m) default [0.0125, 0.0, 0.0] can vary x,y , keep Z 0 as sample is flattened so exists completely on Z=0 plane.
DA.Sample = '' or Mesh.Sample #### Used to identify sample so can be compared with exp.
DA.Scalar = ['Displacement'] # ['Displacement', 'Displacement', 'Displacement'] # scalars to be tracked
DA.ScalarComparison = True
DA.Vext_plane = 'Centre_C' # 'Rough' , 'Polished' , 'Centre_C' , 'Centre_L' , (Centre of Constrain and Load respectively), 'Centre_BB' (Centre of bounding box)
DA.CaptureTime = 'all' #used in Reaction Force (likely move inside DA_Call)
DA.PVGUI = False # This is needed in VM, as paraview will not run headless with VM. Currently on Vext.py requires to be run GUI on VM.
DA.Input_Curve = True # To include input curve taken from TiBA01 exp data.
DA.SS_Name = f'{DA.Vext_plane}_SS_{DA.Vext_1[0]},{DA.Vext_1[1]}_{DA.Vext_2[0]},{DA.Vext_2[1]}.csv'

#### To create comparison plots. DA results must exist individually. 

DA.FurtherPlots = False
DA.Input_Curve = False
#### Need to include some plot arguments here so user can decide
#### curves they want on a plot. Recommend 3 plots max total per graph
DA.PlotExp = ['Elastic_Yield_Plastic'] or '' # Select Exp_Data plots to be included. Format is ['Sample1','Sample2']
DA.PlotSim = ['TiBA01/CAD/1D_0.001_2D_0.001_3D_0.001/0.001_0.001_0.0_0.0_30/Elastoplastic_Force_PETIT/100_Adaptive_0.01/Centre_C'] or '' # Select Simulation plots to be included 
DA.Primary = 0 # Number here defines which index of data to use, PlotExp and PlotSim fall into one dict.
DA.xlim = '' or None # Usage:[xmin,max]. Included if user would like to change Plot Range | Default is [0,max(strain[Plots.Primary])] 
DA.ylim = '' or None # Usage:[ymin,ymax]. Included if user would like to change Plot Range | Default is [0,1.1*max(stress[Plots.Primary])]
DA.Diff_xmax_calc = '' or None #Manual override to run the diffs to a user defined strain % | Default is max(strain[Plots.Primary])
DA.xlim_diff = '' or None # Usage:[xmin,max]. Included if user would like to change Plot Range | Default is lowest of [0,max(strain[Plots.Primary]) or Diff_xmax_calc]
DA.ylim_diff = '' or None # Usage:[ymin,ymax]. Included if user would like to change Plot Range | Default is +/- max Diff (+10%)
#if Plots.Plotexp len=2 & Plot.PlotSim len=2, then Plots.Primary = 2 will select the first value from PlotSim as primary.

DIC = Namespace()
DIC.Execute_Analysis = False or False
DIC.Strain_Max = 2.1 or None