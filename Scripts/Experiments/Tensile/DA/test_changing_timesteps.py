import numpy as np
import os
import sys
import matplotlib.pyplot as plt

input_file = f'/home/alex/VirtualLab/Materials/Tensile_DIC/TiBA01/TiBA01_DIC.pvd'
output_file = f'/home/alex/VirtualLab/Materials/Tensile_DIC/TiBA01/testing_timestep_alter.pvd'
################
# Find line at which 2% strain is reached in order to change timestep value.
t,exp_strain = np.genfromtxt('/home/alex/VirtualLab/Materials/EXP_Raw/TiBA01.csv',delimiter=',',skip_header =True ,usecols=(0,11),unpack =True)
### cut at 2% strain.
new_strain = [x for x in exp_strain if x<2]
time_value = round(t[len(new_strain)])
time_value =298
### find ratio for new timestep values post 2%
max_strain = (max(exp_strain))
# print(max_strain)
max_exp_time = round(max(t))
max_exp_time = 360
# print(max_exp_time)
# print(max_exp_time-time_value)
new_max_time = (time_value*max_strain)/2
# print(new_max_time)
post_change_ts = np.round((new_max_time-time_value)/(max_exp_time-time_value),2)
# print(post_change_ts)
## Create list for new timesteps.
post_ts_values = []
for i in range(0,(max_exp_time-time_value)):
    post_ts_values.append(np.round(time_value+(i*post_change_ts),2))

# print(post_ts_values)
# print(len(post_ts_values))
################
with open(input_file, "r") as file_input:
    lines = file_input.readlines()
begin = []
begin.append(f'<VTKFile type="Collection" version="1.0" byte_order="LittleEndian" header_type="UInt64">')
begin.append(f' <Collection>')
# print(begin)
data = []
for i in range(2,time_value+3):
    data.append(f'<DataSet timestep="{i-2}" part="0" file="TiBA01_Exp/TiBA01_Exp_0_{i-2}.vti"/>')
# print("len is",len(range(time_value+4,max_exp_time+8)))
# print(time_value+4)
# print(max_exp_time+4)
for i in range(time_value+4,max_exp_time+4):
    data.append(f'<DataSet timestep="{(post_ts_values[i-(time_value+4)])}" part="0" file="TiBA01_Exp/TiBA01_Exp_0_{i-3}.vti"/>')
close = []
close.append(f' </Collection>')
close.append(f'</VTKFile>')

with open(output_file, "w") as file_output:
    file_output.write(str(begin[0]))
    file_output.write("\n"+str(begin[1])+"\n")
    for number,line in enumerate(data):
        file_output.write("\t"+"\t"+str(line)+"\n")
    file_output.write("\t"+str(close[0]))
    file_output.write("\n"+str(close[1])+"\n")


# with open(output_file, "w") as file_output:


# with open(output_file, "w") as file_output:
#     for number,line in enumerate(close):
#         file_output.write(str(line)+"\n")




