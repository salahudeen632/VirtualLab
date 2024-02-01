import sys
import os
import salome
import numpy as np
salome.salome_init()
import salome_notebook
from importlib import import_module
import SalomeFunc
from pathlib import Path
import csv
from types import SimpleNamespace as Namespace
import time
home = str(Path.home())
project = 'WIP_TensileBenchmark' #input project here, it is where the parameters file is stored and is used for organisation of DA files.
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)

import pvsimple
pvsimple.ShowParaviewView()
from pvsimple import *

#### Import Parameter inputs from Parameters.py, this could be done either one or the other, however both were used here for ease.
DADict = SalomeFunc.GetArgs()
ParametersDA = DADict['ParametersDA']
ParametersSim = DADict['ParametersSim']
Sim_Name = ParametersDA['Sim_Name']
# print(ParametersDA)
########## Input files.
Reaction_Force = np.loadtxt("{}/ReactionForce_init.txt".format(DADict['CALC_DIR']))
input_file = ParametersDA['Subject'] #input file name here, default TensileTest" ensure file is in correct directory. 
input_timesteps = len(Reaction_Force) # So it can handle adaptive timestepping and variable timesteps without hardcoding.
file_name = f'{input_file}.rmed'
timesteps_list = str(list(range(input_timesteps)))
rmed_file_path = f'{home}/VirtualLab/Output/Tensile/{project}/{Sim_Name}/Aster'
file_in = f'{rmed_file_path}/{file_name}'

####### VExt locations pulled from parameters
Vext1x= str(ParametersDA['Vext_1'][0])
Vext1y = str(ParametersDA['Vext_1'][1])
Vext2x= str(ParametersDA['Vext_2'][0])
Vext2y = str(ParametersDA['Vext_2'][1])

###### Generating file names for VExt data
file_name1 = f'Centre_C_Disp{Vext1x}_{Vext1y}.csv'
SaveData1 = f'Centre_C_Disp{Vext1x}_{Vext1y}0.csv'
file_name2 = f'Centre_C_Disp{Vext2x}_{Vext2y}.csv'
SaveData2 = f'Centre_C_Disp{Vext2x}_{Vext2y}0.csv'

# print("filename1"+file_name1)
# print("filename1"+file_name2)
output_file1 = "{}/{}".format(DADict['CALC_DIR'],file_name1)
Save_name1 = "{}/{}".format(DADict['CALC_DIR'],SaveData1)
output_file2 = "{}/{}".format(DADict['CALC_DIR'],file_name2)
Save_name2 = "{}/{}".format(DADict['CALC_DIR'],SaveData2)

# print("filename1"+output_file1)
# print("filename1"+output_file2)
# print("filename1"+Save_name1)
# print("filename1"+Save_name2)

#############

####### Start of scripts for Paraview, version 5.6 (currently paravis as has included MEDReader)
#### Loading data in, making active source.
RMED_file = pvsimple.MEDReader(FileName=file_in) # Read results file in.
animationScene1 = GetAnimationScene() # Generate animation scene
animationScene1.UpdateAnimationUsingDataTimeSteps() #Update with timesteps loaded.
RMED_file.AllTimeSteps = timesteps_list # Properties modified on RMED_file
renderView1 = GetActiveViewOrCreate('RenderView') # get active view
RMED_fileDisplay = Show(RMED_file, renderView1) # # show data in view
RMED_fileDisplay.Representation = 'Surface' # trace defaults for the display properties.

#### Obtain bounding box from data to get transform conditions to center sample

indata = GetActiveSource()
bounds = indata.GetDataInformation().GetBounds()
centre = ((bounds[0] + bounds[1])/2, (bounds[2] + bounds[3])/2,(bounds[4] + bounds[5])/2)
centre_point_x = centre[0]
centre_point_y = centre[1]
centre_point_z = centre[2]

transform1 = Transform(Input=RMED_file)
transform1.Transform.Translate = [-centre_point_x, -centre_point_y, -centre_point_z]# Values taken to centre sample. XYZ

# create a new 'Clip' for CSA left side of Vext
clip1 = Clip(Input=transform1)
# Properties modified on clip1.ClipType
clip1.ClipType.Origin = [-0.0125, 0, 0] 
clip1.Invert = 0
# create a new 'Clip' for CSA right side of Vext
clip2 = Clip(Input=clip1)
clip2.ClipType.Origin = [0.0125, 0, 0]
clip2.Invert = 1
##integrate variables retrieves volume of Vext clipped volume.
integrateVariables1 = IntegrateVariables(Input=clip2)
###Create spreadsheet for data to be displayed and saved from
spreadSheetView1 = CreateView('SpreadSheetView')
spreadSheetView1.ColumnToSort = ''
spreadSheetView1.BlockSize = 1024
integrateVariables1Display = Show(integrateVariables1, spreadSheetView1)
spreadSheetView1.FieldAssociation = 'Cell Data'

##### File name and location for CSA data, stored with mesh.

mesh_path = ParametersDA['Mesh_SubPath']
# print(mesh_path)
ExportView(f'/home/ibsim/VirtualLab/Output/Tensile/WIP_TensileBenchmark/Meshes/{mesh_path}/CSA.csv', view=spreadSheetView1)


extractGroup1 = ExtractGroup(Input=transform1)
extractGroup1.AllGroups = ['GRP_Constrain']
extractGroup1 = FindSource('ExtractGroup1')

objectDisplay = Show(extractGroup1, renderView1)
bounds1 = GetActiveSource().GetDataInformation().GetBounds()
centre_slice = ((bounds1[4]+bounds1[5])/2) #Constrain based centre slice 

slice1 = Slice(Input=transform1)
slice1.SliceType.Origin = [0.0, 0.0, centre_slice]
slice1.SliceType.Normal = [0.0, 0.0, 1.0]

#### Filter 2 - Calculator (Flatten surface)
slice1 = FindSource('Slice1')
calculator1 = Calculator(Input=slice1)# create a new 'Calculator'
calculator1.CoordinateResults = 1
calculator1.Function = 'coordsX*iHat+coordsY*jHat' # Properties modified on calculator1
#### Filter 3 - Transform to centre on origin (using bounding box(X-Y max/min))
calculator1 = FindSource('Calculator1')# find source

#### Filter 4 - Find DISP values for constrain side of extensometer
probePointOverTime1 = ProbePointOverTime(Input=calculator1,
    Source='Fixed Radius Point Source')# create a new 'Probe Point Over Time'
# mEDReader1 = FindSource('MEDReader1') # mEDReader is used to capture data at every timestep loaded.
# mEDReader1.AllTimeSteps = []
probePointOverTime1.Source.Center = ParametersDA['Vext_1']# Selects location for constrain side of extensometer

#### Filter 5 - Find DISP values for load side of extensometer.
probePointOverTime2 = ProbePointOverTime(Input=calculator1,
    Source='Fixed Radius Point Source')
probePointOverTime2.Source.Center = ParametersDA['Vext_2'] # Selects location for load side of extensometer

#### Save VExt data to CSV.
SaveData(output_file1, probePointOverTime1)
SaveData(output_file2, probePointOverTime2)

print("Finished getting core Vext data")
print("Output saved",output_file1,output_file2)

#### Fixing file names. This may become redundant with later Paraview versions.
#### For some reason SaveData adds an extra 0 onto the file name
time.sleep(1)# Savedata function is slow, therefore we add wait function so rename has a file to rename.
os.rename(Save_name1,output_file1)
os.rename(Save_name2,output_file2)

print("If running in GUI mode you may now close Salome_meca to continue DA")

