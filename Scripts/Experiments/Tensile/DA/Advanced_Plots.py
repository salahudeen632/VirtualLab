import numpy as np
import matplotlib.pyplot as plt
import csv
import sys
import os
from pathlib import Path
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)
from Parameters import DA

if DA.FurtherPlots == False:
    print("Furtherplots in Parameters is false exiting")
    exit()
# Must have same Vext locations for comparison to be valid and script to work.
#### Pulls Vext X Co-ords from parameters.py to name output file. 
Vext1x= str(DA.Vext_1[0])
Vext1y = str(DA.Vext_1[1])
Vext2x= str(DA.Vext_2[0])
Vext2y = str(DA.Vext_2[1])

folder_name = DA.Name
#### File inputs, calls Vext data from SIM, EXP data for associated sample, and input data taken from TiBA01_EXP to generate input SS curve.
input_csv = f'SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.csv'

new_file_out = []
strain_exp = {}
stress_exp = {}

for i in range(len(DA.PlotExp)):
    fname = f'{home}/VirtualLab/Materials/EXP_Raw/{DA.PlotExp[i]}.csv'
    strain_exp[i] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(8),unpack=True)
    stress_exp[i] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(9),unpack=True)
    new_file_out.append(DA.PlotExp[i])

strain_sim = {}
stress_sim = {}
for i in range(len(DA.PlotSim)):
    fname = f'{home}/VirtualLab/Output/Tensile/{project}/DA/{DA.PlotSim[i]}/{input_csv}'
    strain_sim[i] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(8),unpack=True)
    stress_sim[i] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(9),unpack=True)
    new_file_out.append(DA.PlotSim[i])

filename =''
for i in new_file_out:
    filename += ' '+ i

filename = filename.replace("/","_")
filename = filename[1:]
filename = filename.replace(" ","_")

experimental_data_file = f'{DA.Sample}.csv'

#### Load in the files.
strain_v,stress_v = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{input_csv}',delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
strain_e,stress_e = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{experimental_data_file}', delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
strain_input,stress_input = np.loadtxt(f'{home}/VirtualLab/Materials/Ti6Al4V_Experiment/FlowCurve_Plot.dat',delimiter="\t",unpack=True) #Can be hardcoded as input same for every sample

#### Convert input Strain to Strain % to match.
strain_input = strain_input*100 #To convert to strain % (as Code_aster takes strain input absolute not % in order to compare with exp and sim we convert to %)

#### Generate Fileout name based on sample and Vext locations 
directory = f'{home}/VirtualLab/Output/Tensile/{project}/DA/Comparison_Plots'
file_path_out = f'{home}/VirtualLab/Output/Tensile/{project}/DA/Comparison_Plots/{filename}.png'

isExist = os.path.exists(directory)
if not isExist:
    os.makedirs(directory)
plot_title = f'{DA.Sample}' # Generate title for plot, uses the sample name and mesh generation technique, ie TiBA01_CAD

#### Create plot for all data. 
plt.figure(figsize=(20,12))
plt.subplot(2,1,1)
for i in range(len(DA.PlotExp)):
    plt.plot(strain_exp[i],stress_exp[i],label= DA.PlotExp[i])

for i in range(len(DA.PlotSim)):
    plt.plot(strain_sim[i],stress_sim[i],label= DA.PlotSim[i].replace('/',' '))

if DA.Input_Curve == True:
    plt.plot(strain_input,stress_input,'g-',label="Input data (exp_A01)")

plt.xlim(0,DA.Diff_Cutoff)
plt.ylim(0,1e9)
plt.xlabel("Strain %")
plt.ylabel("Stress (Pa)")
plt.legend()

stress_exp_int = {}
stress_sim_int = {}
Diff_Exp = {}
Diff_Sim = {}
for i in range(len(DA.PlotExp)):
    strain_exp[i] = [x for x in strain_exp[i] if x <= DA.Diff_Cutoff]
    remove= np.arange(len(strain_exp[i]),len(stress_exp[i]))
    stress_exp[i] = np.delete(stress_exp[i],remove)
    stress_exp_int[i] = np.interp(strain_exp[0],strain_exp[i],stress_exp[i])
    Diff_Exp[i] = (stress_exp_int[i]-stress_exp[0])/max(stress_exp[0])

for i in range(len(DA.PlotSim)):
    strain_sim[i] = [x for x in strain_sim[i] if x <= DA.Diff_Cutoff]
    remove= np.arange(len(strain_sim[i]),len(stress_sim[i]))
    stress_sim[i] = np.delete(stress_sim[i],remove)
    stress_sim_int[i] = np.interp(strain_exp[0],strain_sim[i],stress_sim[i])
    Diff_Sim[i] = (stress_sim_int[i]-stress_exp[0])/max(stress_exp[0])

plt.subplot(2,1,2)
for i in range(len(DA.PlotExp)):
    plt.plot(strain_exp[0],Diff_Exp[i],label= DA.PlotExp[i])
for i in range(len(DA.PlotSim)):
    plt.plot(strain_exp[0],Diff_Sim[i],label= DA.PlotSim[i].replace('/',' '))
plt.xlim(0,DA.Diff_Cutoff)
plt.ylim(-0.3,0.3)
plt.xlabel("Strain %")
plt.ylabel("Stress % Diff from Exp max")
plt.legend()
plt.tight_layout()
plt.savefig(file_path_out)

print("Advanced plots has run")