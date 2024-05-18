import numpy as np
import csv
import sys
from pathlib import Path
from itertools import zip_longest
import matplotlib.pyplot as plt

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

t,exp_strain = np.loadtxt(f'{home}/VirtualLab/Materials/EXP_Raw/{file_name}.csv', delimiter=",",skiprows=1,usecols=(0,11),unpack=True)
all_time_integers = [int(x+2) for x in t]
time_integers = list(set(all_time_integers))
input_file_DIC = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}_Exp_pvd/{file_name}_Exp.pvd'
output_file_DIC = f'{home}/VirtualLab/Materials/Tensile_DIC/{file_name}_Exp_pvd/{file_name}_DIC_tidy.pvd'
with open(input_file_DIC, "r") as file_input:
   lines = file_input.readlines()

lines_list = np.arange(0,len(lines),1)

time_integers.insert(0,0)
time_integers.insert(1,1)
time_integers.insert((lines_list[-2]),lines_list[-2])
time_integers.insert((lines_list[-1]),lines_list[-1])
print(time_integers)
with open(output_file_DIC, "w") as file_output:
   for number, line in enumerate(lines):
      if number in time_integers:
        file_output.write(line)
