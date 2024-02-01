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

t,exp_strain = np.loadtxt(f'{home}/VirtualLab/Materials/Tensile_DIC/Create_Input_DIC/Raw.csv', delimiter=",",skiprows=1,usecols=(0,1),unpack=True)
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
output_file_sim = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_Resampled.pvd'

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

################## Cut Sim ####################
output_file_sim_cut = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/DIC_Prep/{file_name}_IBSim_Resampled_Cut.pvd'
sim_strain_lim = [x for x in sim_strain if x < user_set_max_strain]
with open(output_file_sim_cut, "w") as file_output:
    file_output.write(str(begin[0]))
    file_output.write("\n"+str(begin[1])+"\n")
    for i in range(len(sim_strain_lim)):
        file_output.write("\t"+"\t"+str(data[i])+"\n")
    file_output.write("\t"+str(close[0]))
    file_output.write("\n"+str(close[1])+"\n")
#################################################### EXP ##########################
strain_per_step_exp = []
strain_per_step_exp.append(0)
for i in range(1,len(exp_strain)):
   strain_per_step_exp.append((exp_strain[i]-exp_strain[i-1]))
timestep_exp = []
timestep_exp.append(0)
for i in range(1,len(exp_strain)):
   timestep_exp.append(timestep_exp[i-1]+(absolute_strain_time_exp*strain_per_step_exp[i]))
   # timestep_sim[i] = np.round(timestep_sim[i],5)
print('')
print('len exp ts',len(timestep_exp))
print('len of exp strain',len(exp_strain))
# print('timesteps sim',timestep_sim)
### resample the .pvd for sim for linear strain rate.
input_file_exp = f'/home/alex/VirtualLab/Materials/Tensile_DIC/TiBA01_Exp_pvd/TiBA01_Exp.pvd'
output_file_exp = f'/home/alex/VirtualLab/Materials/Tensile_DIC/TiBA01_Exp_pvd/TiBA01_Resampled.pvd'

begin_exp = []
begin_exp.append(f'<VTKFile type="Collection" version="1.0" byte_order="LittleEndian" header_type="UInt64">')
begin_exp.append(f' <Collection>')

data_exp = []
for i in range(2,(len(exp_strain)+2)):
    data_exp.append(f'<DataSet timestep="{timestep_exp[i-2]}" part="0" file="{file_name}_Exp/{file_name}_Exp_0_{i-2}.vti"/>')

close_exp = []
close_exp.append(f' </Collection>')
close_exp.append(f'</VTKFile>')

with open(output_file_exp, "w") as file_output:
    file_output.write(str(begin_exp[0]))
    file_output.write("\n"+str(begin_exp[1])+"\n")
    for number,line in enumerate(data_exp):
        file_output.write("\t"+"\t"+str(line)+"\n")
    file_output.write("\t"+str(close_exp[0]))
    file_output.write("\n"+str(close_exp[1])+"\n")
############## Cut DIC/EXP ########################
output_file_exp_cut = f'{home}/VirtualLab/Materials/Tensile_DIC/TiBA01_Exp_pvd/TiBA01_Resampled_Cut.pvd'
exp_strain_lim = [x for x in exp_strain if x < user_set_max_strain]
with open(output_file_exp_cut, "w") as file_output:
    file_output.write(str(begin[0]))
    file_output.write("\n"+str(begin[1])+"\n")
    for i in range(len(exp_strain_lim)):
        file_output.write("\t"+"\t"+str(data_exp[i])+"\n")
    file_output.write("\t"+str(close[0]))
    file_output.write("\n"+str(close[1])+"\n")