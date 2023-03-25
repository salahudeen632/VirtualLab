import numpy as np
import matplotlib.pyplot as plt
import csv
import sys
from pathlib import Path
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)
from Parameters import DA

#### Pulls Vext X Co-ords from parameters.py to name output file. 
Vext1x= str(DA.Vext_1[0])
Vext1y = str(DA.Vext_1[1])
Vext2x= str(DA.Vext_2[0])
Vext2y = str(DA.Vext_2[1])

folder_name = DA.Name
#### File inputs, calls Vext data from SIM, EXP data for associated sample, and input data taken from TiBA01_EXP to generate input SS curve.
input_csv = f'SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.csv'
experimental_data_file = f'{DA.Sample}.csv'

#### Load in the files.
strain_v,stress_v = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{input_csv}',delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
strain_e,stress_e = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{experimental_data_file}', delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
strain_input,stress_input = np.loadtxt(f'{home}/VirtualLab/Materials/Ti6Al4V_Experiment/FlowCurve_Plot.dat',delimiter="\t",unpack=True) #Can be hardcoded as input same for every sample

#### Convert input Strain to Strain % to match.
strain_input = strain_input*100 #To convert to strain % (as Code_aster takes strain input absolute not % in order to compare with exp and sim we convert to %)

#### Generate Fileout name based on sample and Vext locations 
file_name_out = f'SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.png'
file_name_out1 = f'Diff_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.png'
file_path_out = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{file_name_out}'
file_path_out1 = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{file_name_out1}'

plot_title = f'{DA.Sample}' # Generate title for plot, uses the sample name and mesh generation technique, ie TiBA01_CAD

#### Create plot for all data. 


strain_e1 = [x for x in strain_e if x <= max(strain_e)]
remove = np.arange(len(strain_e1),len(stress_e))
stress_e1 = np.delete(stress_e,remove)
print(len(stress_e1))
x = np.sort(np.concatenate([strain_e,strain_v]))
print(len(x))
y1 = np.interp(x,strain_e1,stress_e1)
y2 = np.interp(x,strain_v,stress_v)
y= (y2-y1)/max(y1)
plt.figure(figsize=(20,12))
plt.subplot(2,1,1)
plt.plot(strain_v,stress_v,label="Vext_SS")
plt.plot(strain_e,stress_e,label="Exp_ext_SS")
if DA.Input_Curve ==True:
    plt.plot(strain_input,stress_input,'g-',label="Input data (exp_A01)")
plt.xlim(0,max(strain_e))
plt.ylim(0,1.1*max(stress_v))
plt.grid(linestyle = '--')
plt.title(plot_title)
plt.ylabel("Stress Pa")
plt.xlabel("Strain %")
plt.legend()
plt.subplot(2,1,2)
plt.plot(x,y,label="Percentage Difference Vext vs Exp_Raw")
plt.xlim(0,max(strain_e))
plt.ylim(-0.15,0.15)
plt.grid(linestyle = '--')
plt.title(plot_title+" Diff %")
plt.ylabel("Stress % Diff")
plt.xlabel("Strain %")
plt.tight_layout()
plotfile = file_path_out
plt.savefig(plotfile)