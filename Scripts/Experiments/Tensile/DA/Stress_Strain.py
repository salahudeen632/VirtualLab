import numpy as np
import csv
import sys
from pathlib import Path
from itertools import zip_longest
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)
from types import SimpleNamespace
def main(DA2):
    #### Pulls Vext X Co-ords from parameters.py to name output file. 
    DA = SimpleNamespace(**DA2)
    # print(DA)
    Vext1x= str(DA.Vext_1[0])
    Vext1y = str(DA.Vext_1[1])
    Vext2x= str(DA.Vext_2[0])
    Vext2y = str(DA.Vext_2[1])

    Vext_plane = DA.Vext_plane
    ### Generates expected file names from parameters.py
    Vext1_file = f'{Vext_plane}_Disp{Vext1x}_{Vext1y}.csv'
    Vext2_file = f'{Vext_plane}_Disp{Vext2x}_{Vext2y}.csv'
    # print(DA.Sim_Name)
    # print(DA.Name)
    folder_name = DA.Name

    ### From Vext info generates a output CSV file. 
    output_file_name = f'{Vext_plane}_SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.csv'

    ####Load in displacement from Vext, we use X for strain. ie col = 0
    # input_A = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{Vext1_file}'
    # input_B = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{Vext2_file}'
    input_A = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{Vext1_file}'
    input_B = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{Vext2_file}'
    disp_A = np.loadtxt(input_A, delimiter=",",skiprows=1,usecols=0)
    disp_B = np.loadtxt(input_B, delimiter=",",skiprows=1,usecols=0)

    ####Force taken from ReactionForce_init.txt, only one col.
    input_C = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/ReactionForce_init.txt'
    reaction_force =  np.loadtxt(input_C)
    Load = reaction_force/1000 # To calculate Load in kN to match EXP data.
    #### Pulled from Parameters.py
    gauge_length  = DA.Vext_2[0]-DA.Vext_1[0] ## SI units, default is 25mm, it only considers Strain in X currently as this is required for experiment.


    ####CSA calculated from paravis of mesh file.
    mesh_path = DA.Mesh_SubPath
    Vext_volume = np.loadtxt(f'/{home}/VirtualLab/Output/Tensile/{project}/Meshes/{mesh_path}_CSA.csv',delimiter=',',skiprows=1,usecols=(2))
    csa = Vext_volume/0.025
    ####Strain calc#######
    rel_disp = disp_B-disp_A   #Relative displacement

    Strain = (rel_disp/gauge_length)*100 # Strain percentage across Vext gauge length

    ####Stress calc######
    Stress= np.abs(reaction_force/csa)

    # Writing data to CSV file for plotting.
    file_path = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{output_file_name}'
    with open(file_path, 'w') as f:
        writer = csv.writer(f)
        writer.writerow(["Total steps","Cycle Elapsed Time (s)","Total Cycles","Elapsed Cycles","Step","Total Cycle Count","Position (unique to exp)","Load (Reaction Force) kN","Strain %","Stress (Pa)"])
        a = list(range(len(reaction_force))) #First column using timesteps instead of time from SIM
        b = [] # Creating empty lists to be filled by zip_longest to fill out CSV to match EXP data.
        c = []
        d = []
        e = [] 
        f = []
        g = []
        writer.writerows(zip_longest(a,b,c,d,e,f,g,Load,Strain,Stress, fillvalue=1))
