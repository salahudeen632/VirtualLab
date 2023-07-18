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
from Parameters import DIC
import os, glob
folder_name = DA.Name
file_name = DA.Sample
sim_name = DA.SS_Name
user_input_max_strain = DIC.Strain_Max
if user_input_max_strain == None:
   user_set_max_strain = 100
else:
   user_set_max_strain = user_input_max_strain
print(user_input_max_strain)
print(user_set_max_strain)
   

t,exp_strain = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{file_name}.csv', delimiter=",",skiprows=1,usecols=(0,11),unpack=True)
max_exp_strain = max(exp_strain)
step,sim_strain = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{sim_name}', delimiter=",",skiprows=1,usecols=(0,8),unpack=True)
max_sim_strain = max(sim_strain)
index_exp_strain = [i for i in range(len(exp_strain)) if exp_strain[i] > max_sim_strain]
print(len(exp_strain),max(exp_strain))
print(len(sim_strain),max(sim_strain))

max_strain = min(max_exp_strain,max_sim_strain,user_set_max_strain)
cut_DIC_strain = [x for x in exp_strain if x<= max_strain]
cut_Sim_strain = [x for x in sim_strain if x<= max_strain]

print(len(cut_DIC_strain),max(cut_DIC_strain))
print(len(cut_Sim_strain),max(cut_Sim_strain))
input_file_sim = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim.pvd'
output_file_sim = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_cut_Strain_max_{round(max_strain,2)}.pvd'
DIC_cut_from = int(t[len(cut_DIC_strain)]+3) # +2 as skip first 2 rows. +1 as by converting from length of list for strain to time value not index we lose 0 value.
print(DIC_cut_from)
sim_cut_from = len(cut_Sim_strain)+2 # +2 as skip first 2 rows.
time.sleep(5)
with open(input_file_sim, "r") as file_input:
   lines = file_input.readlines()

active_lines = len(lines)-2
cut_array = np.arange(sim_cut_from,active_lines,1)

with open(output_file_sim, "w") as file_output:
   for number, line in enumerate(lines):
      if number not in cut_array:
        file_output.write(line)

input_file_DIC = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}/{file_name}_DIC.pvd'
output_file_DIC = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}/{file_name}_DIC_cut_Strain_max_{round(max_strain,2)}.pvd'

with open(input_file_DIC, "r") as file_input:
   lines = file_input.readlines()

active_lines = len(lines)-2
cut_array = np.arange(DIC_cut_from,active_lines,1)

with open(output_file_DIC, "w") as file_output:
   for number, line in enumerate(lines):
      if number not in cut_array:
        file_output.write(line)

### Add new layer of cutting the sim data around the yield stress point to create linear strain rate at Vext.
### Utilise output from 0.2 yield_strength saved in DA

   #  writer.writerow(["Youngs Modulus","Yield Stress","Yield Strain pc","Yield step"])
output_file_name = f'YM_Yield_Stress_Step.csv'
file_path = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{output_file_name}'

YM,YStress, YStrain,YStep = np.loadtxt(file_path, delimiter=',',skiprows=1)
input_cut_sim = output_file_sim
output_sim_lower = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_cut_lower_Strain_max_{round(max_strain,2)}.pvd'
output_sim_higher = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_cut_higher_Strain_max_{round(max_strain,2)}.pvd'
YStep = YStep + 3 #Handles headers in pvd format.
time.sleep(3)
with open(input_cut_sim, "r") as file_input:
   lines = file_input.readlines()

active_lines = len(lines)-2
cut_array = np.arange(YStep,active_lines,1)
print('cut array',cut_array)
with open(output_sim_lower, "w") as file_output:
   for number, line in enumerate(lines):
      if number not in cut_array:
        file_output.write(line)

with open(input_cut_sim, "r") as file_input:
   lines = file_input.readlines()

active_lines = len(lines)-2
cut_array = np.arange(2,YStep,1)
print('cut array',cut_array)

with open(output_sim_higher, "w") as file_output:
   for number, line in enumerate(lines):
      if number not in cut_array:
        file_output.write(line)