import numpy as np
import matplotlib.pyplot as plt
import csv
import sys
from pathlib import Path
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)
from types import SimpleNamespace

def main(DA2):
    #### Pulls Vext X Co-ords from parameters.py to name output file. 
    DA = SimpleNamespace(**DA2)
    Vext1x= str(DA.Vext_1[0])
    Vext1y = str(DA.Vext_1[1])
    Vext2x= str(DA.Vext_2[0])
    Vext2y = str(DA.Vext_2[1])
    Vext_plane = DA.Vext_plane
    folder_name = DA.Name
    #### File inputs, calls Vext data from SIM, EXP data for associated sample, and input data taken from TiBA01_EXP to generate input SS curve.
    input_csv = f'{Vext_plane}_SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.csv'
    experimental_data_file = f'{DA.Sample}.csv'

    #### Load in the files.
    strain_sim,stress_sim = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{input_csv}',delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
    # strain_exp,stress_exp = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{experimental_data_file}', delimiter=",",skiprows=1,usecols=(11,12),unpack=True)
    strain_input,stress_input = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/Elastic_Yield_Plastic.csv',delimiter=",",skiprows=1,usecols=(11,12),unpack=True) #Can be hardcoded as input same for every sample
    strain_exp,stress_exp = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/DIC_Raw.csv', delimiter=",",skiprows=1,usecols=(11,12),unpack=True)

    #### Generate Fileout name based on sample and Vext locations 
    file_name_out = f'{Vext_plane}_SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.png'
    file_path_out = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{file_name_out}'
    # Generates Title based on Sim 
    Title = DA.Name.replace('/',' ')
    plot_title = f'{Title}' 

    #### Create plot for all data. 
    plt.figure(figsize=(20,12))
    plt.subplot(2,1,1)
    plt.plot(strain_sim,stress_sim,label="Sim")
    plt.plot(strain_exp,stress_exp,label="Exp_ext_SS")
    plt.plot(strain_input,stress_input,'g-',label="Input data (exp_A01)")
    plt.xlim(0,1.1*max(strain_sim))
    plt.grid(linestyle = '--')
    plt.title(plot_title)
    plt.ylabel("Stress Pa")
    plt.xlabel("Strain %")
    plt.legend()

    # Prepares Data for diff and performs Diff
    if max(strain_exp) > max(strain_sim):
        cut_strain_exp = [x for x in strain_exp if x <= max(strain_sim)]
        cut_stress_exp = stress_exp[:len(cut_strain_exp)]
        cut_strain_sim = strain_sim
        cut_stress_sim = stress_sim
        int_stress = np.interp(cut_strain_exp,cut_strain_sim,cut_stress_sim)
        Diff = 100*(int_stress-cut_stress_exp)/(max(cut_stress_exp))
        Diff_max = max(abs(Diff))
    else:
        cut_strain_exp = strain_exp
        cut_stress_exp = stress_exp
        cut_strain_sim = [x for x in strain_sim if x <= max(strain_exp)]
        cut_stress_sim = stress_sim[:len(cut_strain_sim)]
        int_stress = np.interp(cut_strain_exp,cut_strain_sim,cut_stress_sim)
        Diff = 100*((int_stress-cut_stress_exp)/(max(cut_stress_exp)))
        Diff_max = max(abs(Diff))

    ylim_diff = 1.1*Diff_max
    #Plots Diffs on subplot
    plt.subplot(2,1,2)
    plt.plot(cut_strain_exp,Diff,label = f'{Title} Max error {round(max(abs(Diff)),2)}%')
    plt.xlim(0,1.1*max(cut_strain_sim))
    plt.ylim(-1.1*max(abs(Diff)),1.1*max(abs(Diff)))
    plt.grid(linestyle = '--')
    plt.title('Diff %')
    plt.ylabel("Stress % Diff from Exp Max")
    plt.xlabel("Strain %")
    plt.legend()
    plt.tight_layout()

    #Saves file to correct location
    plotfile = file_path_out
    plt.savefig(plotfile)