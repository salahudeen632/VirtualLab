import numpy as np
import csv
from itertools import zip_longest
# User-defined subset. One for Hole another for Void

# File path example 
# /home/alex/VirtualLab/Output/Tensile/ML_Study/DA/
# Hole/Size_0.001_0.001/xy_0.0_0.0/Elastoplastic_PETIT/200_Constant_0.006
# Only parts that vary for Hole are Size (Rad_a, Rad_b) 
# & XY location, (Hole_x, Hole_Y)
Def_Type = 'Void' # Hole or Void are options.

naming = f'Ti6Al4V_Experiment' #Prefix to file name.
iter= '2'
Safety_factor_ideal = 1.5
Safety_factor = 1.4
ideal_force_max = np.loadtxt(f'/home/alex/VirtualLab/Output/Tensile/ML_Study/DA/None/None/None/Elastoplastic_PETIT_{naming}/100_Adaptive_0.01/YM_Yield_Stress_Step_0.1.csv',delimiter=',',skiprows=1,usecols=(3))
min_force_sf_1 = ideal_force_max/Safety_factor_ideal
strain_offset = 0.1

if Def_Type == 'Hole':
    num_Holex = 1
    num_Holey = 1
    num_Rada = 3
    num_Radb = 3
    Hole_X = tuple(round(value, 4) for value in np.linspace(0, 0, num_Holex))
    Hole_Y = tuple(round(value, 4) for value in np.linspace(0, 0, num_Holey))
    Rad_a = tuple(round(value, 5) for value in np.linspace(0.0005, 0.001, num_Rada)) 
    Rad_b = tuple(round(value, 5) for value in np.linspace(0.0005, 0.001, num_Radb)) 

    file_paths = []
    yield_force = []
    safety_force = []
    pass_fail = []
    row_title = []
    perc_deg = []
    arad = []
    brad = []
    locx = []
    locy = []
    for x in Hole_X:
        for y in Hole_Y:
            for a in Rad_a:
                for b in Rad_b:
                    file_path_temp = f'/home/alex/VirtualLab/Output/Tensile/ML_Study/DA/Hole/Size_{a}_{b}/xy_{x}_{y}/Elastoplastic_PETIT_{naming}/100_Adaptive_0.01'
                    file_paths.append(file_path_temp)
                    row_title_temp = f'{a}_{b}_{x}_{y}'
                    row_title.append(row_title_temp)
                    arad.append(a)
                    brad.append(b)
                    locx.append(x)
                    locy.append(y)
                    yield_force_temp = np.loadtxt(f'{file_path_temp}/YM_Yield_Stress_Step_{strain_offset}.csv',delimiter=',',skiprows=1,usecols=(3))
                    yield_force.append(np.round(yield_force_temp,2))
                    safety_force_temp = np.round((yield_force_temp/min_force_sf_1),5)
                    safety_force.append(safety_force_temp)
                    if safety_force_temp >= Safety_factor:
                        pass_fail_temp = 'Pass'
                    else:
                        pass_fail_temp = 'Fail'
                    pass_fail.append(pass_fail_temp)
                    perc_deg_temp = np.round((100*(1-(yield_force_temp/ideal_force_max))),4)
                    perc_deg.append(perc_deg_temp)

elif Def_Type == 'Void':
    num_scalex = 5
    num_scaley = 5
    num_scalez = 5
    num_xloc = 1
    num_yloc = 1
    num_zloc = 1
    scalex = tuple(int(value) for value in np.linspace(5, 9, num_scalex))
    scaley = tuple(int(value) for value in np.linspace(5, 9, num_scaley))
    scalez = tuple(int(value) for value in np.linspace(5, 9, num_scalez))  # 1
    xloc = tuple(round(value, 5) for value in np.linspace(-0.0, 0.0, num_xloc))  # 1
    yloc = tuple(round(value, 5) for value in np.linspace(-0.00, 0.00, num_yloc))  # 1
    zloc = tuple(round(value, 5) for value in np.linspace(-0.000, 0.000, num_zloc))  # 1


    file_paths = []
    yield_force = []
    safety_force = []
    pass_fail = []
    row_title = []
    perc_deg = []
    xscale = []
    yscale = []
    zscale = []
    locx = []
    locy = []
    locz = []
    for xs in scalex:
        for ys in scaley:
            for zs in scalez:
                for x in xloc:
                    for y in yloc:
                        for z in zloc:
                            file_path_temp = f'/home/alex/VirtualLab/Output/Tensile/ML_Study/DA/Void/XYZ_Scale_{xs}_{ys}_{zs}/xyz_{x}_{y}_{z}/Elastoplastic_PETIT_{naming}/102_Adaptive_0.007'
                            file_paths.append(file_path_temp)
                            row_title_temp = f'{xs}_{ys}_{zs}_{x}_{y}_{z}'
                            row_title.append(row_title_temp)
                            xscale.append(xs)
                            yscale.append(ys)
                            zscale.append(zs)
                            locx.append(x)
                            locy.append(y)
                            locz.append(z)
                            yield_force_temp = np.loadtxt(f'{file_path_temp}/YM_Yield_Stress_Step_{strain_offset}.csv',delimiter=',',skiprows=1,usecols=(3))
                            yield_force.append(np.round(yield_force_temp,2))
                            safety_force_temp = np.round((yield_force_temp/min_force_sf_1),5)
                            safety_force.append(safety_force_temp)
                            if safety_force_temp >= Safety_factor:
                                pass_fail_temp = 'Pass'
                            else:
                                pass_fail_temp = 'Fail'
                            pass_fail.append(pass_fail_temp)
                            perc_deg_temp = np.round((100*(1-(yield_force_temp/ideal_force_max))),4)
                            perc_deg.append(perc_deg_temp)
else:
    ('Print feature type not valid check Def_Type, exiting')
    exit()

filename = f'{naming}_{Def_Type}_{Safety_factor_ideal}_{Safety_factor}_iter{iter}.csv'
file_path = f'/home/alex/VirtualLab/Output/Tensile/ML_Study/Safety_Factor/{filename}'
if Def_Type == 'Hole':
    with open(file_path, 'w') as f:
        writer = csv.writer(f)
        writer.writerow(["Mesh_Designation","Safety_factor","Pass/Fail","% Deg","Yield force (N)","X loc","Y loc","Rad a","Rad_b"])
        writer.writerow(['Ideal',Safety_factor_ideal,'Pass','0',ideal_force_max,'0','0','0','0'])
        writer.writerows(zip_longest(row_title,safety_force,pass_fail,perc_deg,yield_force,locx,locy,arad,brad))
elif Def_Type == 'Void':
    with open(file_path, 'w') as f:
        writer = csv.writer(f)
        writer.writerow(["Mesh_Designation","Safety_factor","Pass/Fail","% Deg","Yield force (N)","X loc","Y loc","Z loc","Scale X","Scale Y","Scale Z"])
        writer.writerow(['Ideal',Safety_factor_ideal,'Pass','0',ideal_force_max,'0','0','0','0','0','0'])
        writer.writerows(zip_longest(row_title,safety_force,pass_fail,perc_deg,yield_force,locx,locy,locz,xscale,yscale,zscale))