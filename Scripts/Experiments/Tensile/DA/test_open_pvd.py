import numpy as np
import csv
import re

input_file = f'/home/alex/VirtualLab/Materials/Tensile_DIC/TiBA01/TiBA01_DIC_tidy.pvd'
with open(input_file,"r") as file_input:
    lines = file_input.readlines()
print(lines[2])
new = lines[3].split('"')[1]
print(new)

