import numpy as np
import matplotlib.pyplot as plt
import csv
import sys
from pathlib import Path
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)
from Parameters import DA, Sample

#### Pulls Vext X Co-ords from parameters.py to name output file. 
Vext1x= str(DA.Vext_1[0])
Vext1y = str(DA.Vext_1[1])
Vext2x= str(DA.Vext_2[0])
Vext2y = str(DA.Vext_2[1])

folder_name = DA.Name
#### File inputs, calls Vext data from SIM, EXP data for associated sample, and input data taken from TiBA01_EXP to generate input SS curve.
input_csv = f'SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.csv'
experimental_data_file = f'{Sample}.csv'

#### Load in the files.
strain_v,stress_v = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{input_csv}',delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
strain_e,stress_e = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{experimental_data_file}', delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
strain_input,stress_input = np.loadtxt(f'{home}/VirtualLab/Materials/Ti6Al4V_Experiment/FlowCurve_Plot.dat',delimiter="\t",unpack=True) #Can be hardcoded as input same for every sample

#### Convert input Strain to Strain % to match.
strain_input = strain_input*100 #To convert to strain % (as Code_aster takes strain input absolute not % in order to compare with exp and sim we convert to %)

#### Generate Fileout name based on sample and Vext locations 
file_name_out = f'SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.png'
file_path_out = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{file_name_out}'
plot_title = f'{Sample}' # Generate title for plot, uses the sample name and mesh generation technique, ie TiBA01_CAD

#### Create plot for all data. 
plt.plot(strain_v,stress_v,label="Vext_SS")
plt.plot(strain_e,stress_e,label="Exp_ext_SS")
#plt.plot(strain_input,stress_input,'r-',label="Input data (exp_A01)")
plt.xlim(0,1.1*max(strain_e))
#plt.xlim(0, max(strain_input))
plt.ylim(0,1.1*max(stress_e))
plt.title(plot_title)
plt.ylabel("Stress Pa")
plt.xlabel("Strain %")
plt.legend()

#### Save plotted figure to DA_Sample_Meshtype folder.
plotfile = file_path_out
plt.savefig(plotfile)
