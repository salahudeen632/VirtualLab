import numpy as np
import csv
import sys
from pathlib import Path
from itertools import zip_longest
import time
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)
from Parameters import Sim
from Parameters import DA
import os, glob
folder_name = DA.Name
file_name = DA.Sample
sim_name = DA.SS_Name
for filename in glob.glob(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}/Stats1*'):
    os.remove(filename)

t,exp_strain = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{file_name}.csv', delimiter=",",skiprows=1,usecols=(0,11),unpack=True)
max__exp_strain = max(exp_strain)
sim_strain = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{sim_name}', delimiter=",",skiprows=1,usecols=(8),unpack=True)
max_sim_strain = max(sim_strain)
sim_strain_cut = 3.2 # 3.2 for 01, 1.74 for 02
index_exp_strain = [i for i in range(len(exp_strain)) if exp_strain[i] > max_sim_strain]
print(t[index_exp_strain[0]])


input_file = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}.pvd'
output_file = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_cut.pvd'
cut_from = 146
time.sleep(5)
with open(input_file, "r") as file_input:
   lines = file_input.readlines()

active_lines = len(lines)-2
cut_array = np.arange(cut_from,active_lines,1)


with open(output_file, "w") as file_output:
   for number, line in enumerate(lines):
      if number not in cut_array:
        file_output.write(line)