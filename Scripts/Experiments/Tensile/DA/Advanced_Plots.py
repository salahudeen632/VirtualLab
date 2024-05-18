import numpy as np
import matplotlib.pyplot as plt
import csv
import sys
import os
from pathlib import Path
from matplotlib import rcParams
from types import SimpleNamespace

home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)

def main(DA2):
    DA = SimpleNamespace(**DA2)
    print(DA)

    # Must have same Vext locations for comparison to be valid and script to work.
    # Pulls Vext X Co-ords from parameters.py to name output file. 
    Vext1x= str(DA.Vext_1[0])
    Vext1y = str(DA.Vext_1[1])
    Vext2x= str(DA.Vext_2[0])
    Vext2y = str(DA.Vext_2[1])

    folder_name = DA.Name
    # File inputs, calls Vext data from SIM, EXP data for associated sample, and input data taken from TiBA01_EXP to generate input SS curve.
    input_csv = f'SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.csv'

    strain = {}
    stress = {}
    # Iterate through Exp indicated by user in Parameters.py to load data in and add to Stress/Strain Dicts.
    for i in range(len(DA.PlotExp)):
        fname = f'{home}/VirtualLab/Materials/EXP_Raw/{DA.PlotExp[i]}.csv'
        strain[i] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(11),unpack=True)
        stress[i] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(12),unpack=True)

    # Iterate through Sim indicated by user in Parameters.py to load data in and add to Stress/Strain Dicts.
    for i in range(len(DA.PlotSim)):
        fname = f'{home}/VirtualLab/Output/Tensile/{project}/DA/{DA.PlotSim[i]}_{input_csv}'
        strain[i+len(DA.PlotExp)] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(8),unpack=True)
        stress[i+len(DA.PlotExp)] = np.loadtxt(fname, delimiter=",",skiprows=1,usecols=(9),unpack=True)

    # Formats Sim names to get rid of / for naming
    Format_Sim = []
    for i in range(len(DA.PlotSim)):
        temp_sim = DA.PlotSim[i].replace('/',' ')
        Format_Sim.append(temp_sim)
    # Saves Exp names to variable.
    Format_Exp = DA.PlotExp 
    # Create Datasets list to be used throughout.
    if len(DA.PlotExp) > 0:
        Datasets = Format_Exp + Format_Sim
    else: 
        Datasets = Format_Sim

    # Load in input curve to be used if selected.
    strain_input,stress_input = np.loadtxt(f'{home}/VirtualLab/Materials/Ti6Al4V_Experiment/Elastic_Yield_Plastic.dat',delimiter="\t",unpack=True) #Can be hardcoded as input same for every sample
    # Convert input Strain to Strain % to match Exp and Sim, Solver uses raw not % values.
    strain_input = strain_input*100 #To convert to strain % (as Code_aster takes strain input absolute not % in order to compare with exp and sim we convert to %)

    # Generate Fileout name and directory.
    directory = f'{home}/VirtualLab/Output/Tensile/{project}/DA/Comparison_Plots/{Datasets[DA.Primary]}'
    file_path_out = f'{directory}/{str(Datasets)[1:-1]}.png'

    # Creates Directory if required.
    isExist = os.path.exists(directory)
    if not isExist:
        os.makedirs(directory)

    # Create plot for all data.
    # Generates Title for Diff plot. 
    plot_title = f'Diff % to {Datasets[DA.Primary]} (Uses Max stress)' # Generate title for plot, uses the sample name and mesh generation technique, ie TiBA01_CAD
    plt.rcParams.update({'font.size':16})
    plt.figure(figsize=(20,20))
    plt.subplot(2,1,1)
    for i in range(len(Datasets)):
        plt.plot(strain[i],stress[i],label= Datasets[i])

    if DA.Input_Curve == True:
        plt.plot(strain_input,stress_input,label="Input data (exp_A01)")

    if DA.xlim == None:
        plt.xlim(0,max(strain[DA.Primary]))
    else:
        plt.xlim(DA.xlim)

    if DA.ylim == None:
        plt.ylim(0,1.1*max(stress[DA.Primary]))
    else:
        plt.ylim(DA.ylim)
    plt.xlabel("Strain %")
    plt.ylabel("Stress (Pa)")
    plt.legend()

    # Checks if Diff_xmax_calc is set by user, then applies if so
    if DA.Diff_xmax_calc == None:
        Diff_Cutoff = max(strain[DA.Primary])
    else:
        Diff_Cutoff = DA.Diff_xmax_calc

    # Creates list same dimensions as Datasets in order to make sure range is same for each Diff Set
    Diff_Cut_List = []
    for i in range(len(Datasets)):
        if Diff_Cutoff > max(strain[i]):
            Diff_Cut_List.append(max(strain[i]))
        else:
            Diff_Cut_List.append(Diff_Cutoff)

    primary_cut_stress = {}
    primary_cut_strain = {}
    cut_stress = {}
    cut_strain = {}
    int_stress = {}
    Diff = {}
    Rel_Diff = {}
    Diff_max = {}
    Rel_Diff_max = {}

    # Performs Diffs for each Secondary against Primary Dataset.
    for i in range(len(Datasets)):
        primary_cut_strain[i] = [x for x in strain[DA.Primary] if x <= Diff_Cut_List[i]]
        cut_strain[i] = [x for x in strain[i] if x <= Diff_Cut_List[i]]
        primary_cut_stress[i] = stress[DA.Primary][:len(primary_cut_strain[i])]
        cut_stress[i] = stress[i][:len(cut_strain[i])]
        int_stress[i] = np.interp(primary_cut_strain[i],cut_strain[i],cut_stress[i])
        Diff[i] = 100*((int_stress[i]-primary_cut_stress[i])/(max(primary_cut_stress[i])))
        #Rel_Diff[i] = 100*((int_stress[i]-primary_cut_stress[i])/(primary_cut_stress[i]))
        Diff_max[i] = max(abs(Diff[i]))
        #Rel_Diff_max[i] = max(abs(Rel_Diff[i]))

    ylim_diff = 1.1*max(Diff_max.values())
    # ylim_Rel_Diff = 1.1*max(Rel_Diff_max.values())
    #Create Plot for Diffs
    plt.subplot(2,1,2)
    for i in range(len(Datasets)):
        plt.plot(primary_cut_strain[i],Diff[i],label = f'{Datasets[i]} Max % Error {round(Diff_max[i],2)}%')
    plt.xlabel("Strain %")
    plt.ylabel(f'Stress % Diff from Primary')
    plt.legend()
    # file_path = f'/home/alex/VirtualLab/Output/Tensile/WIP_TensileBenchmark/DA/Comparison_Plots/Diff.csv'
    # with open(file_path, 'w') as f:
    #     writer = csv.writer(f)
    #     writer.writerow(["Diff %","Raw Stress Primary", "Int Stress Primary","Raw Strain Primary"])
    #     a = list(Rel_Diff[1])
    #     b = list(primary_cut_stress[0])
    #     c = list(int_stress[1])
    #     d = list(primary_cut_strain[DA.Primary])
    #     writer.writerows(zip(a,b,c,d))


    if DA.xlim_diff == None:
        plt.xlim(0,max(strain[DA.Primary]))
    else:
        plt.xlim(DA.xlim_diff)
    if DA.ylim_diff == None:
        plt.ylim(-ylim_diff,ylim_diff)
    else:
        plt.ylim(DA.ylim_diff)

    # plt.subplot(3,1,3)
    # for i in range(len(Datasets)):
    #     plt.plot(primary_cut_strain[i],Rel_Diff[i],label = f'{Datasets[i]} Max % Error {round(Rel_Diff_max[i],2)}%')
    # if DA.xlim_diff == None:
    #     plt.xlim(0,max(strain[DA.Primary]))
    # else:
    #     plt.xlim(DA.xlim_diff)
    # if DA.ylim_diff == None:
    #     plt.ylim(-ylim_diff,ylim_diff)
    # else:
    # #     plt.ylim(DA.ylim_diff)
    # plt.xlabel("Strain %")
    # plt.ylabel(f'Stress % Rel_Diff from Primary')
    # plt.legend()
    plt.title(plot_title)
    plt.tight_layout()
    # plt.savefig(f'/home/alex/VirtualLab/Output/Tensile/WIP_TensileBenchmark/DA/Comparison_Plots/{Datasets[DA.Primary]}/{Datasets[(DA.Primary)]}_{len(Datasets)-1}.png')
    plt.savefig(file_path_out)
    print("FurtherPlots has executed")