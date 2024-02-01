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

t,exp_strain = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{file_name}.csv', delimiter=",",skiprows=1,usecols=(0,11),unpack=True)
max_exp_strain = max(exp_strain)
step,sim_strain = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{sim_name}', delimiter=",",skiprows=1,usecols=(0,8),unpack=True)
max_sim_strain = max(sim_strain)
index_exp_strain = [i for i in range(len(exp_strain)) if exp_strain[i] > max_sim_strain]


###assign strain/time value constant. This value dictates that each 0.01% strain will equal 1 second.
strain_time_pc_input = 1 
absolute_strain_time_exp = strain_time_pc_input
absolute_strain_time_sim = strain_time_pc_input
##################################################### SIM ###################################

### find strain change between each time step for len of step (sim)
strain_per_step_sim = []
strain_per_step_sim.append(0)
for i in range(1,len(sim_strain)):
   strain_per_step_sim.append((sim_strain[i]-sim_strain[i-1]))
timestep_sim = []
timestep_sim.append(0)
for i in range(1,len(sim_strain)):
   timestep_sim.append(timestep_sim[i-1]+(absolute_strain_time_sim*strain_per_step_sim[i]))
   # timestep_sim[i] = np.round(timestep_sim[i],5)
print('')
print('len sim ts',len(timestep_sim))
print('len of sim strain',len(sim_strain))
# print('timesteps sim',timestep_sim)
### resample the .pvd for sim for linear strain rate.
input_file_sim = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim.pvd'
output_file_sim = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_Strain_sampled.pvd'

begin = []
begin.append(f'<VTKFile type="Collection" version="1.0" byte_order="LittleEndian" header_type="UInt64">')
begin.append(f' <Collection>')

data = []
for i in range(2,(len(sim_strain)+2)):
    data.append(f'<DataSet timestep="{timestep_sim[i-2]}" part="0" file="{file_name}_Sim/{file_name}_Sim_0_{i-2}.vti"/>')

close = []
close.append(f' </Collection>')
close.append(f'</VTKFile>')

with open(output_file_sim, "w") as file_output:
    file_output.write(str(begin[0]))
    file_output.write("\n"+str(begin[1])+"\n")
    for number,line in enumerate(data):
        file_output.write("\t"+"\t"+str(line)+"\n")
    file_output.write("\t"+str(close[0]))
    file_output.write("\n"+str(close[1])+"\n")
#################################################### EXP ##########################

# ###
input_file = f'/home/alex/VirtualLab/Materials/Tensile_DIC/TiBA09_Exp_pvd/TiBA09_DIC_tidy.pvd'
with open(input_file,"r") as file_input:
    lines = file_input.readlines()

print("len of lines",len(lines))
print("len of t",len(t))

###find timestep value of each line in tidied pvd file (accounts for missing values beginning and end.)
# tidied_timelist = []
# for i in range(2,(len(lines)-2)):
#    tidied_timelist.append(lines[i].split('"')[1])
# print('len of tidied timelist',len(tidied_timelist))
# ### create new list of strain at associated time values.
# integer_t = [] ## Create list same len as exp_strain with t values in integer format.
# for i in range(len(t)):
#     integer_t.append(int(t[i]))
# # create dictionary containing index values linking DIC images to associated exp time values.
# time_keys = {}
# for i,x in enumerate(integer_t):
#     time_keys.setdefault(x, []).append(i)
# print('len of timekeys',len(time_keys))
# # print(time_keys[293][0])
# print('end strain from keys',exp_strain[time_keys[291][0]])

# for i in range(len(time_keys)):
    
### find strain change between each time step for len of tidied timelist
# strain_per_step_exp = []
# strain_per_step_exp.append(0)
# # for i in range(1,len(time_keys)):
# for i in range(1,286):
#    strain_per_step_exp.append((exp_strain[int(tidied_timelist[i])]-exp_strain[int(tidied_timelist[i-1])]))
# timestep_exp = []
# for i in (time_keys):
#    timestep_exp.append(absolute_strain_time_exp*(exp_strain[time_keys[i][0]]))
# timestep_exp[0] = 0 
# print('len timesteps exp',len(timestep_exp))
# # print(timestep_exp)
# # print('above timestepp exp, below tidied timelist')
# # print(tidied_timelist)
# # print('timestep exp',timestep_exp)
# # print('exp strain index',exp_strain)
# # print('expstrain max manual',timestep_exp[398])
# # print('timesteps exp',timestep_exp)
# ### resample the .pvd for exp for linear strain rate.
# input_file_exp = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}_Exp_pvd/{file_name}_DIC_tidy.pvd'
# output_file_exp = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}_Exp_pvd/{file_name}_DIC_Strain_Sampled.pvd'
# # ### create strain list for DIC frames.

# data2 = []
# for i in range(2,(len(tidied_timelist)+2)):
#     data2.append(f'<DataSet timestep="{timestep_exp[i-2]}" part="0" file="{file_name}_Exp/{file_name}_Exp_0_{tidied_timelist[i-2]}.vti"/>')

# with open(output_file_exp, "w") as file_output:
#     file_output.write(str(begin[0]))
#     file_output.write("\n"+str(begin[1])+"\n")
#     for number,line in enumerate(data2):
#         file_output.write("\t"+"\t"+str(line)+"\n")
#     file_output.write("\t"+str(close[0]))
#     file_output.write("\n"+str(close[1])+"\n")


# max_strain = min(max_exp_strain,max_sim_strain,user_set_max_strain)
# cut_DIC_strain = [x for x in exp_strain if x<= max_strain]
# cut_Sim_strain = [x for x in sim_strain if x<= max_strain]

# # print(len(cut_DIC_strain),max(cut_DIC_strain))
# # print(len(cut_Sim_strain),max(cut_Sim_strain))
# input_file_sim = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim.pvd'
# output_file_sim = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_cut_Strain_max_{round(max_strain,2)}.pvd'
# DIC_cut_from = int(t[len(cut_DIC_strain)]+3) # +2 as skip first 2 rows. +1 as by converting from length of list for strain to time value not index we lose 0 value.
# # print(DIC_cut_from)
# sim_cut_from = len(cut_Sim_strain)+2 # +2 as skip first 2 rows.
# time.sleep(5)


# with open(input_file_sim, "r") as file_input:
#    lines = file_input.readlines()

# active_lines = len(lines)-2
# cut_array = np.arange(sim_cut_from,active_lines,1)

# with open(output_file_sim, "w") as file_output:
#    for number, line in enumerate(lines):
#       if number not in cut_array:
#         file_output.write(line)

# input_file_DIC = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}/{file_name}_DIC_tidy.pvd'
# output_file_DIC = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}/{file_name}_DIC_cut_Strain_max_{round(max_strain,2)}.pvd'

# with open(input_file_DIC, "r") as file_input:
#    lines = file_input.readlines()

# active_lines = len(lines)-2
# cut_array = np.arange(DIC_cut_from,active_lines,1)

# with open(output_file_DIC, "w") as file_output:
#    for number, line in enumerate(lines):
#       if number not in cut_array:
#         file_output.write(line)

# ### Add new layer of cutting the sim data around the yield stress point to create linear strain rate at Vext.
# ### Utilise output from 0.2 yield_strength saved in DA

#    #  writer.writerow(["Youngs Modulus","Yield Stress","Yield Strain pc","Yield step"])
# output_file_name = f'YM_Yield_Stress_Step.csv'
# file_path = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{output_file_name}'

# YM,YStress, YStrain,YStep = np.loadtxt(file_path, delimiter=',',skiprows=1,usecols=(0,1,2,3))
# input_cut_sim = output_file_sim
# output_sim_lower = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_cut_lower_Strain_max_{round(max_strain,2)}.pvd'
# output_sim_higher = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_cut_higher_Strain_max_{round(max_strain,2)}.pvd'
# YStep = YStep + 3 #Handles headers in pvd format.
# time.sleep(3)
# with open(input_cut_sim, "r") as file_input:
#    lines = file_input.readlines()

# active_lines = len(lines)-2
# cut_array = np.arange(YStep,active_lines,1)
# # print('cut array',cut_array)
# with open(output_sim_lower, "w") as file_output:
#    for number, line in enumerate(lines):
#       if number not in cut_array:
#         file_output.write(line)

# with open(input_cut_sim, "r") as file_input:
#    lines = file_input.readlines()

# active_lines = len(lines)-2
# cut_array = np.arange(2,YStep,1)
# # print('cut array',cut_array)

# with open(output_sim_higher, "w") as file_output:
#    for number, line in enumerate(lines):
#       if number not in cut_array:
#         file_output.write(line)
