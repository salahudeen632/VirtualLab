import numpy as np

# This is pseudocode so far 22/5

# User defined subset. One for Hole another for Void

#file path example 
#/home/alex/VirtualLab/Output/Tensile/ML_Study/DA/
#Hole/Size_0.001_0.001/xy_0.0_0.0/Elastoplastic_PETIT/200_Constant_0.006
#Only parts that vary for Hole are Size (Rad_a, Rad_b) 
#& XY location, (Hole_x,Hole_Y)

#Think much like parametric should take an argument for number of entries to be included
#This also gives a chance to consider how can increase number of meshing/sims/da to be done per run.

num_results = 10 or None
if num_results == int:
    print('num results given continuing')
else:
    print('num results invalid exiting')
    exit()

Hole_X = tuple(round(value, 4) for value in np.linspace(-0.01,0.01,num_results))
Hole_Y = tuple(round(value, 4) for value in np.linspace(0,0,num_results))

Rad_a = tuple(round(value, 5) for value in np.linspace(0.001,0.001,num_results))#1
Rad_b = tuple(round(value, 5) for value in np.linspace(0.001,0.001,num_results))#1


# Should I use nested loops here, that looks like it might do the trick? 
# Might need num results_2 to do this or num per variable?
file_paths = []
for i in range(num_results):
    file_path_temp = f'/home/alex/VirtualLab/Output/Tensile/ML_Study/DA/Hole/Size_{Hole_X}'