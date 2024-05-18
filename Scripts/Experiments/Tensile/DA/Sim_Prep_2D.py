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
project = 'ML_Study' #input project here, it is where the parameters file is stored and is used for organisation of DA files.
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'

import pvsimple
pvsimple.ShowParaviewView()
from pvsimple import *

#### Import Parameter inputs from Parameters.py, this could be done either one or the other, however both were used here for ease.
DADict = SalomeFunc.GetArgs()
ResData = DADict['ResData']
ResFile = ResData['File']
ParametersDA = DADict['ParametersDA']
ParametersSim = DADict['ParametersSim']
Sim_Name = ParametersDA['Sim_Name']

########## Input files.
Reaction_Force = np.loadtxt("{}/ReactionForce_init.txt".format(DADict['CALC_DIR']))
input_file = ParametersDA['Subject'] #input file name here, default TensileTest" ensure file is in correct directory. 
input_timesteps = len(Reaction_Force) # So it can handle adaptive timestepping and variable timesteps without hardcoding.
file_name = f'{input_file}.rmed'
timesteps_list = str(list(range(input_timesteps)))
rmed_file_path = f'{home}/VirtualLab/Output/Tensile/{project}/{Sim_Name}/Aster'
file_in = f'{rmed_file_path}/{file_name}'
###### Generating file names for DIC_PREP data.

folder_name = ParametersDA['Name']
file_name = ParametersDA['Sample']
output_file = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_Sim.pvd'
output_stats = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}/Stats.csv'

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

########### Application of Filters ##########
#### Filter 1 - ExtractGroup
extractGroup1 = ExtractGroup(Input=RMED_file) # create a new 'Extract Group'
extractGroup1.AllGroups = ['GRP_Rough']# Properties modified on extractGroup1 Use Polish for DIC, Rough for extensometer as per exp. Can vary for your exp.
#### Filter 2 - Calculator (Flatten surface)
extractGroup1 = FindSource('ExtractGroup1')# find source
calculator1 = Calculator(Input=extractGroup1)# create a new 'Calculator'
calculator1.CoordinateResults = 1
calculator1.Function = 'coordsX*iHat+coordsY*jHat' # Properties modified on calculator1

#### Filter 3 - Transform to centre on origin (using bounding box(X-Y max/min))
calculator1 = FindSource('Calculator1')# find source
transform1 = Transform(Input=calculator1)
transform1.Transform.Translate = [-centre_point_x, -centre_point_y, 0.0]# Values taken to centre sample, no Z value needed after calculator filter.

transform1 = FindSource('Transform1')
clip1 = Clip(Input=transform1)
clip1.ClipType.Origin = [-0.010, 0.0, 0.0]
clip1.Invert = 0 

clip1 = FindSource('Clip1')
clip2 = Clip(Input=clip1)
clip2.ClipType.Origin = [0.010, 0.0, 0.0]
clip2.Invert = 1 

clip2 = FindSource('Clip2')
clip3 = Clip(Input=clip2)
clip3.ClipType.Origin = [0.0, -0.005, 0.0]
clip3.ClipType.Normal = [0, 1, 0]
clip3.Invert = 0

clip3 = FindSource('Clip3')
clip4 = Clip(Input=clip3)
clip4.ClipType.Origin = [0.0, 0.005, 0.0]
clip4.ClipType.Normal = [0, 1, 0]
clip4.Invert = 1
clip4 = FindSource('Clip4')

resampleToImage1 = ResampleToImage(Input=clip4)
resampleToImage1.SamplingDimensions = [120, 72, 1]
resampleToImage1 = GetActiveSource()

SaveData(output_file, proxy=resampleToImage1, WriteTimeSteps=1)
